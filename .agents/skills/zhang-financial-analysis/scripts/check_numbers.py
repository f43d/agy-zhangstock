#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_numbers.py — 張氏法證財務分析 確定性數值閘門（D4 降級第一層）

用途
    不依賴模型判斷，以確定性規則從 workspace/report_v1.md 抽出所有金額、百分比、
    倍數、天數與股數，逐一對照 workspace/verified_metrics.json、
    workspace/report_metrics.json（及選用 workspace/raw_extracted.json），
    容差預設 0.01（億元／百分點／倍數），輸出 workspace/number_check.md 供
    zhang-auditor 唯讀審計使用。

用法（零參數即可）
    python3 scripts/check_numbers.py
    python3 scripts/check_numbers.py --md workspace/report_v1.md \
        --verified workspace/verified_metrics.json \
        --metrics workspace/report_metrics.json \
        --out workspace/number_check.md --tol 0.01
"""
import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class MetricEntry:
    source: str       # verified_metrics / report_metrics / raw_extracted
    path: str         # JSON key path
    category: str     # amount_yi | amount_unit | pct | multiple | days | shares_yi | raw_int
    value: float
    note: str = ""


@dataclass
class ExtractedToken:
    line_no: int
    raw_text: str
    category: str     # amount_yi | amount_unit | pct | multiple | days | shares_yi
    value: float
    decimals: int
    context: str
    allow_abs: bool = False


NEG_CONTEXT_RE = re.compile(
    r"(虧損|流出|負|減少|下跌|跌|拖累|抵銷|扣減|壓縮|吞噬|淨負債|減值|赤字|−|-)"
)


def parse_num(s: str) -> Tuple[float, int]:
    cleaned = s.replace(",", "").replace("−", "-").replace("＋", "+").replace(" ", "")
    val = float(cleaned)
    if "." in cleaned:
        dec = len(cleaned.split(".", 1)[1])
    else:
        dec = 0
    return val, dec


def add_metric(entries: List[MetricEntry], source: str, path: str,
               category: str, val: float, note: str = "") -> None:
    if isinstance(val, bool) or val is None:
        return
    if not isinstance(val, (int, float)) or math.isnan(val) or math.isinf(val):
        return
    entries.append(MetricEntry(source=source, path=path, category=category,
                               value=float(val), note=note))


def index_verified_metrics(data: Dict[str, Any]) -> List[MetricEntry]:
    entries: List[MetricEntry] = []

    def walk(obj: Any, prefix: str) -> None:
        if isinstance(obj, dict):
            pid = obj.get("period_id")
            if pid and not prefix.endswith(f"[{pid}]"):
                pass
            for k, v in obj.items():
                p = f"{prefix}.{k}" if prefix else k
                walk(v, p)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                tag = item.get("period_id") if isinstance(item, dict) and item.get("period_id") else str(idx)
                walk(item, f"{prefix}[{tag}]")
        elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
            kl = prefix.lower()
            if ".scale_yi." in kl or "yi" in kl.split(".")[-1]:
                add_metric(entries, "verified_metrics", prefix, "amount_yi", obj)
            elif kl.endswith("_pct") or "margin" in kl or "yoy_pct" in kl or "qoq_pct" in kl or "share_of" in kl or "ratio_pct" in kl:
                add_metric(entries, "verified_metrics", prefix, "pct", obj)
            elif kl.endswith("_x") or "coverage" in kl or "realization" in kl or "cash_ratio" in kl or "cash_content" in kl or "multiplier" in kl:
                add_metric(entries, "verified_metrics", prefix, "multiple", obj)
            elif kl.endswith("_days"):
                add_metric(entries, "verified_metrics", prefix, "days", obj)
            else:
                # Generic numeric leaf (e.g., parent_vs_consolidated ratios or diff_yuan)
                if "pct" in kl or "ratio" in kl:
                    add_metric(entries, "verified_metrics", prefix, "pct", obj)
                elif "diff_yuan" not in kl and "total_periods" not in kl and "unit_multiplier" not in kl:
                    add_metric(entries, "verified_metrics", prefix, "amount_yi", obj)
                    add_metric(entries, "verified_metrics", prefix, "multiple", obj)

    walk(data, "")
    return entries


def index_report_metrics(data: Dict[str, Any]) -> List[MetricEntry]:
    entries: List[MetricEntry] = []

    def walk(obj: Any, prefix: str) -> None:
        if isinstance(obj, dict):
            for k, v in obj.items():
                p = f"{prefix}.{k}" if prefix else k
                walk(v, p)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                walk(item, f"{prefix}[{idx}]")
        elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
            kl = prefix.lower()
            leaf = kl.split(".")[-1]
            # Percentages
            if leaf.endswith("_pct") or "pct" in leaf or "_pct." in kl or "margin" in leaf or "yield" in leaf or "payout" in leaf:
                add_metric(entries, "report_metrics", prefix, "pct", obj)
            # Multiples
            elif leaf.endswith("_x") or "_over_" in leaf or "cover" in leaf:
                add_metric(entries, "report_metrics", prefix, "multiple", obj)
            # Days
            elif leaf.endswith("_days") or "working_capital_days" in kl:
                add_metric(entries, "report_metrics", prefix, "days", obj)
            # Share counts
            elif "shares" in leaf:
                if leaf.endswith("_m"):
                    add_metric(entries, "report_metrics", prefix, "shares_yi", obj / 100.0, note="百萬股→億股")
                elif obj > 1e7:
                    add_metric(entries, "report_metrics", prefix, "shares_yi", obj / 1e8, note="股→億股")
            # Amounts in billions (bn -> 10 億)
            elif leaf.endswith("_bn") or "_bn_" in leaf:
                add_metric(entries, "report_metrics", prefix, "amount_yi", obj * 10.0, note="十億→億")
                add_metric(entries, "report_metrics", prefix, "amount_unit", obj, note="bn")
            # Amounts in millions (m -> /100 億)
            elif leaf.endswith("_m"):
                add_metric(entries, "report_metrics", prefix, "amount_yi", obj / 100.0, note="百萬→億")
                add_metric(entries, "report_metrics", prefix, "amount_unit", obj, note="百萬")
            # Amounts in thousands (k -> /100000 億)
            elif leaf.endswith("_k"):
                add_metric(entries, "report_metrics", prefix, "amount_yi", obj / 100000.0, note="千→億")
                add_metric(entries, "report_metrics", prefix, "amount_unit", obj, note="千")
            # Per-share / price / eps
            elif any(w in leaf for w in ("price_hkd", "bvps", "tnav_per_share", "eps_")):
                add_metric(entries, "report_metrics", prefix, "amount_unit", obj, note="每股/單價")
            # Five-year / receivables_ageing / adjusted_profit_reported (in thousands)
            elif any(s in kl for s in ("five_year.", "receivables_ageing.", "adjusted_profit_reported.")):
                if "eps_" in kl:
                    add_metric(entries, "report_metrics", prefix, "amount_unit", obj)
                elif "roe_pct" in kl or "yoy_pct" in kl or "change_pct" in kl or "share_of" in kl:
                    add_metric(entries, "report_metrics", prefix, "pct", obj)
                else:
                    add_metric(entries, "report_metrics", prefix, "amount_yi", obj / 100000.0, note="千→億")
                    add_metric(entries, "report_metrics", prefix, "amount_unit", obj, note="千")
            else:
                add_metric(entries, "report_metrics", prefix, "amount_unit", obj)

    walk(data, "")
    return entries


def index_raw_extracted(data: Dict[str, Any]) -> List[MetricEntry]:
    entries: List[MetricEntry] = []
    mult = float((data.get("meta") or {}).get("unit_multiplier") or 1.0)
    to_yi = mult / 1e8  # e.g., mult=1000 -> /100000

    def walk(obj: Any, prefix: str) -> None:
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k in ("meta", "source", "page", "notes_text", "comment"):
                    continue
                p = f"{prefix}.{k}" if prefix else k
                walk(v, p)
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                tag = item.get("period_id") if isinstance(item, dict) and item.get("period_id") else str(idx)
                walk(item, f"{prefix}[{tag}]")
        elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
            if abs(obj) >= 100:
                add_metric(entries, "raw_extracted", prefix, "amount_yi", obj * to_yi, note=f"原表×{int(mult)}→億")
                add_metric(entries, "raw_extracted", prefix, "amount_unit", obj, note="原表數")

    walk(data, "")
    return entries


# Regexes for extracting numbers from report_v1.md
RE_AMOUNT_YI = re.compile(
    r"(?P<sign>[-−+＋])?\s*(?:(?:US\$|HK\$|RMB|CNY|人民幣|美元|港元)\s*)?"
    r"(?P<sign2>[-−+＋])?(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*億(?:美元|港元|元|人民幣)?(?!股|份)"
)
RE_SHARES_YI = re.compile(
    r"(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*億股"
)
RE_PCT = re.compile(
    r"(?P<sign>[-−+＋])?(?P<num>\d+(?:\.\d+)?)\s*(?P<unit>%|pp)(?![A-Za-z])"
)
RE_MULT = re.compile(
    r"(?P<sign>[-−+＋])?(?P<num>\d+(?:\.\d+)?)\s*(?:倍|[xX])(?![A-Za-z0-9])"
)
RE_DAYS = re.compile(
    r"(?P<num>\d+(?:\.\d+)?)\s*天"
)
RE_PER_SHARE = re.compile(
    r"(?:HK\$|US\$)\s*(?P<sign>[-−+＋])?(?P<num>\d+(?:\.\d+)?)(?!\s*億)"
)


def extract_tokens(md_text: str) -> List[ExtractedToken]:
    tokens: List[ExtractedToken] = []
    lines = md_text.splitlines()
    in_code = False
    table_yi_cols: List[int] = []

    for idx, line in enumerate(lines, start=1):
        s = line.strip()
        if idx == 1 and s == "---":
            continue
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue

        # Track markdown tables whose column header specifies 億
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                continue
            if any("億" in c for c in cells) and not any(re.fullmatch(r"[-−+＋]?\d[\d,\.]*", c.replace("*", "")) for c in cells):
                table_yi_cols = [i for i, c in enumerate(cells) if "億" in c and "股" not in c]
            elif table_yi_cols:
                for col_i in table_yi_cols:
                    if col_i < len(cells):
                        cell = cells[col_i].replace("*", "").strip()
                        m_cell = re.fullmatch(r"(?P<sign>[-−+＋])?(?P<num>\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)", cell)
                        if m_cell:
                            v, dec = parse_num((m_cell.group("sign") or "") + m_cell.group("num"))
                            tokens.append(ExtractedToken(
                                line_no=idx, raw_text=f"{cell}（表列億）",
                                category="amount_yi", value=v, decimals=dec,
                                context=s[:100], allow_abs=bool(NEG_CONTEXT_RE.search(s))
                            ))
        else:
            table_yi_cols = []

        allow_abs = bool(NEG_CONTEXT_RE.search(line))
        seen_spans: List[Tuple[int, int]] = []

        def overlaps(span: Tuple[int, int]) -> bool:
            return any(not (span[1] <= a or span[0] >= b) for a, b in seen_spans)

        # 1. Shares (億股)
        for m in RE_SHARES_YI.finditer(line):
            seen_spans.append(m.span())
            v, dec = parse_num(m.group("num"))
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "shares_yi", v, dec, s[:100], False))

        # 2. Amounts in 億
        for m in RE_AMOUNT_YI.finditer(line):
            if overlaps(m.span()):
                continue
            seen_spans.append(m.span())
            sign = m.group("sign") or m.group("sign2") or ""
            v, dec = parse_num(sign + m.group("num"))
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "amount_yi", v, dec, s[:100], allow_abs))

        # 3. Percentages / pp
        for m in RE_PCT.finditer(line):
            if overlaps(m.span()):
                continue
            seen_spans.append(m.span())
            v, dec = parse_num((m.group("sign") or "") + m.group("num"))
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "pct", v, dec, s[:100], allow_abs))

        # 4. Multiples (倍 / x)
        for m in RE_MULT.finditer(line):
            if overlaps(m.span()):
                continue
            # Skip grid layouts like 3x2 or 3×2
            after = line[m.end():min(len(line), m.end() + 2)]
            if re.search(r"\d", after):
                continue
            seen_spans.append(m.span())
            v, dec = parse_num((m.group("sign") or "") + m.group("num"))
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "multiple", v, dec, s[:100], False))

        # 5. Days (天) — skip "90 天以上" age bucket thresholds unless matched
        for m in RE_DAYS.finditer(line):
            if overlaps(m.span()):
                continue
            seen_spans.append(m.span())
            v, dec = parse_num(m.group("num"))
            # Ignore common ageing buckets like 30天/60天/90天/180天/365天
            if dec == 0 and int(v) in (30, 60, 90, 120, 180, 360, 365):
                continue
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "days", v, dec, s[:100], False))

        # 6. Per-share / price (HK$ / US$)
        for m in RE_PER_SHARE.finditer(line):
            if overlaps(m.span()):
                continue
            seen_spans.append(m.span())
            v, dec = parse_num((m.group("sign") or "") + m.group("num"))
            tokens.append(ExtractedToken(idx, m.group(0).strip(), "amount_unit", v, dec, s[:100], allow_abs))

    return tokens


def match_token(tok: ExtractedToken, by_cat: Dict[str, List[MetricEntry]], tol: float) -> Tuple[str, Optional[MetricEntry], Optional[float]]:
    candidates = by_cat.get(tok.category, [])
    if not candidates:
        return "UNMATCHED", None, None

    best_entry: Optional[MetricEntry] = None
    best_diff = float("inf")
    best_status = "UNMATCHED"

    round_tol = 0.5 * (10 ** (-tok.decimals)) + 1e-9

    for e in candidates:
        diffs = [abs(tok.value - e.value)]
        if tok.allow_abs and tok.value > 0 and e.value < 0:
            diffs.append(abs(tok.value - abs(e.value)))
        d = min(diffs)

        if d <= tol + 1e-9:
            if d < best_diff or best_status != "EXACT_MATCH":
                best_diff = d
                best_entry = e
                best_status = "EXACT_MATCH"
        elif best_status != "EXACT_MATCH":
            # Check clean rounding at the report's displayed decimal precision
            ev = abs(e.value) if (tok.allow_abs and tok.value > 0 and e.value < 0) else e.value
            if round(ev, tok.decimals) == tok.value or d <= round_tol:
                if best_status != "ROUNDED_MATCH" or d < best_diff:
                    best_diff = d
                    best_entry = e
                    best_status = "ROUNDED_MATCH"
            elif best_status not in ("ROUNDED_MATCH",):
                # Near mismatch window: strictly > tol (0.01) and <= 0.10 (catches off-by-few-hundredths errors without noisy false positives)
                near_window = 0.10
                if d <= near_window and d < best_diff:
                    best_diff = d
                    best_entry = e
                    best_status = "NEAR_MISMATCH"

    return best_status, best_entry, (best_diff if best_entry is not None else None)


def render_report(md_path: Path, sources: List[str], tol: float,
                  results: List[Tuple[ExtractedToken, str, Optional[MetricEntry], Optional[float]]]) -> str:
    exact = [r for r in results if r[1] == "EXACT_MATCH"]
    rounded = [r for r in results if r[1] == "ROUNDED_MATCH"]
    near = [r for r in results if r[1] == "NEAR_MISMATCH"]
    unmatched = [r for r in results if r[1] == "UNMATCHED"]
    total = len(results)
    matched = len(exact) + len(rounded)
    cov = (matched / total * 100.0) if total else 0.0

    lines: List[str] = [
        "# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）",
        "",
        "| 項目 | 值 |",
        "|---|---|",
        f"| 受檢報告 | `{md_path}` |",
        f"| 對照底稿 | {', '.join(f'`{s}`' for s in sources)} |",
        f"| 嚴格容差 | `±{tol}`（億元／百分點／倍數／天） |",
        f"| 抽取數值總數 | {total} |",
        f"| `EXACT_MATCH`（差值 ≤ {tol}） | {len(exact)} |",
        f"| `ROUNDED_MATCH`（報告取整吻合） | {len(rounded)} |",
        f"| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | {len(near)} |",
        f"| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | {len(unmatched)} |",
        f"| JSON 自動命中率 | {cov:.1f}% ({matched}/{total}) |",
        "",
        "> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。",
        "",
    ]

    lines.append("## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）")
    lines.append("")
    if not near:
        lines.append("無 `NEAR_MISMATCH` 項目。")
    else:
        lines.append("| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |")
        lines.append("|---:|---|---|---:|---:|---:|---|---|")
        for tok, _, entry, diff in near:
            assert entry is not None and diff is not None
            ctx = tok.context.replace("|", "\\|")
            lines.append(
                f"| L{tok.line_no} | `{tok.raw_text}` | {tok.category} | {tok.value:g} | "
                f"{entry.value:.4f} | {diff:.4f} | `{entry.source}::{entry.path}` | {ctx[:60]} |"
            )
    lines.append("")

    lines.append("## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）")
    lines.append("")
    lines.append("| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |")
    lines.append("|---:|---|---|---:|---:|---:|---|---|")
    for tok, status, entry, diff in exact + rounded:
        assert entry is not None and diff is not None
        note_s = f"（{entry.note}）" if entry.note else ""
        lines.append(
            f"| L{tok.line_no} | `{tok.raw_text}` | {tok.category} | {tok.value:g} | "
            f"{entry.value:.4f} | {diff:.4f} | `{entry.source}::{entry.path}`{note_s} | {status} |"
        )
    lines.append("")

    lines.append("## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）")
    lines.append("")
    if not unmatched:
        lines.append("無 `UNMATCHED` 項目。")
    else:
        lines.append("| 行號 | 報告原文 | 類別 | 數值 | 上下文 |")
        lines.append("|---:|---|---|---:|---|")
        for tok, _, _, _ in unmatched:
            ctx = tok.context.replace("|", "\\|")
            lines.append(f"| L{tok.line_no} | `{tok.raw_text}` | {tok.category} | {tok.value:g} | {ctx[:70]} |")
    lines.append("")

    return "\n".join(lines)


def extract_chart_tokens(charts_obj: Dict[str, Any]) -> List[ExtractedToken]:
    """從 charts_v1.json 抽取圖表序列數值，納入確定性核對。"""
    tokens: List[ExtractedToken] = []
    for fid, c in (charts_obj or {}).items():
        if not isinstance(c, dict):
            continue
        title = str(c.get("title") or fid)
        opt = c.get("option") or {}
        # 依標題或軸名稱推斷單位類別
        y_raw = opt.get("yAxis")
        y_axes = y_raw if isinstance(y_raw, list) else ([y_raw] if isinstance(y_raw, dict) else [])
        for s_idx, s in enumerate(opt.get("series") or []):
            if not isinstance(s, dict):
                continue
            sname = str(s.get("name") or f"series{s_idx}")
            yi = int(s.get("yAxisIndex", 0))
            y_name = str(y_axes[yi].get("name") or "") if yi < len(y_axes) and isinstance(y_axes[yi], dict) else ""
            hint = f"{title} {sname} {y_name}"
            if "%" in hint or "率" in hint or "增速" in hint or "佔比" in hint:
                cat = "pct"
            elif "倍" in hint or "獲現" in hint:
                cat = "multiple"
            elif "天" in hint:
                cat = "days"
            elif "億" in hint:
                cat = "amount_yi"
            else:
                continue
            for pt_i, pt in enumerate(s.get("data") or []):
                val = pt.get("value") if isinstance(pt, dict) else pt
                if isinstance(val, (int, float)) and not isinstance(val, bool):
                    sval = str(val)
                    dec = len(sval.split(".", 1)[1]) if "." in sval else 0
                    tokens.append(ExtractedToken(
                        line_no=0,
                        raw_text=f"{fid}:{sname}[{pt_i}]={val}",
                        category=cat,
                        value=float(val),
                        decimals=dec,
                        context=f"charts_v1.json {fid} ({sname})",
                        allow_abs=False,
                    ))
    return tokens


def main() -> None:
    ap = argparse.ArgumentParser(description="確定性數值核對閘門：比對 report_v1.md（與 charts_v1.json）對照 metrics JSON")
    ap.add_argument("--code", default=None, help="股票代碼（預設讀寫 workspace/<code>/）")
    ap.add_argument("--md", default=None, help="報告 Markdown 路徑")
    ap.add_argument("--charts", default=None, help="charts_v1.json 路徑（可選，存在時自動核對圖表數據）")
    ap.add_argument("--verified", default=None, help="verified_metrics.json 路徑")
    ap.add_argument("--metrics", default=None, help="report_metrics.json 路徑（可選）")
    ap.add_argument("--raw", default=None, help="raw_extracted.json 路徑（可選）")
    ap.add_argument("--out", default=None, help="輸出 Markdown 路徑")
    ap.add_argument("--tol", type=float, default=0.01, help="嚴格容差（預設 0.01）")
    ap.add_argument("--strict", action="store_true", help="若有 NEAR_MISMATCH 則以退出碼 2 終止")
    args = ap.parse_args()

    ws_base = Path("workspace") / args.code if args.code else Path("workspace")
    md_path = Path(args.md) if args.md else ws_base / "report_v1.md"
    charts_path = Path(args.charts) if args.charts else ws_base / "charts_v1.json"
    v_path = Path(args.verified) if args.verified else ws_base / "verified_metrics.json"
    m_path = Path(args.metrics) if args.metrics else ws_base / "report_metrics.json"
    r_path = Path(args.raw) if args.raw else ws_base / "raw_extracted.json"
    out_path = Path(args.out) if args.out else ws_base / "number_check.md"

    if not md_path.is_file():
        sys.exit(f"[ERROR] 找不到報告檔：{md_path}")

    entries: List[MetricEntry] = []
    sources: List[str] = []

    if v_path.is_file():
        entries.extend(index_verified_metrics(json.loads(v_path.read_text(encoding="utf-8"))))
        sources.append(str(v_path))
    else:
        sys.exit(f"[ERROR] 找不到底稿檔：{v_path}")

    if m_path.is_file():
        entries.extend(index_report_metrics(json.loads(m_path.read_text(encoding="utf-8"))))
        sources.append(str(m_path))

    if r_path.is_file():
        entries.extend(index_raw_extracted(json.loads(r_path.read_text(encoding="utf-8"))))
        sources.append(str(r_path))

    by_cat: Dict[str, List[MetricEntry]] = {}
    for e in entries:
        by_cat.setdefault(e.category, []).append(e)

    tokens = extract_tokens(md_path.read_text(encoding="utf-8"))
    if charts_path.is_file():
        tokens.extend(extract_chart_tokens(json.loads(charts_path.read_text(encoding="utf-8"))))
    results = [(tok, *match_token(tok, by_cat, args.tol)) for tok in tokens]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    report_md = render_report(md_path, sources, args.tol, results)
    out_path.write_text(report_md, encoding="utf-8")

    n_exact = sum(1 for r in results if r[1] == "EXACT_MATCH")
    n_round = sum(1 for r in results if r[1] == "ROUNDED_MATCH")
    n_near = sum(1 for r in results if r[1] == "NEAR_MISMATCH")
    n_unm = sum(1 for r in results if r[1] == "UNMATCHED")
    print(f"[OK] {out_path} | total={len(results)} exact={n_exact} rounded={n_round} near_mismatch={n_near} unmatched={n_unm}")
    if args.strict and n_near > 0:
        sys.exit(2)


if __name__ == "__main__":
    main()
