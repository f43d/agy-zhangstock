#!/usr/bin/env python3
"""
fetch_reports.py — 港交所披露易（hkexnews.hk）財報下載器（確定性，零心算）
歸屬：cheungstock 套件 fetch-financial-reports 技能。

用法:
  python3 fetch_reports.py --code 00005 --lab-root /path/to/stock-lab
  python3 fetch_reports.py --code 00005 --lab-root ... --types annual,interim
  python3 fetch_reports.py --code 00005 --lab-root ... --dry-run   # 只列不載

行為:
  1. prefix.do 解析代碼 → stockId 與官方簡稱
  2. titleSearchServlet 檢索近兩年文件，按標題關鍵詞分類:
       年度報告→annual / 中期報告→interim / 業績公告(季/中期/全年)→quarterly
  3. 每類取線上最新一份，與本地 companies/<代碼>_*/reports/ 按期間比對去重
  4. curl 下載 PDF → <代碼>_<期間>_<YYYYMMDD>.pdf；公司目錄不存在則建三層骨架
  5. 輸出 JSON 摘要（downloaded/skipped/company_dir/new_company），全跳過含
     "已是最新" 標記；網絡失敗/代碼未找到 → 退出碼非零

範圍: 僅披露易（HKEX）；A 股（巨潮）為日後擴展，不在本腳本。
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE = "https://www1.hkexnews.hk"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 stock-lab-fetch/1.0"

# 分類關鍵詞（標題匹配；規則寫死，勿在運行時「聰明」）
ANNUAL_PAT = re.compile(r"年度報告|年報及賬目|年報|年度賬目")
INTERIM_PAT = re.compile(r"中期報告|中期業績報告|中期業績公告|半年度報告|半年報告|中期報告及賬目")
QUARTERLY_PAT = re.compile(r"業績公告|業績報告")
# 業績公告的期間詞
Q1_PAT = re.compile(r"首季|第一季度|第一季")
Q3_PAT = re.compile(r"第三季|第三季度")
FY_PAT = re.compile(r"全年|年度業績|全年業績")
TITLE_YEAR_PAT = re.compile(r"(20\d{2})")


def http_get(url: str, timeout: int = 20) -> str:
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        pass
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as exc:
        # macOS 系統 Python urllib 不讀 Keychain 根憑證，降級至系統 curl（維持完整 TLS 驗證）
        if "CERTIFICATE_VERIFY_FAILED" not in str(exc):
            raise
        cp = subprocess.run(
            ["curl", "-fsSL", "--max-time", str(timeout), "-A", UA, url],
            capture_output=True, text=True, check=True,
        )
        return cp.stdout


def resolve_stock(code: str) -> Dict[str, Any]:
    """prefix.do：代碼 → stockId + 官方簡稱"""
    q = urllib.parse.urlencode(
        {"callback": "callback", "lang": "ZH", "type": "A", "name": code, "market": "SEHK"}
    )
    raw = http_get(f"{BASE}/search/prefix.do?{q}")
    m = re.search(r"callback\((.*)\);?\s*$", raw, re.S)
    data = json.loads(m.group(1)) if m else json.loads(raw)
    for info in data.get("stockInfo", []):
        if info.get("code") == code:
            return {"stockId": info["stockId"], "name": info.get("name", "")}
    raise SystemExit(f"[ERROR] 披露易找不到代碼 {code}（market=SEHK）")


def search_documents(stock_id: Any, years: int = 3) -> List[Dict[str, Any]]:
    """titleSearchServlet + 標題類別=財務報表（t1code=40000，伺服器端過濾），
    近 N 年財報類文件，按日期倒序。rowRange 伺服器上限 200 — 財報類 3 年遠少於此。"""
    from datetime import date
    today = date.today().strftime("%Y%m%d")
    from_year = date.today().year - years + 1
    q = urllib.parse.urlencode({
        "sortDir": "0", "sortByOptions": "DateTime", "category": "0",
        "market": "SEHK", "stockId": stock_id, "documentType": "-1",
        "fromDate": f"{from_year}0101", "toDate": today,
        "title": "", "searchType": "1",
        "t1code": "40000", "t2Gcode": "-2", "t2code": "-2",
        "rowRange": "200", "lang": "zh",
    })
    raw = http_get(f"{BASE}/search/titleSearchServlet.do?{q}")
    m = re.search(r"callback\((.*)\);?\s*$", raw, re.S)
    payload = json.loads(m.group(1)) if m else json.loads(raw)
    res = payload.get("result")
    return json.loads(res) if isinstance(res, str) else (res or [])


def classify(title: str) -> Optional[str]:
    """標題 → 類型。優先序：中期（含中期業績）→ 年報 → 季績。
    「中期業績報告/中期業績公告」歸 interim（銀行/滙豐形態）；
    全年業績公告歸 annual（年報前導數據，與年報以不同期間標籤並存）。"""
    if INTERIM_PAT.search(title):
        return "interim"
    if ANNUAL_PAT.search(title):
        return "annual"
    if QUARTERLY_PAT.search(title):
        if FY_PAT.search(title):
            return "annual"
        return "quarterly"
    return None


def period_from(title: str, ftype: str, date_str: str) -> str:
    """標題 → 期間標籤（標題內年份優先；無年份才用發布日期推算）。"""
    dd = re.match(r"(\d{2})/(\d{2})/(\d{4})", date_str or "")
    y, mth = (dd.group(3), dd.group(2)) if dd else ("", "")
    ty = TITLE_YEAR_PAT.search(title.replace(" ", ""))
    yr = ty.group(1) if ty else ""
    if ftype == "annual":
        if FY_PAT.search(title) and QUARTERLY_PAT.search(title):
            # 全年業績公告形態
            return f"{yr or (str(int(y)) if y else '20??')}全年業績公告"
        yr = yr or (str(int(y) - 1) if y else "20??")
        return f"{yr}年報"
    if ftype == "interim":
        yr = yr or (str(int(y) - 1) if (y and mth in ("01", "02", "03")) else (y or "20??"))
        return f"{yr}中期報告"
    # quarterly
    if Q1_PAT.search(title):
        return f"{yr or y or '20??'}Q1業績公告"
    if Q3_PAT.search(title):
        return f"{yr or y or '20??'}Q3業績公告"
    return f"{yr or y or '20??'}業績公告"


def find_company_dir(lab_root: Path, code: str) -> Optional[Path]:
    for d in sorted((lab_root / "companies").glob(f"{code}_*")):
        if d.is_dir():
            return d
    for d in sorted((lab_root / "companies").glob(f"{code}*")):
        if d.is_dir() and re.match(rf"^{code}", d.name):
            return d
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description="HKEX 披露易財報下載器（stock-lab）")
    ap.add_argument("--code", required=True, help="5 位港股代碼，如 00005")
    ap.add_argument("--lab-root", required=True, help="stock-lab 倉根目錄")
    ap.add_argument("--types", default="annual,interim,quarterly",
                    help="要檢查的類型（默認全部）")
    ap.add_argument("--dry-run", action="store_true", help="只列線上最新檔，不比對不下載")
    args = ap.parse_args()

    code = args.code.strip().zfill(5)
    lab_root = Path(args.lab_root).expanduser().resolve()
    if not lab_root.is_dir():
        raise SystemExit(f"[ERROR] stock-lab 根目錄不存在: {lab_root}")

    stock = resolve_stock(code)
    docs = search_documents(stock["stockId"])
    wanted = [t.strip() for t in args.types.split(",") if t.strip()]

    # 每類取最新（服務器已按日期倒序）
    latest: Dict[str, Dict[str, Any]] = {}
    for d in docs:
        t = classify(d.get("TITLE", "") or "")
        if t in wanted and t not in latest:
            latest[t] = d
    if not latest:
        print(json.dumps({"code": code, "name": stock["name"], "downloaded": [],
                          "skipped": [], "message": "披露易近三年無年報/中期/業績公告類文件"},
                         ensure_ascii=False, indent=2))
        return

    company_dir = find_company_dir(lab_root, code)
    new_company = False
    if company_dir is None and not args.dry_run:
        safe_name = re.sub(r"[\\/:*?\"<>|（）()]", "", stock["name"]) or code
        company_dir = lab_root / "companies" / f"{code}_{safe_name}"
        (company_dir / "reports").mkdir(parents=True, exist_ok=True)
        new_company = True
    elif company_dir is None:
        # dry-run：不建目錄，只推算路徑供展示
        safe_name = re.sub(r"[\\/:*?\"<>|（）()]", "", stock["name"]) or code
        company_dir = lab_root / "companies" / f"{code}_{safe_name}"

    reports_dir = company_dir / "reports"
    if not args.dry_run:
        reports_dir.mkdir(parents=True, exist_ok=True)
    downloaded, skipped, listed = [], [], []
    for ftype, d in sorted(latest.items()):
        date_str = d.get("DATE_TIME", "")
        period = period_from(d.get("TITLE", ""), ftype, date_str.split(" ")[0] if date_str else "")
        dd = re.match(r"(\d{2})/(\d{2})/(\d{4})", date_str)
        stamp = f"{dd.group(3)}{dd.group(2)}{dd.group(1)}" if dd else ""
        fname = f"{code}_{period}_{stamp}.pdf"
        target = reports_dir / fname
        entry = {"type": ftype, "period": period, "title": d.get("TITLE", ""),
                 "date": date_str, "file": fname,
                 "url": f"{BASE}{d.get('FILE_LINK', '')}"}
        if args.dry_run:
            listed.append(entry)
            continue
        if target.exists():
            entry["reason"] = "already_have"
            skipped.append(entry)
            continue
        url = f"{BASE}{d['FILE_LINK']}"
        r = subprocess.run(["curl", "-fsSL", "--max-time", "120", "-A", UA,
                            "-o", str(target), url])
        is_pdf = False
        if r.returncode == 0 and target.is_file() and target.stat().st_size > 10_000:
            with target.open("rb") as fh:
                is_pdf = fh.read(5) == b"%PDF-"
        if is_pdf:
            entry["size_kb"] = target.stat().st_size // 1024
            downloaded.append(entry)
        else:
            entry["error"] = "download_failed_or_not_pdf"
            target.unlink(missing_ok=True)
            downloaded.append(entry)

    summary = {
        "code": code, "name": stock["name"],
        "company_dir": str(company_dir), "new_company": new_company,
        "searched_types": wanted,
        "downloaded": downloaded, "skipped": skipped,
    }
    if args.dry_run:
        summary["listed"] = listed
    if not downloaded and not args.dry_run and skipped:
        summary["message"] = "資料夾中的財務報告已經是最新（線上最新各期均已存在本地）"
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    # 下載失敗（非 skipped） → 非零退出碼
    if any(e.get("error") for e in downloaded):
        sys.exit(3)


if __name__ == "__main__":
    main()
