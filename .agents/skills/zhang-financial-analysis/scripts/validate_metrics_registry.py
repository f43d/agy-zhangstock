#!/usr/bin/env python3
"""
Pure-Stdlib Apache Ossie (v0.3.0.dev0) Metric Registry Validator for f43d/agy-zhangstock.

Zero third-party dependencies (100% Python stdlib):
  1. Parses human-readable block YAML (plus JSON-in-YAML fallback) with duplicate-key detection.
  2. Validates Apache Ossie v0.3.0.dev0 flat semantic-model structure & AGY_CERTIFIED governance metadata.
  3. Verifies exact accounting-identity, core-profit, asset-restructuring, standalone-quarter, and TTM
     formula parity between scripts/metrics_registry.yaml and scripts/verify_financials.py without
     modifying any proprietary scoring or red/amber heuristic logic.

Usage:
  python3 scripts/validate_metrics_registry.py
  python3 scripts/validate_metrics_registry.py --check-fixtures
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent


def _find_repo_root(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "tests").is_dir() and (p / "AGENTS.md").is_file():
            return p
    return start.parent


REPO_ROOT = _find_repo_root(SCRIPT_DIR)
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))


# ---------------------------------------------------------------------------
# Pure-Stdlib YAML Subset Parser (Block Mappings, Sequences, Scalars, Comments)
# ---------------------------------------------------------------------------

def _strip_comment(line: str) -> str:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _split_top_level(text: str, sep: str = ",") -> List[str]:
    parts: List[str] = []
    buf: List[str] = []
    depth = 0
    in_single = False
    in_double = False
    escaped = False
    for ch in text:
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\" and in_double:
            buf.append(ch)
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif not in_single and not in_double:
            if ch in "[{":
                depth += 1
            elif ch in "]}":
                depth -= 1
            elif ch == sep and depth == 0:
                parts.append("".join(buf).strip())
                buf = []
                continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if val == "":
        return ""
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        if val.startswith('"'):
            return json.loads(val)
        return val[1:-1].replace("''", "'")
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(item) for item in _split_top_level(inner, ",")]
    if val.startswith("{") and val.endswith("}"):
        inner = val[1:-1].strip()
        if not inner:
            return {}
        out: Dict[str, Any] = {}
        for item in _split_top_level(inner, ","):
            k, v = _split_key_value(item)
            if k in out:
                raise ValueError(f"Duplicate key in inline mapping: {k}")
            out[k] = _parse_scalar(v)
        return out
    low = val.lower()
    if low in ("null", "~"):
        return None
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        if val.startswith(("0x", "0X")):
            return int(val, 16)
        if "." not in val and "e" not in low:
            return int(val)
        return float(val)
    except ValueError:
        return val


def _split_key_value(text: str) -> Tuple[str, str]:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(text):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == ":" and not in_single and not in_double:
            if idx + 1 == len(text) or text[idx + 1].isspace():
                key_raw = text[:idx].strip()
                val_raw = text[idx + 1:].strip()
                return str(_parse_scalar(key_raw)), val_raw
    raise ValueError(f"Invalid YAML mapping entry (missing ': '): {text!r}")


def parse_yaml_stdlib(text: str) -> Any:
    stripped = text.lstrip("\ufeff").strip()
    if not stripped:
        return {}
    if stripped.startswith(("{", "[")):
        return json.loads(stripped)

    tokens: List[Tuple[int, str]] = []
    for raw_line in text.lstrip("\ufeff").splitlines():
        cleaned = _strip_comment(raw_line)
        if not cleaned.strip():
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        if "\t" in cleaned[:indent]:
            raise ValueError(f"Tab indentation not permitted in YAML: {raw_line!r}")
        tokens.append((indent, cleaned[indent:]))

    def parse_block(idx: int, min_indent: int) -> Tuple[Any, int]:
        if idx >= len(tokens):
            return None, idx
        cur_indent, cur_text = tokens[idx]
        if cur_indent < min_indent:
            return None, idx
        if cur_text == "-" or cur_text.startswith("- "):
            return parse_seq(idx, cur_indent)
        return parse_map(idx, cur_indent)

    def parse_seq(idx: int, seq_indent: int) -> Tuple[List[Any], int]:
        items: List[Any] = []
        while idx < len(tokens):
            indent, text_line = tokens[idx]
            if indent < seq_indent:
                break
            if indent != seq_indent or not (text_line == "-" or text_line.startswith("- ")):
                break
            rest = text_line[1:].strip()
            idx += 1
            if not rest:
                val, idx = parse_block(idx, seq_indent + 1)
                items.append(val)
                continue
            has_kv = False
            try:
                k, v = _split_key_value(rest)
                has_kv = True
            except ValueError:
                has_kv = False
            if has_kv:
                entry: Dict[str, Any] = {}
                item_map_indent = seq_indent + 2
                if v == "":
                    child, idx = parse_block(idx, item_map_indent + 1)
                    entry[k] = child
                else:
                    entry[k] = _parse_scalar(v)
                if idx < len(tokens) and tokens[idx][0] >= item_map_indent:
                    sibling_indent = tokens[idx][0]
                    while idx < len(tokens) and tokens[idx][0] == sibling_indent:
                        s_text = tokens[idx][1]
                        if s_text == "-" or s_text.startswith("- "):
                            break
                        sk, sv = _split_key_value(s_text)
                        if sk in entry:
                            raise ValueError(f"Duplicate YAML key: {sk}")
                        idx += 1
                        if sv == "":
                            child, idx = parse_block(idx, sibling_indent + 1)
                            entry[sk] = child
                        else:
                            entry[sk] = _parse_scalar(sv)
                items.append(entry)
            else:
                items.append(_parse_scalar(rest))
        return items, idx

    def parse_map(idx: int, map_indent: int) -> Tuple[Dict[str, Any], int]:
        mapping: Dict[str, Any] = {}
        while idx < len(tokens):
            indent, text_line = tokens[idx]
            if indent < map_indent:
                break
            if indent != map_indent:
                raise ValueError(f"Unexpected indentation ({indent} vs {map_indent}): {text_line!r}")
            if text_line == "-" or text_line.startswith("- "):
                break
            k, v = _split_key_value(text_line)
            if k in mapping:
                raise ValueError(f"Duplicate YAML key: {k}")
            idx += 1
            if v == "":
                child, idx = parse_block(idx, map_indent + 1)
                mapping[k] = child
            else:
                mapping[k] = _parse_scalar(v)
        return mapping, idx

    result, next_idx = parse_block(0, 0)
    if next_idx != len(tokens):
        raise ValueError(f"Unconsumed trailing YAML content at token {next_idx}: {tokens[next_idx]!r}")
    return result


def load_registry(path: Path) -> Dict[str, Any]:
    data = parse_yaml_stdlib(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Registry root must be a YAML mapping")
    return data


# ---------------------------------------------------------------------------
# Apache Ossie v0.3.0.dev0 Structural & Governance Validator
# ---------------------------------------------------------------------------

def get_agy_extension(metric: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    for ext in metric.get("custom_extensions") or []:
        if isinstance(ext, dict) and ext.get("vendor_name") == "AGY_CERTIFIED":
            data = ext.get("data")
            if isinstance(data, dict):
                return data
    return None


def validate_ossie_structure(registry: Dict[str, Any], expected_min_metrics: int = 14) -> List[str]:
    errors: List[str] = []
    if "semantic_model" in registry:
        errors.append("Legacy 'semantic_model' wrapper found; Apache Ossie v0.3.0.dev0 requires flat root keys.")
    for key in ("version", "name", "description", "datasets", "metrics", "ai_context"):
        if key not in registry or registry[key] is None:
            errors.append(f"Missing required Apache Ossie root key: '{key}'")

    version = str(registry.get("version") or "")
    if not version.startswith("0.3."):
        errors.append(f"Expected Apache Ossie 0.3.x version, got '{version}'")

    datasets = registry.get("datasets") or []
    if not isinstance(datasets, list) or not datasets:
        errors.append("'datasets' must be a non-empty list")

    metrics = registry.get("metrics") or []
    if not isinstance(metrics, list) or len(metrics) < expected_min_metrics:
        errors.append(f"Expected at least {expected_min_metrics} certified metrics, found {len(metrics) if isinstance(metrics, list) else 0}")
    else:
        m_names = set()
        for m in metrics:
            mn = m.get("name")
            if not mn:
                errors.append("Metric missing 'name'")
                continue
            if mn in m_names:
                errors.append(f"Duplicate metric name: '{mn}'")
            m_names.add(mn)
            if not m.get("description"):
                errors.append(f"Metric '{mn}' missing 'description'")
            dialects = (m.get("expression") or {}).get("dialects") or []
            dialect_names = {d.get("dialect") for d in dialects if isinstance(d, dict) and d.get("expression")}
            if "ANSI_SQL" not in dialect_names or "PYTHON_STDLIB" not in dialect_names:
                errors.append(f"Metric '{mn}' must define both ANSI_SQL and PYTHON_STDLIB expression dialects")
            if not isinstance(m.get("ai_context"), dict) or not m["ai_context"].get("instructions"):
                errors.append(f"Metric '{mn}' missing structured 'ai_context.instructions'")
            ext = get_agy_extension(m)
            if ext is None:
                errors.append(f"Metric '{mn}' missing AGY_CERTIFIED custom_extension")
            else:
                if ext.get("tier") != "certified":
                    errors.append(f"Metric '{mn}' AGY_CERTIFIED tier must be 'certified'")
                for req_k in ("owner", "unit", "output_json_path", "tolerance", "null_policy"):
                    if req_k not in ext:
                        errors.append(f"Metric '{mn}' AGY_CERTIFIED missing '{req_k}'")

    return errors


# ---------------------------------------------------------------------------
# Deterministic Parity Verification Against verify_financials.py
# ---------------------------------------------------------------------------

def _close(a: Optional[float], b: Optional[float], tol: float) -> bool:
    if a is None or b is None:
        return False
    return math.isclose(float(a), float(b), abs_tol=tol)


def verify_zhangstock_parity(
    registry: Dict[str, Any],
    raw_extracted: Dict[str, Any],
) -> Tuple[List[Dict[str, Any]], List[str]]:
    """Verify all 14 certified metrics in metrics_registry.yaml match verify_financials.py."""
    import verify_financials as vf  # noqa: E402

    meta = raw_extracted.get("meta", {})
    default_mult = float(meta.get("unit_multiplier", 1.0))
    periods = [vf.normalize_period_units(p, default_mult) for p in raw_extracted.get("periods", [])]
    computed = [vf.compute_period_metrics(p) for p in periods]
    derived = vf.derive_standalone_and_ttm(periods)

    raw_by_id = {p["period_id"]: p for p in periods}
    comp_by_id = {c["period_id"]: c for c in computed}
    standalone_by_id = {s["period_id"]: s for s in derived["standalone"]}
    ttm_by_id = {t["period_id"]: t for t in derived["ttm"]}

    # Use 2025FY as anchor annual period
    fy_id = next(pid for pid in comp_by_id if pid.endswith("FY"))
    p_fy = raw_by_id[fy_id]
    c_fy = comp_by_id[fy_id]
    bs = p_fy.get("balance_sheet", {})
    inc = p_fy.get("income_statement", {})
    cf = p_fy.get("cash_flow", {})
    notes = p_fy.get("notes", {})

    metrics_by_name = {m["name"]: m for m in registry.get("metrics") or []}
    checks: List[Dict[str, Any]] = []
    failures: List[str] = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append({"metric": name, "passed": passed, "detail": detail})
        if not passed:
            failures.append(f"{name}: {detail}")

    # 1-3. Accounting identity checks
    id_map = {chk["check"]: chk for chk in c_fy["identity_checks"]}
    bs_ext = get_agy_extension(metrics_by_name["accounting_identity_bs_balance"]) or {}
    bs_chk = next((v for k, v in id_map.items() if "Total Assets == Liabilities + Equity" in k), None)
    tol_ok = math.isclose(float(bs_ext["min_tolerance_yuan"]), 10000.0, abs_tol=1e-6) and math.isclose(float(bs_ext["unit_rounding_factor"]), 2.0, abs_tol=1e-6)
    record("accounting_identity_bs_balance", tol_ok and bs_chk is not None and bs_chk["status"] == "PASS", f"tol_ok={tol_ok}, status={bs_chk['status'] if bs_chk else None}")

    cash_chk = next((v for k, v in id_map.items() if "Monetary Funds - Restricted Cash" in k), None)
    record("accounting_identity_cash_reconciliation", cash_chk is not None and cash_chk["status"] == "PASS", f"status={cash_chk['status'] if cash_chk else None}")

    cf_chk = next((v for k, v in id_map.items() if "OCF + ICF + FCF + FX" in k), None)
    record("accounting_identity_cashflow_closure", cf_chk is not None and cf_chk["status"] == "PASS", f"status={cf_chk['status'] if cf_chk else None}")

    # 4. unrestricted_cash
    ext = get_agy_extension(metrics_by_name["unrestricted_cash"]) or {}
    yi_div = float(ext["yi_divisor"])
    const_ok = math.isclose(yi_div, vf.YI, abs_tol=1e-6)
    unrest_yuan = float(bs["monetary_funds"]) - float(bs.get("restricted_cash") or 0.0)
    exp = round(unrest_yuan / yi_div, 4)
    act = c_fy["scale_yi"]["unrestricted_cash"]
    record("unrestricted_cash", const_ok and _close(exp, act, float(ext["tolerance"])), f"const_ok={const_ok}, expected={exp}, actual={act}")

    # 5. true_st_ibd
    ext = get_agy_extension(metrics_by_name["true_st_ibd"]) or {}
    st_ibd_yuan = float(bs.get("short_term_borrowings") or 0.0) + max(
        0.0, float(bs.get("non_current_liab_due_1y") or 0.0) - float(notes.get("nc_liab_due_1y_non_interest") or 0.0)
    )
    exp = round(st_ibd_yuan / vf.YI, 4)
    act = c_fy["scale_yi"]["true_st_ibd"]
    record("true_st_ibd", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 6. true_ibd_incl_lease
    ext = get_agy_extension(metrics_by_name["true_ibd_incl_lease"]) or {}
    tot_ibd_yuan = (
        st_ibd_yuan
        + float(bs.get("long_term_borrowings") or 0.0)
        + float(bs.get("bonds_payable") or 0.0)
        + float(bs.get("lease_liabilities") or 0.0)
    )
    exp = round(tot_ibd_yuan / vf.YI, 4)
    act = c_fy["scale_yi"]["true_ibd_incl_lease"]
    record("true_ibd_incl_lease", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 7. unrestricted_cash_to_st_debt_x
    ext = get_agy_extension(metrics_by_name["unrestricted_cash_to_st_debt_x"]) or {}
    exp = round(unrest_yuan / st_ibd_yuan, 2)
    act = c_fy["ratios"]["unrestricted_cash_to_st_debt_x"]
    record("unrestricted_cash_to_st_debt_x", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 8. operating_assets_broad
    ext = get_agy_extension(metrics_by_name["operating_assets_broad"]) or {}
    inv_keys = (
        "trading_financial_assets", "derivative_financial_assets", "debt_investments",
        "other_debt_investments", "other_equity_investments",
        "other_non_current_financial_assets", "long_term_equity_investments",
    )
    inv_assets = sum(float(bs.get(k) or 0.0) for k in inv_keys)
    gw = float(bs.get("goodwill") or 0.0)
    exp = round((float(bs["total_assets"]) - inv_assets - gw) / vf.YI, 4)
    act = c_fy["scale_yi"]["operating_assets_broad"]
    record("operating_assets_broad", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 9. core_profit_full_fin
    ext = get_agy_extension(metrics_by_name["core_profit_full_fin"]) or {}
    cp_full_yuan = (
        float(inc["revenue"])
        - float(inc["operating_cost"])
        - float(inc.get("taxes_and_surcharges") or 0.0)
        - float(inc.get("selling_expenses") or 0.0)
        - float(inc.get("admin_expenses") or 0.0)
        - float(inc.get("rd_expenses") or 0.0)
        - float(inc.get("finance_expenses") or 0.0)
    )
    exp = round(cp_full_yuan / vf.YI, 4)
    act = c_fy["scale_yi"]["core_profit_full_fin"]
    record("core_profit_full_fin", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 10. core_profit_int_only
    ext = get_agy_extension(metrics_by_name["core_profit_int_only"]) or {}
    cp_int_yuan = (
        float(inc["revenue"])
        - float(inc["operating_cost"])
        - float(inc.get("taxes_and_surcharges") or 0.0)
        - float(inc.get("selling_expenses") or 0.0)
        - float(inc.get("admin_expenses") or 0.0)
        - float(inc.get("rd_expenses") or 0.0)
        - float(inc["interest_expenses"])
    )
    exp = round(cp_int_yuan / vf.YI, 4)
    act = c_fy["scale_yi"]["core_profit_int_only"]
    record("core_profit_int_only", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 11. core_profit_cash_realization_x
    ext = get_agy_extension(metrics_by_name["core_profit_cash_realization_x"]) or {}
    denom = cp_full_yuan + float(inc.get("other_income") or 0.0)
    exp = round(float(cf["ocf"]) / denom, 2) if denom > 0 else None
    act = c_fy["ratios"]["core_profit_cash_realization_x"]
    record("core_profit_cash_realization_x", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 12. free_cash_flow
    ext = get_agy_extension(metrics_by_name["free_cash_flow"]) or {}
    exp = round((float(cf["ocf"]) - float(cf["capex_cash_paid"])) / vf.YI, 4)
    act = c_fy["scale_yi"]["free_cash_flow"]
    record("free_cash_flow", _close(exp, act, float(ext["tolerance"])), f"expected={exp}, actual={act}")

    # 13. standalone_quarter_flow_contract (Q2 = H1 - Q1, Q3 = Q3cum - H1, Q4 = FY - Q3cum)
    ext = get_agy_extension(metrics_by_name["standalone_quarter_flow_contract"]) or {}
    tol = float(ext["tolerance"])
    sq_ok = True
    sq_details = []
    for sq_id, curr_id, prev_id in (
        ("2025Q2_standalone", "2025H1", "2025Q1"),
        ("2025Q3_standalone", "2025Q3", "2025H1"),
        ("2025Q4_standalone", "2025FY", "2025Q3"),
    ):
        exp_rev = round((float(raw_by_id[curr_id]["income_statement"]["revenue"]) - float(raw_by_id[prev_id]["income_statement"]["revenue"])) / vf.YI, 4)
        act_rev = standalone_by_id[sq_id]["scale_yi"]["revenue"]
        ok = _close(exp_rev, act_rev, tol)
        sq_ok = sq_ok and ok
        sq_details.append(f"{sq_id}:{exp_rev} vs {act_rev}")
    record("standalone_quarter_flow_contract", sq_ok, ", ".join(sq_details))

    # 14. rolling_ttm_flow_contract (2026Q1_TTM = 2025FY - 2025Q1 + 2026Q1)
    ext = get_agy_extension(metrics_by_name["rolling_ttm_flow_contract"]) or {}
    tol = float(ext["tolerance"])
    exp_ttm_rev = round(
        (
            float(raw_by_id["2025FY"]["income_statement"]["revenue"])
            - float(raw_by_id["2025Q1"]["income_statement"]["revenue"])
            + float(raw_by_id["2026Q1"]["income_statement"]["revenue"])
        ) / vf.YI,
        4,
    )
    act_ttm_rev = ttm_by_id["2026Q1_TTM"]["scale_yi"]["revenue"]
    record("rolling_ttm_flow_contract", _close(exp_ttm_rev, act_ttm_rev, tol), f"2026Q1_TTM rev expected={exp_ttm_rev}, actual={act_ttm_rev}")

    return checks, failures


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Apache Ossie metrics_registry.yaml for agy-zhangstock.")
    parser.add_argument("--registry", default=str(SCRIPT_DIR / "metrics_registry.yaml"))
    parser.add_argument("--check-fixtures", action="store_true", help="Run formula parity checks against offline fixtures.")
    args = parser.parse_args(argv)

    registry = load_registry(Path(args.registry))
    errors = validate_ossie_structure(registry, expected_min_metrics=14)
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print(f"[OK] Apache Ossie v{registry['version']} structure valid ({len(registry['metrics'])} certified metrics)")

    if args.check_fixtures:
        raw_extracted = json.loads((REPO_ROOT / "tests" / "sample_raw_extracted.json").read_text(encoding="utf-8"))
        checks, failures = verify_zhangstock_parity(registry, raw_extracted)
        for chk in checks:
            tag = "PASS" if chk["passed"] else "FAIL"
            print(f"  [{tag}] {chk['metric']} — {chk['detail']}")
        if failures:
            print(f"[FAIL] {len(failures)} parity check(s) failed.", file=sys.stderr)
            return 1
        print(f"[OK] All {len(checks)} certified metric parity checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
