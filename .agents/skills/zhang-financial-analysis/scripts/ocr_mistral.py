#!/usr/bin/env python3
"""
ocr_mistral.py — Mistral OCR 財報 PDF → Markdown（D7 備援層，零心算、全頁碼溯源）

用法:
  python3 ocr_mistral.py --input report.pdf --output workspace/<code>/report_ocr.md

憑證（二選一，均不寫入倉庫、不進 git、不出現在對話日誌）:
  - 環境變數 MISTRAL_API_KEY
  - 檔案 ~/.secrets/mistral_api_key（建議 chmod 600）

API: POST https://api.mistral.ai/v1/ocr
  body: {"model": "mistral-ocr-latest",
         "document": {"type": "document_url",
                      "document_url": "data:application/pdf;base64,<...>"},
         "table_format": "markdown"}
  上限: 單檔 ~50MB / ~1000 頁。輸出: pages[{index, markdown}]，合併為單一 markdown，
  每頁插入 <!-- page N --> 標記（頁碼引用是張氏鐵律的硬要求）。

退出碼: 0 成功；1 配置/網絡錯誤；2 API 拒絕（401/413 等）；429/5xx 自動退避重試。
"""
import argparse
import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

API_URL = "https://api.mistral.ai/v1/ocr"
MAX_BYTES = 50 * 1024 * 1024  # 服務端 ~50MB 上限，本地預檢


def load_key() -> str:
    """MISTRAL_API_KEY 環境變數優先，fallback ~/.secrets/mistral_api_key。"""
    key = os.environ.get("MISTRAL_API_KEY", "").strip()
    if key:
        return key
    p = Path.home() / ".secrets" / "mistral_api_key"
    if p.is_file():
        return p.read_text(encoding="utf-8").strip()
    sys.exit("[ERROR] 未找到 Mistral API key：請設定環境變數 MISTRAL_API_KEY，"
             "或執行  mkdir -p ~/.secrets && echo '你的KEY' > ~/.secrets/mistral_api_key && chmod 600 ~/.secrets/mistral_api_key")


def post_ocr(key: str, b64: str, retries: int = 3) -> dict:
    body = json.dumps({
        "model": "mistral-ocr-latest",
        "document": {"type": "document_url",
                     "document_url": f"data:application/pdf;base64,{b64}"},
        "table_format": "markdown",
    }).encode("utf-8")
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            API_URL, data=body, method="POST",
            headers={"Authorization": f"Bearer {key}",
                     "Content-Type": "application/json",
                     "User-Agent": "agy-zhangstock-ocr/1.1"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(min(30.0, 5.0 * (2 ** attempt)))
                continue
            print(f"[ERROR] Mistral API 拒絕（HTTP {e.code}）：{e.read()[:300].decode('utf-8', 'replace')}", file=sys.stderr)
            sys.exit(2)
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < retries:
                time.sleep(min(20.0, 3.0 * (2 ** attempt)))
                continue
            sys.exit(f"[ERROR] 網絡錯誤：{e}")
    sys.exit("[ERROR] 重試耗盡")  # 不可達，保底


def inline_tables(md: str, tables: list) -> tuple:
    """將 Mistral OCR 回傳之 pg['tables'] 內嵌回 markdown，取代 [tbl-N.md](tbl-N.md) 佔位符。"""
    inlined = 0
    for tbl in tables or []:
        tid = (tbl.get("id") or "").strip()
        content = (tbl.get("content") or "").strip()
        if not tid or not content:
            continue
        pat = re.compile(rf"\[[^\]]*\]\({re.escape(tid)}\)")
        if pat.search(md):
            md = pat.sub(lambda _: content, md)
        else:
            md = (md.rstrip() + "\n\n" + content).strip()
        inlined += 1
    return md, inlined


def main() -> None:
    ap = argparse.ArgumentParser(description="Mistral OCR 財報 PDF → Markdown")
    ap.add_argument("--input", required=True, help="PDF 路徑")
    ap.add_argument("--output", required=True, help="輸出 markdown 路徑")
    args = ap.parse_args()

    pdf = Path(args.input).expanduser()
    if not pdf.is_file():
        sys.exit(f"[ERROR] 檔案不存在: {pdf}")
    raw = pdf.read_bytes()
    if len(raw) > MAX_BYTES:
        sys.exit(f"[ERROR] 檔案 {len(raw)/1024/1024:.1f}MB 超過 Mistral 單檔 50MB 上限，"
                 "須先分卷（參考 Mistral 官方 chunking 文檔）")

    key = load_key()
    b64 = base64.b64encode(raw).decode("ascii")
    resp = post_ocr(key, b64)

    pages = resp.get("pages", [])
    if not pages:
        sys.exit("[ERROR] API 回應無頁面內容")

    out = []
    tables_inlined = 0
    for pg in sorted(pages, key=lambda p: p.get("index", 0)):
        out.append(f"<!-- page {pg.get('index', 0) + 1} -->")
        md_page = (pg.get("markdown") or "").strip()
        md_page, n_tbl = inline_tables(md_page, pg.get("tables") or [])
        tables_inlined += n_tbl
        out.append(md_page)
    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n\n".join(out) + "\n", encoding="utf-8")

    usage = resp.get("usage_info", {})
    summary = {
        "source": str(pdf),
        "output": str(out_path),
        "pages_processed": usage.get("pages_processed", len(pages)),
        "tables_inlined": tables_inlined,
        "chars": sum(len(s) for s in out),
        "model": resp.get("model", "mistral-ocr-latest"),
    }
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
