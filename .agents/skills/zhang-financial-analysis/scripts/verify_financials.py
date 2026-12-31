#!/usr/bin/env python3
"""
張氏財務分析確定性計算與會計恆等式核驗引擎 (Zero-Hallucination Financial Verifier)
用法:
  python3 verify_financials.py --input workspace/raw_extracted.json --output workspace/verified_metrics.json
輸入 JSON 格式預期包含:
  - meta: {stock_code, company_name, market, accounting_standard, industry, unit_multiplier}
  - periods: 按時間升序排列的各期財務字典 (period_id 如 "2025Q1", "2025H1", "2025Q3", "2025FY", "2026Q1", "2026H1")
"""

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))
import data_guard  # noqa: E402

YI = 1e8

FLOW_KEYS_INC = [
    "revenue", "operating_cost", "taxes_and_surcharges", "selling_expenses",
    "admin_expenses", "rd_expenses", "finance_expenses", "interest_expenses",
    "other_income", "investment_income", "operating_profit", "profit_before_tax",
    "net_profit", "net_profit_parent", "minority_profit",
]
FLOW_KEYS_CF = ["ocf", "icf", "fcf", "capex_cash_paid", "cash_received_from_sales"]

def safe_div(num: Optional[float], den: Optional[float]) -> Optional[float]:
    if num is None or den is None or abs(den) < 1e-9:
        return None
    return num / den

def pct_chg(curr: Optional[float], prev: Optional[float]) -> Optional[float]:
    if curr is None or prev is None or abs(prev) < 1e-9:
        return None
    return round((curr / prev - 1.0) * 100.0, 2)

def to_yi(val: Optional[float]) -> Optional[float]:
    return round(val / YI, 4) if val is not None else None

def get_num(d: Dict[str, Any], key: str, default: Optional[float] = None) -> Optional[float]:
    v = d.get(key, default)
    if v is None:
        return default
    return float(v)

def scale_dict_values(obj: Any, multiplier: float) -> Any:
    """將輸入報表中的金額依 unit_multiplier 統一換算為「元」"""
    if multiplier == 1.0:
        return obj
    if isinstance(obj, dict):
        return {k: scale_dict_values(v, multiplier) for k, v in obj.items()}
    if isinstance(obj, (int, float)) and not isinstance(obj, bool):
        return float(obj) * multiplier
    return obj

MONETARY_NOTE_KEYS = {
    "inventory_breakdown",
    "nc_liab_due_1y_non_interest",
    "non_current_contract_assets",
    "parent_ltei_subsidiaries",
}


def normalize_period_units(period: Dict[str, Any], default_multiplier: float) -> Dict[str, Any]:
    p = copy.deepcopy(period)
    mult = float(p.get("unit_multiplier", default_multiplier))
    p["_effective_multiplier"] = mult
    if mult != 1.0:
        for sec in ("balance_sheet", "income_statement", "cash_flow", "parent_balance_sheet", "parent_income_statement"):
            if sec in p:
                p[sec] = scale_dict_values(p[sec], mult)
        if "notes" in p and isinstance(p["notes"], dict):
            scaled_notes = dict(p["notes"])
            for k in MONETARY_NOTE_KEYS:
                if k in scaled_notes:
                    scaled_notes[k] = scale_dict_values(scaled_notes[k], mult)
            p["notes"] = scaled_notes
    return p

def classify_cash_flow_portrait(ocf: Optional[float], icf: Optional[float], fcf: Optional[float]) -> Dict[str, str]:
    if ocf is None or icf is None or fcf is None:
        return {"code": "N/A", "portrait_8": "數據缺失", "zhang_4": "數據缺失"}
    s = ("+" if ocf >= 0 else "-") + ("+" if icf >= 0 else "-") + ("+" if fcf >= 0 else "-")
    mapping = {
        "+--": ("奶牛型（造血＋適度擴張＋回報股東／還債）", "健康型／成熟型"),
        "++-": ("老母雞型（造血＋收縮／收息＋還債分紅）", "成熟收穫型"),
        "+-+": ("蠻牛型（造血＋擴張＋外部融資加槓桿）", "擴張成長型"),
        "+++": ("妖精型（三流皆正，須警惕融資合理性與資金用途）", "異常籌資型"),
        "--+": ("賭徒型（經營失血＋持續擴張＋依賴融資續命）", "燒錢型"),
        "-++": ("騙吃騙喝型（經營失血＋賣資產／收息＋外部融資）", "失血輸血型"),
        "-+-": ("混吃等死／坐吃山空型（經營失血＋賣資產還債）", "瀕死型"),
        "---": ("大出血型（三流全面失血，極高流動性危機）", "瀕死危機型"),
    }
    p8, z4 = mapping.get(s, ("未知", "未知"))
    return {"code": s, "portrait_8": p8, "zhang_4": z4}

def check_identities(p: Dict[str, Any], tolerance: Optional[float] = None) -> List[Dict[str, Any]]:
    """執行四大確定性會計恆等式核驗（容差按報表單位縮放：至少 1 萬元，百萬計價報表兼容 2 個報告單位四捨五入）"""
    if tolerance is None:
        mult = float(p.get("_effective_multiplier", 1.0))
        tolerance = max(10000.0, mult * 2.0)
    checks = []
    bs = p.get("balance_sheet", {})
    cf = p.get("cash_flow", {})

    ta = get_num(bs, "total_assets")
    tl = get_num(bs, "total_liabilities")
    te = get_num(bs, "total_equity")
    if ta is not None and tl is not None and te is not None:
        diff = ta - (tl + te)
        checks.append({
            "check": "資產負債表平衡 (Total Assets == Liabilities + Equity)",
            "diff_yuan": round(diff, 2),
            "status": "PASS" if abs(diff) <= tolerance else "FAIL",
        })

    cash = get_num(bs, "monetary_funds")
    restr = get_num(bs, "restricted_cash")
    cce_end = get_num(cf, "ending_cash_equivalents")
    if cash is not None and restr is not None and cce_end is not None:
        diff = (cash - restr) - cce_end
        checks.append({
            "check": "貨幣資金鉤稽 (Monetary Funds - Restricted Cash == CF Ending Cash)",
            "diff_yuan": round(diff, 2),
            "status": "PASS" if abs(diff) <= tolerance else "FAIL",
        })

    ocf = get_num(cf, "ocf")
    icf = get_num(cf, "icf")
    fcf = get_num(cf, "fcf")
    fx = get_num(cf, "fx_effect_on_cash", 0.0)
    cce_beg = get_num(cf, "beginning_cash_equivalents")
    if None not in (ocf, icf, fcf, cce_beg, cce_end):
        diff = (ocf + icf + fcf + (fx or 0.0)) - (cce_end - cce_beg)
        checks.append({
            "check": "現金流閉環 (OCF + ICF + FCF + FX == Ending - Beginning Cash)",
            "diff_yuan": round(diff, 2),
            "status": "PASS" if abs(diff) <= tolerance else "FAIL",
        })

    inv_bs = get_num(bs, "inventory")
    inv_detail = p.get("notes", {}).get("inventory_breakdown", {})
    if inv_bs is not None and inv_detail:
        detail_sum = sum(float(v) for v in inv_detail.values() if v is not None)
        diff = inv_bs - detail_sum
        checks.append({
            "check": "存貨附註明細合計鉤稽 (BS Inventory == Sum of Note Breakdown)",
            "diff_yuan": round(diff, 2),
            "status": "PASS" if abs(diff) <= tolerance else "FAIL",
        })

    return checks

def compute_period_metrics(p: Dict[str, Any], is_synthetic: bool = False) -> Dict[str, Any]:
    bs = p.get("balance_sheet", {})
    inc = p.get("income_statement", {})
    cf = p.get("cash_flow", {})
    notes = p.get("notes", {})
    parent_bs = p.get("parent_balance_sheet", {})
    parent_inc = p.get("parent_income_statement", {})

    ta = get_num(bs, "total_assets")
    tl = get_num(bs, "total_liabilities")
    te = get_num(bs, "total_equity")
    cash = get_num(bs, "monetary_funds")
    restr_cash = get_num(bs, "restricted_cash", 0.0) or 0.0
    unrestricted_cash = (cash - restr_cash) if cash is not None else None

    st_borrow = get_num(bs, "short_term_borrowings", 0.0) or 0.0
    lt_borrow = get_num(bs, "long_term_borrowings", 0.0) or 0.0
    bonds = get_num(bs, "bonds_payable", 0.0) or 0.0
    lease_lt = get_num(bs, "lease_liabilities", 0.0) or 0.0
    nc_due_1y = get_num(bs, "non_current_liab_due_1y", 0.0) or 0.0
    nc_due_1y_non_interest = get_num(notes, "nc_liab_due_1y_non_interest", 0.0) or 0.0

    st_ibd = st_borrow + max(0.0, nc_due_1y - nc_due_1y_non_interest)
    total_ibd_incl_lease = st_ibd + lt_borrow + bonds + lease_lt

    inv_asset_keys = [
        "trading_financial_assets",
        "derivative_financial_assets",
        "debt_investments",
        "other_debt_investments",
        "other_equity_investments",
        "other_non_current_financial_assets",
        "long_term_equity_investments",
    ]
    investment_assets = sum((get_num(bs, k, 0.0) or 0.0) for k in inv_asset_keys)
    goodwill = get_num(bs, "goodwill", 0.0) or 0.0
    operating_assets_broad = (ta - investment_assets - goodwill) if ta is not None else None

    ar = get_num(bs, "accounts_receivable", 0.0) or 0.0
    notes_rec = get_num(bs, "notes_receivable", 0.0) or 0.0
    ar_fin = get_num(bs, "receivables_financing", 0.0) or 0.0
    ca_curr = get_num(bs, "contract_assets", 0.0) or 0.0
    ca_nc = get_num(notes, "non_current_contract_assets", 0.0) or 0.0
    broad_receivables = ar + notes_rec + ar_fin + ca_curr + ca_nc

    rev = get_num(inc, "revenue")
    cogs = get_num(inc, "operating_cost")
    tax_sur = get_num(inc, "taxes_and_surcharges", 0.0) or 0.0
    sell = get_num(inc, "selling_expenses", 0.0) or 0.0
    admin = get_num(inc, "admin_expenses", 0.0) or 0.0
    rd = get_num(inc, "rd_expenses", 0.0) or 0.0
    fin = get_num(inc, "finance_expenses", 0.0) or 0.0
    int_exp = get_num(inc, "interest_expenses")
    other_inc = get_num(inc, "other_income", 0.0) or 0.0
    inv_inc = get_num(inc, "investment_income", 0.0) or 0.0
    op_prof = get_num(inc, "operating_profit")
    pbt = get_num(inc, "profit_before_tax")
    np_total = get_num(inc, "net_profit")
    np_parent = get_num(inc, "net_profit_parent")
    np_min = get_num(inc, "minority_profit")

    gross_profit = (rev - cogs) if (rev is not None and cogs is not None) else None
    core_profit_full_fin = (
        rev - cogs - tax_sur - sell - admin - rd - fin
        if (rev is not None and cogs is not None)
        else None
    )
    core_profit_int_only = (
        rev - cogs - tax_sur - sell - admin - rd - int_exp
        if (rev is not None and cogs is not None and int_exp is not None)
        else None
    )

    ocf = get_num(cf, "ocf")
    icf = get_num(cf, "icf")
    fcf = get_num(cf, "fcf")
    capex = get_num(cf, "capex_cash_paid")
    sales_cash = get_num(cf, "cash_received_from_sales")
    free_cash_flow = (ocf - capex) if (ocf is not None and capex is not None) else None
    ebit = (pbt + int_exp) if (pbt is not None and int_exp is not None) else None

    flags = []
    cash_ratio = safe_div(cash, ta)
    ibd_ratio = safe_div(total_ibd_incl_lease, ta)
    if cash_ratio is not None and ibd_ratio is not None and cash_ratio > 0.20 and ibd_ratio > 0.30:
        flags.append("RED: 觸發存貸雙高預警（貨幣資金佔比>20%且有息負債率>30%）")
    gw_ratio = safe_div(goodwill, ta)
    if gw_ratio is not None and gw_ratio > 0.10:
        flags.append(f"RED: 商譽佔總資產達 {gw_ratio*100:.2f}%，突破張氏 10% 減值紅線")
    other_rec_ratio = safe_div(get_num(bs, "other_receivables"), ta)
    if other_rec_ratio is not None and other_rec_ratio > 0.01:
        flags.append(f"AMBER: 其他應收款佔總資產達 {other_rec_ratio*100:.2f}%（>1% 警戒線），須核查關聯佔款")
    cip = get_num(bs, "cip")
    fa = get_num(bs, "fixed_assets")
    cip_fa = safe_div(cip, fa)
    if cip_fa is not None and cip_fa > 0.50:
        flags.append(f"AMBER: 在建工程／固定資產達 {cip_fa*100:.2f}%（>50%），須核查轉固節奏")

    min_eq = get_num(bs, "minority_equity")
    min_eq_share = safe_div(min_eq, te)
    min_prof_share = safe_div(np_min, np_total) if (np_total is not None and np_total > 0) else None
    if min_eq_share is not None and min_prof_share is not None:
        min_divergence_pp = (min_eq_share - min_prof_share) * 100.0
        if abs(min_divergence_pp) > 15.0:
            flags.append(f"AMBER: 少數股東權益與損益佔比背離 {min_divergence_pp:+.2f}pp，須排查明股實債或子公司盈利結構差異")

    # 虧損防呆：分母為負時不誤算正向獲現率
    cp_denom = (core_profit_full_fin + other_inc) if core_profit_full_fin is not None else None
    cp_cash_ratio = round(safe_div(ocf, cp_denom), 2) if (cp_denom is not None and cp_denom > 0 and ocf is not None) else None
    if cp_denom is not None and cp_denom <= 0:
        flags.append("RED: 核心利潤加其他收益為負值，主業處於虧損狀態")
    np_cash_ratio = round(safe_div(ocf, np_parent), 2) if (np_parent is not None and np_parent > 0 and ocf is not None) else None

    parent_comparison = {}
    if parent_bs:
        p_ta = get_num(parent_bs, "total_assets")
        p_cash = get_num(parent_bs, "monetary_funds")
        p_inv = get_num(parent_bs, "inventory")
        p_fa = get_num(parent_bs, "fixed_assets")
        p_ltei_sub = get_num(notes, "parent_ltei_subsidiaries")
        p_rev = get_num(parent_inc, "revenue")
        p_cogs = get_num(parent_inc, "operating_cost")
        parent_comparison = {
            "cons_to_parent_assets_x": round(safe_div(ta, p_ta), 2) if safe_div(ta, p_ta) is not None else None,
            "parent_cash_share_pct": round(safe_div(p_cash, cash) * 100.0, 2) if safe_div(p_cash, cash) is not None else None,
            "parent_inventory_share_pct": round(safe_div(p_inv, get_num(bs, "inventory")) * 100.0, 2)
            if safe_div(p_inv, get_num(bs, "inventory")) is not None
            else None,
            "parent_fa_share_pct": round(safe_div(p_fa, fa) * 100.0, 2) if safe_div(p_fa, fa) is not None else None,
            "control_investment_pure_leverage_x": round(safe_div((ta - p_ta + p_ltei_sub), p_ltei_sub), 2)
            if (None not in (ta, p_ta, p_ltei_sub) and p_ltei_sub > 0)
            else None,
            "parent_gross_margin_pct": round(safe_div(p_rev - p_cogs, p_rev) * 100.0, 2)
            if (p_rev is not None and p_cogs is not None and p_rev > 0)
            else None,
        }

    return {
        "period_id": p.get("period_id"),
        "period_type": p.get("period_type"),
        "identity_checks": [] if is_synthetic else check_identities(p),
        "scale_yi": {
            "total_assets": to_yi(ta),
            "operating_assets_broad": to_yi(operating_assets_broad),
            "investment_assets": to_yi(investment_assets),
            "monetary_funds": to_yi(cash),
            "unrestricted_cash": to_yi(unrestricted_cash),
            "broad_receivables": to_yi(broad_receivables),
            "inventory": to_yi(get_num(bs, "inventory")),
            "total_liabilities": to_yi(tl),
            "true_ibd_incl_lease": to_yi(total_ibd_incl_lease),
            "true_st_ibd": to_yi(st_ibd),
            "revenue": to_yi(rev),
            "core_profit_int_only": to_yi(core_profit_int_only),
            "core_profit_full_fin": to_yi(core_profit_full_fin),
            "operating_profit": to_yi(op_prof),
            "net_profit_parent": to_yi(np_parent),
            "ocf": to_yi(ocf),
            "free_cash_flow": to_yi(free_cash_flow),
        },
        "ratios": {
            "debt_to_asset_pct": round(safe_div(tl, ta) * 100.0, 2) if safe_div(tl, ta) is not None else None,
            "true_ibd_ratio_pct": round(ibd_ratio * 100.0, 2) if ibd_ratio is not None else None,
            "unrestricted_cash_to_st_debt_x": round(safe_div(unrestricted_cash, st_ibd), 2)
            if safe_div(unrestricted_cash, st_ibd) is not None
            else None,
            "interest_coverage_ebit_x": round(safe_div(ebit, int_exp), 2)
            if (ebit is not None and int_exp is not None and int_exp > 0)
            else None,
            "gross_margin_pct": round(safe_div(gross_profit, rev) * 100.0, 2)
            if safe_div(gross_profit, rev) is not None
            else None,
            "core_profit_margin_int_only_pct": round(safe_div(core_profit_int_only, rev) * 100.0, 2)
            if safe_div(core_profit_int_only, rev) is not None
            else None,
            "net_margin_parent_pct": round(safe_div(np_parent, rev) * 100.0, 2)
            if safe_div(np_parent, rev) is not None
            else None,
            "core_profit_share_of_op_pct": round(safe_div(core_profit_full_fin, op_prof) * 100.0, 2)
            if (op_prof is not None and op_prof > 0 and core_profit_full_fin is not None)
            else None,
            "other_income_share_of_op_pct": round(safe_div(other_inc, op_prof) * 100.0, 2)
            if (op_prof is not None and op_prof > 0)
            else None,
            "investment_income_share_of_op_pct": round(safe_div(inv_inc, op_prof) * 100.0, 2)
            if (op_prof is not None and op_prof > 0)
            else None,
            "core_profit_cash_realization_x": cp_cash_ratio,
            "sales_cash_ratio_x": round(safe_div(sales_cash, rev), 2) if safe_div(sales_cash, rev) is not None else None,
            "net_profit_cash_content_x": np_cash_ratio,
        },
        "cash_flow_portrait": classify_cash_flow_portrait(ocf, icf, fcf),
        "parent_vs_consolidated": parent_comparison,
        "red_amber_flags": flags,
    }

def diff_flows(curr: Dict[str, Any], prev: Dict[str, Any], new_id: str, new_type: str) -> Dict[str, Any]:
    inc_diff = {
        k: get_num(curr.get("income_statement", {}), k) - get_num(prev.get("income_statement", {}), k)
        for k in FLOW_KEYS_INC
        if get_num(curr.get("income_statement", {}), k) is not None and get_num(prev.get("income_statement", {}), k) is not None
    }
    cf_diff = {
        k: get_num(curr.get("cash_flow", {}), k) - get_num(prev.get("cash_flow", {}), k)
        for k in FLOW_KEYS_CF
        if get_num(curr.get("cash_flow", {}), k) is not None and get_num(prev.get("cash_flow", {}), k) is not None
    }
    return {
        "period_id": new_id,
        "period_type": new_type,
        "balance_sheet": curr.get("balance_sheet", {}),
        "income_statement": inc_diff,
        "cash_flow": cf_diff,
        "notes": curr.get("notes", {}),
    }

def derive_standalone_and_ttm(periods: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """自動倒推獨立單季 (Q2=H1-Q1, Q3=Q3cum-H1, Q4=FY-Q3cum) 及滾動 TTM (上年度FY - 上年同期 + 本期)"""
    by_id = {p["period_id"]: p for p in periods if "period_id" in p}
    standalone = []
    ttm_list = []

    # 1. 獨立單季倒推
    for pid, p in by_id.items():
        yr = pid[:4]
        if pid == f"{yr}H1" and f"{yr}Q1" in by_id:
            standalone.append(compute_period_metrics(diff_flows(p, by_id[f"{yr}Q1"], f"{yr}Q2_standalone", "Q2_standalone"), True))
        elif pid == f"{yr}Q3" and f"{yr}H1" in by_id:
            standalone.append(compute_period_metrics(diff_flows(p, by_id[f"{yr}H1"], f"{yr}Q3_standalone", "Q3_standalone"), True))
        elif pid == f"{yr}FY" and f"{yr}Q3" in by_id:
            standalone.append(compute_period_metrics(diff_flows(p, by_id[f"{yr}Q3"], f"{yr}Q4_standalone", "Q4_standalone"), True))

    # 2. 滾動 TTM 合成
    for pid, p in by_id.items():
        if len(pid) >= 6 and pid[:4].isdigit() and pid[4:] in ("Q1", "H1", "Q3"):
            yr = int(pid[:4])
            suffix = pid[4:]
            prev_fy_id = f"{yr - 1}FY"
            prev_same_id = f"{yr - 1}{suffix}"
            if prev_fy_id in by_id and prev_same_id in by_id:
                pfy, psame = by_id[prev_fy_id], by_id[prev_same_id]
                ttm_inc = {
                    k: get_num(pfy.get("income_statement", {}), k) - get_num(psame.get("income_statement", {}), k) + get_num(p.get("income_statement", {}), k)
                    for k in FLOW_KEYS_INC
                    if None not in (get_num(pfy.get("income_statement", {}), k), get_num(psame.get("income_statement", {}), k), get_num(p.get("income_statement", {}), k))
                }
                ttm_cf = {
                    k: get_num(pfy.get("cash_flow", {}), k) - get_num(psame.get("cash_flow", {}), k) + get_num(p.get("cash_flow", {}), k)
                    for k in FLOW_KEYS_CF
                    if None not in (get_num(pfy.get("cash_flow", {}), k), get_num(psame.get("cash_flow", {}), k), get_num(p.get("cash_flow", {}), k))
                }
                ttm_syn = {
                    "period_id": f"{pid}_TTM",
                    "period_type": "TTM",
                    "balance_sheet": p.get("balance_sheet", {}),
                    "income_statement": ttm_inc,
                    "cash_flow": ttm_cf,
                    "notes": p.get("notes", {}),
                }
                ttm_list.append(compute_period_metrics(ttm_syn, True))

    return {"standalone": standalone, "ttm": ttm_list}

def compute_yoy_qoq_deltas(computed_periods: List[Dict[str, Any]], standalone_periods: List[Dict[str, Any]]) -> Dict[str, Any]:
    """自動計算相鄰時點資產負債環比變動，以及同期／單季同比與環比增速"""
    all_map = {c["period_id"]: c for c in computed_periods + standalone_periods}
    yoy_changes = {}
    qoq_changes = {}

    # 同期 YoY（2026H1 vs 2025H1、2026Q2_standalone vs 2025Q2_standalone 等）
    for pid, curr in all_map.items():
        if pid[:4].isdigit():
            prev_id = f"{int(pid[:4]) - 1}{pid[4:]}"
            if prev_id in all_map:
                prev = all_map[prev_id]
                yoy_changes[f"{pid}_vs_{prev_id}"] = {
                    k: pct_chg(curr["scale_yi"].get(k), prev["scale_yi"].get(k))
                    for k in ("revenue", "core_profit_int_only", "operating_profit", "net_profit_parent", "ocf")
                }

    # 相鄰期資產負債表環比變動（依輸入順序）
    for i in range(1, len(computed_periods)):
        prev, curr = computed_periods[i - 1], computed_periods[i]
        qoq_changes[f"{curr['period_id']}_vs_{prev['period_id']}_BS"] = {
            k: pct_chg(curr["scale_yi"].get(k), prev["scale_yi"].get(k))
            for k in ("total_assets", "monetary_funds", "broad_receivables", "inventory", "true_ibd_incl_lease")
        }

    return {"yoy_flow_pct": yoy_changes, "sequential_bs_pct": qoq_changes}

def build_market_valuation_block(market_quotes: Dict[str, Any]) -> Dict[str, Any]:
    """將 fetch_market.py 產出的確定性 10Y 無風險利率、股息率利差與同業分位快照併入 verified_metrics.json。"""
    quotes = market_quotes.get("quotes") or []
    target_quote = quotes[0] if quotes else None
    target_summary = None
    if isinstance(target_quote, dict):
        target_summary = {
            "yahoo_symbol": target_quote.get("yahoo_symbol"),
            "as_of_date": target_quote.get("as_of_date"),
            "currency": target_quote.get("currency"),
            "close_price": target_quote.get("close_price"),
            "market_cap": target_quote.get("market_cap"),
            "pe_ttm": target_quote.get("pe_ttm"),
            "pe_forward": target_quote.get("pe_forward"),
            "pb": target_quote.get("pb"),
            "ev_ebitda": target_quote.get("ev_ebitda"),
            "dividend_yield_pct": target_quote.get("dividend_yield_pct"),
            "operating_margin_pct": target_quote.get("operating_margin_pct"),
            "roe_pct": target_quote.get("roe_pct"),
            "ret_1y_pct": target_quote.get("ret_1y_pct"),
        }
    return {
        "source": market_quotes.get("source"),
        "fetched_at_utc": market_quotes.get("fetched_at_utc"),
        "fx_rates": market_quotes.get("fx_rates"),
        "benchmark_rf_10y": market_quotes.get("benchmark_rf_10y"),
        "dividend_yield_spread": market_quotes.get("dividend_yield_spread"),
        "target_quote": target_summary,
        "peer_comparison": market_quotes.get("peer_comparison"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Zhang Financial Analysis Deterministic Verifier")
    parser.add_argument("--input", required=True, help="Path to raw_extracted.json")
    parser.add_argument("--output", required=True, help="Path to verified_metrics.json")
    parser.add_argument(
        "--market-quotes",
        default="",
        help="Optional path to market_quotes.json from fetch_market.py to attach deterministic peer percentiles & 10Y Rf spread",
    )
    parser.add_argument(
        "--manifest",
        default="",
        help="Optional path to upstream manifest.json (if omitted, auto-checks sibling manifest.json next to --market-quotes)",
    )
    parser.add_argument(
        "--allow-degraded",
        action="store_true",
        help="Allow proceeding even if upstream manifest freshness gate failed",
    )
    args = parser.parse_args()

    manifest_to_check: Optional[Path] = None
    if args.manifest:
        manifest_to_check = Path(args.manifest)
    elif args.market_quotes:
        sibling = Path(args.market_quotes).parent / "manifest.json"
        if sibling.exists():
            manifest_to_check = sibling

    if manifest_to_check is not None:
        ok, manifest_info = data_guard.verify_upstream_manifest(
            manifest_to_check,
            allow_degraded=args.allow_degraded,
        )
        if not ok:
            freshness = manifest_info.get("freshness") if isinstance(manifest_info, dict) else None
            print(
                f"[DATA_GATE_BLOCKED] 上游 manifest.json 新鮮度閘門未通過 ({manifest_to_check})，"
                f"拒絕寫入 {args.output}: {freshness or manifest_info}",
                file=sys.stderr,
            )
            sys.exit(data_guard.EXIT_DATA_GATE_BLOCKED)

    raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
    meta = raw.get("meta", {})
    default_mult = float(meta.get("unit_multiplier", 1.0))
    periods = [normalize_period_units(p, default_mult) for p in raw.get("periods", [])]

    computed = [compute_period_metrics(p) for p in periods]
    derived = derive_standalone_and_ttm(periods)
    deltas = compute_yoy_qoq_deltas(computed, derived["standalone"])

    failed_checks = [
        {"period": c["period_id"], "check": chk["check"], "diff_yuan": chk["diff_yuan"]}
        for c in computed
        for chk in c["identity_checks"]
        if chk["status"] == "FAIL"
    ]

    result = {
        "meta": meta,
        "verification_summary": {
            "total_periods": len(computed),
            "derived_standalone_quarters": len(derived["standalone"]),
            "derived_ttm_periods": len(derived["ttm"]),
            "identity_gate_passed": len(failed_checks) == 0,
            "failed_checks": failed_checks,
        },
        "periods_verified": computed,
        "standalone_quarters_verified": derived["standalone"],
        "ttm_verified": derived["ttm"],
        "cross_period_deltas": deltas,
    }

    if args.market_quotes:
        mq_path = Path(args.market_quotes)
        if mq_path.exists():
            mq_data = json.loads(mq_path.read_text(encoding="utf-8"))
            result["market_valuation"] = build_market_valuation_block(mq_data)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    if failed_checks:
        print(f"[ERROR] 會計恆等式核驗失敗 {len(failed_checks)} 項，詳見 {args.output}", file=sys.stderr)
        sys.exit(2)
    print(f"[OK] 全部 {len(computed)} 期財報會計恆等式核驗通過，並已產出單季、TTM 與跨期變動結果至 {args.output}")

if __name__ == "__main__":
    main()
