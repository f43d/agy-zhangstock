#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
blind_metrics.py — Chicago Booth 風格盲評脫敏腳本（純 Python 標準庫）

用途
    讀取 workspace/<code>/verified_metrics.json（以及可選的 report_metrics.json），
    徹底移除股票代碼、公司名稱、市場與日曆年份／日期（分別替換為 Company X、Peer 1..N、
    Period T-k..Period T），產出 workspace/<code>/blinded_metrics.json，供 zhang-forensic
    於看見公司名稱與管理層敘事之前，先對純核心利潤品質、獲現率、營運資金與槓桿軌跡
    進行無偏見盲評。

用法
    python3 scripts/blind_metrics.py --code 00005
    python3 scripts/blind_metrics.py --input workspace/00005/verified_metrics.json \
      --output workspace/00005/blinded_metrics.json
"""
import argparse
import copy
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PERIOD_SUFFIX_ORDER = {
    "Q1": 1,
    "H1": 2,
    "Q2": 2,
    "Q3": 3,
    "9M": 3,
    "FY": 4,
    "Q4": 4,
}

BASE_PERIOD_RE = re.compile(r"^(\d{4})(Q1|Q2|H1|Q3|9M|Q4|FY)(.*)$")
ISO_DATE_RE = re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}(?:T[0-9:]+Z?)?\b")
COMPACT_DATE_RE = re.compile(r"(?<!\d)(?:19|20)\d{6}(?!\d)")
YEAR_RE = re.compile(r"(?<!\d)(?:19|20)\d{2}(?!\d)")

IDENTITY_KEYS = {
    "stock_code",
    "company_name",
    "ticker",
    "symbol",
    "yahoo_symbol",
    "target_symbol",
    "input",
    "name",
    "market",
}
PROSE_REDACT_KEYS = {
    "source_docs",
    "definition_notes",
    "sources",
    "source",
    "note",
    "notes",
}
DATE_KEYS = {
    "as_of_date",
    "fetched_at_utc",
    "report_date",
    "filing_date",
    "period_end_date",
}


def parse_period_sort_key(pid: str) -> Tuple[int, int, str]:
    m = BASE_PERIOD_RE.match(str(pid))
    if not m:
        return (9999, 99, str(pid))
    yr = int(m.group(1))
    kind = m.group(2)
    rest = m.group(3)
    return (yr, PERIOD_SUFFIX_ORDER.get(kind, 50), rest)


def extract_base_period(pid: str) -> Tuple[str, str]:
    """將 2026H1_TTM 拆為 ('2026H1', '_TTM')；將 2025FY 拆為 ('2025FY', '')。"""
    m = BASE_PERIOD_RE.match(str(pid))
    if not m:
        return (str(pid), "")
    return (f"{m.group(1)}{m.group(2)}", m.group(3))


def build_period_map(verified: Dict[str, Any]) -> Dict[str, str]:
    """依時間升序建立所有基本期間 ID 到 Period T-k .. Period T 的唯一對應。"""
    bases = set()
    for section in ("periods_verified", "standalone_quarters_verified", "ttm_verified"):
        for item in verified.get(section, []) or []:
            pid = item.get("period_id")
            if pid:
                base, _ = extract_base_period(str(pid))
                bases.add(base)

    # 也納入 cross_period_deltas 鍵名中出現的期間 ID
    deltas = verified.get("cross_period_deltas", {}) or {}
    for group in deltas.values():
        if isinstance(group, dict):
            for k in group.keys():
                for part in re.split(r"_vs_|_BS$", str(k)):
                    if part:
                        base, _ = extract_base_period(part)
                        if BASE_PERIOD_RE.match(base):
                            bases.add(base)

    sorted_bases = sorted(bases, key=parse_period_sort_key)
    n = len(sorted_bases)
    mapping: Dict[str, str] = {}
    for idx, base in enumerate(sorted_bases):
        offset = (n - 1) - idx
        mapping[base] = "Period T" if offset == 0 else f"Period T-{offset}"
    return mapping


def remap_period_id(pid: str, period_map: Dict[str, str]) -> str:
    base, suffix = extract_base_period(str(pid))
    if base in period_map:
        return f"{period_map[base]}{suffix}"
    return str(pid)


def sanitize_text(
    text: str,
    period_map: Dict[str, str],
    redact_tokens: List[str],
) -> str:
    out = text
    # 先替換完整期間 ID（長度由長到短避免子字串誤切）
    for base in sorted(period_map.keys(), key=len, reverse=True):
        out = out.replace(base, period_map[base])
    # 替換公司名、股票代碼、Yahoo 代碼等識別字
    for tok in sorted(redact_tokens, key=len, reverse=True):
        if tok and len(tok) >= 2:
            out = re.sub(re.escape(tok), "Company X", out, flags=re.IGNORECASE)
    # 脫敏 ISO 日期、8 碼緊湊日期與四位數日曆年份
    out = ISO_DATE_RE.sub("[REDACTED_DATE]", out)
    out = COMPACT_DATE_RE.sub("[REDACTED_DATE]", out)
    out = YEAR_RE.sub("Year [REDACTED]", out)
    return out


def redact_recursive(
    obj: Any,
    period_map: Dict[str, str],
    redact_tokens: List[str],
    peer_alias_map: Dict[str, str],
    parent_key: str = "",
) -> Any:
    if isinstance(obj, dict):
        new_d: Dict[str, Any] = {}
        for k, v in obj.items():
            new_k = k
            if isinstance(k, str):
                # 處理 cross_period_deltas 的鍵名（如 2026H1_vs_2025H1）
                if "_vs_" in k:
                    parts = k.split("_vs_")
                    remapped_parts = []
                    for pt in parts:
                        bs_suffix = "_BS" if pt.endswith("_BS") else ""
                        core = pt[:-3] if bs_suffix else pt
                        remapped_parts.append(remap_period_id(core, period_map) + bs_suffix)
                    new_k = "_vs_".join(remapped_parts)
                elif BASE_PERIOD_RE.match(k):
                    new_k = remap_period_id(k, period_map)
                elif YEAR_RE.search(k):
                    new_k = YEAR_RE.sub("YR", k)

            if k == "period_id" and isinstance(v, str):
                new_d[new_k] = remap_period_id(v, period_map)
            elif k == "peer_symbols" and isinstance(v, list):
                new_d[new_k] = [peer_alias_map.get(str(x), f"Peer {i + 1}") for i, x in enumerate(v)]
            elif k in PROSE_REDACT_KEYS:
                new_d[new_k] = "[REDACTED_PROSE]"
            elif k == "symbol" and parent_key == "benchmark_rf_10y":
                new_d[new_k] = v
            elif k in IDENTITY_KEYS:
                if k == "market":
                    new_d[new_k] = "[REDACTED_MARKET]"
                else:
                    new_d[new_k] = "Company X"
            elif k in DATE_KEYS:
                new_d[new_k] = "[REDACTED_DATE]"
            else:
                new_d[new_k] = redact_recursive(
                    v, period_map, redact_tokens, peer_alias_map, parent_key=str(k)
                )
        return new_d

    if isinstance(obj, list):
        return [
            redact_recursive(item, period_map, redact_tokens, peer_alias_map, parent_key=parent_key)
            for item in obj
        ]

    if isinstance(obj, str):
        if obj in peer_alias_map:
            return peer_alias_map[obj]
        return sanitize_text(obj, period_map, redact_tokens)

    return obj


def blind_payload(
    verified: Dict[str, Any],
    report_metrics: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """對 verified_metrics（及可選 report_metrics）執行確定性盲評脫敏。"""
    period_map = build_period_map(verified)
    meta = verified.get("meta", {}) or {}

    redact_tokens: List[str] = []
    for key in ("stock_code", "company_name", "ticker", "symbol"):
        val = meta.get(key)
        if isinstance(val, str) and val.strip():
            redact_tokens.append(val.strip())
            # 港股去前導零變體（例如 00005 -> 0005.HK / 5.HK）
            if re.fullmatch(r"\d{5}", val.strip()):
                n = int(val.strip())
                redact_tokens.append(f"{n:04d}.HK")
                redact_tokens.append(f"{val.strip()}.HK")

    peer_alias_map: Dict[str, str] = {}
    mv = verified.get("market_valuation") or {}
    pc = mv.get("peer_comparison") or {}
    if isinstance(pc, dict):
        t_sym = pc.get("target_symbol")
        if isinstance(t_sym, str) and t_sym.strip():
            redact_tokens.append(t_sym.strip())
        for idx, ps in enumerate(pc.get("peer_symbols") or []):
            if isinstance(ps, str) and ps.strip():
                peer_alias_map[ps.strip()] = f"Peer {idx + 1}"

    blinded = redact_recursive(copy.deepcopy(verified), period_map, redact_tokens, peer_alias_map)

    if report_metrics is not None:
        blinded["report_metrics_blinded"] = redact_recursive(
            copy.deepcopy(report_metrics), period_map, redact_tokens, peer_alias_map
        )

    blinded["blinding_manifest"] = {
        "protocol": "Chicago Booth Blinded Numeric Pass",
        "entity_alias": "Company X",
        "period_count": len(period_map),
        "calendar_dates_stripped": True,
        "report_metrics_included": report_metrics is not None,
    }
    return blinded


def main() -> None:
    ap = argparse.ArgumentParser(description="Chicago Booth 風格盲評脫敏腳本（stdlib-only）")
    ap.add_argument("--code", default="", help="標的代碼（自動讀寫 workspace/<code>/ 下的檔案）")
    ap.add_argument("--input", default="", help="verified_metrics.json 路徑")
    ap.add_argument("--output", default="", help="blinded_metrics.json 輸出路徑")
    ap.add_argument("--report-metrics", default="", help="選填：report_metrics.json 路徑")
    args = ap.parse_args()

    if args.code:
        ws = Path("workspace") / args.code
        in_path = Path(args.input) if args.input else ws / "verified_metrics.json"
        out_path = Path(args.output) if args.output else ws / "blinded_metrics.json"
        rm_path = Path(args.report_metrics) if args.report_metrics else ws / "report_metrics.json"
    else:
        if not args.input or not args.output:
            sys.exit("[ERROR] 請提供 --code <code> 或同時提供 --input 與 --output")
        in_path = Path(args.input)
        out_path = Path(args.output)
        rm_path = Path(args.report_metrics) if args.report_metrics else in_path.parent / "report_metrics.json"

    if not in_path.exists():
        sys.exit(f"[ERROR] 找不到輸入檔：{in_path}")

    verified = json.loads(in_path.read_text(encoding="utf-8"))
    report_metrics = None
    if rm_path.exists():
        report_metrics = json.loads(rm_path.read_text(encoding="utf-8"))

    blinded = blind_payload(verified, report_metrics)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(blinded, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"[OK] wrote blinded metrics to {out_path} "
        f"(periods={blinded['blinding_manifest']['period_count']}, "
        f"report_metrics={blinded['blinding_manifest']['report_metrics_included']})"
    )


if __name__ == "__main__":
    main()
