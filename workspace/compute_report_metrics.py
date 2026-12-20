#!/usr/bin/env python3
"""Deterministic derivation of report-level metrics from verified_metrics.json.
Every number quoted in the report must exist here or in verified_metrics.json."""
import json
from pathlib import Path

vm = json.load(open("workspace/verified_metrics.json", encoding="utf-8"))
P = {p["period_id"]: p for p in vm["periods_verified"]}
T = {p["period_id"]: p for p in vm["ttm_verified"]}
S = {p["period_id"]: p for p in vm["standalone_quarters_verified"]}

raw = json.load(open("workspace/raw_extracted.json", encoding="utf-8"))
R = {p["period_id"]: p for p in raw["periods"]}

def g(d, *keys, default=None):
    cur = d
    for k in keys:
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    return cur

# ---------- 1. TTM flows from raw (USD'000) ----------
def ttm_flow(period_id):
    """FY + H1(current) - H1(prior), all in USD'000"""
    fy = R[period_id.replace("H1", "FY") if False else None] if False else None
    return None

fy26 = R["2026FY"]; h1_26 = R["2026H1"]; h1_27 = R["2027H1"]; fy25 = R["2025FY"]

def ttm(key):
    return fy26["income_statement"][key] - h1_26["income_statement"][key] + h1_27["income_statement"][key]

ttm_rev = ttm("revenue"); ttm_cogs = ttm("operating_cost")
ttm_ocf = fy26["cash_flow"]["ocf"] - h1_26["cash_flow"]["ocf"] + h1_27["cash_flow"]["ocf"]
ttm_capex = fy26["cash_flow"]["capex_cash_paid"] - h1_26["cash_flow"]["capex_cash_paid"] + h1_27["cash_flow"]["capex_cash_paid"]

# ---------- 2. Adjusted (non-HKFRS) profit, as reported by the company ----------
adj_parent = {"FY2025": 1441291, "FY2026": 2048739, "H1FY2026": 901089, "H1FY2027": 2435694}
adj_ttm = adj_parent["FY2026"] - adj_parent["H1FY2026"] + adj_parent["H1FY2027"]

# ---------- 3. Working-capital days ----------
def wc_days(inv, ar, ap, rev, cogs):
    return {
        "inventory_days": round(inv / cogs * 365, 1),
        "receivable_days": round(ar / rev * 365, 1),
        "payable_days": round(ap / cogs * 365, 1),
        "cash_conversion_cycle_days": round(inv / cogs * 365 + ar / rev * 365 - ap / cogs * 365, 1),
    }

wc = {
    "FY2025": wc_days(7923804, 10318280, 11978933, 69076968, 57979358),
    "FY2026": wc_days(11720885, 14562764, 19236706, 83074555, 70265133),
    "TTM_to_2026H1": wc_days(20591289, 19983202, 28670898, ttm_rev, ttm_cogs),
}

# ---------- 4. Share count, dilution, per-share, valuation ----------
SHARES_30SEP26 = 12_826_044_682
WARRANT_SHARES = 1_229_930_495          # at HK$11.51 strike
CB2028_SHARES = 1_667_342_582           # at HK$9.37
CB2033_SHARES = 438_343_592             # at HK$35.74, not convertible before Jun-2032
ADJ_DILUTED = 2_435_694 / 0.1580        # from reported adjusted diluted EPS of 15.80 US cents
PRICE_HKD = 18.92
HKD_PER_USD = 7.8
MKTCAP_HKD = PRICE_HKD * SHARES_30SEP26
MKTCAP_USD = MKTCAP_HKD / HKD_PER_USD
EQUITY_PARENT = 6391821                 # 2026-09-30, USD'000
GOODWILL = 5287000
TRADEMARKS = 1326000
INTANGIBLES = 8883205
WARRANT_LIAB = 3691602

per_share = {
    "shares_outstanding": SHARES_30SEP26,
    "mktcap_hkd_bn": round(MKTCAP_HKD / 1e9, 2),
    "mktcap_usd_bn": round(MKTCAP_USD / 1e9, 3),
    "adj_ttm_profit_usd_m": round(adj_ttm / 1000, 1),
    "reported_ttm_parent_usd_m": round(T["2027H1_TTM"]["scale_yi"]["net_profit_parent"] * 100, 1),
    "bvps_hkd": round(EQUITY_PARENT * 1000 / SHARES_30SEP26 * HKD_PER_USD, 3),
    "pb_x": round(PRICE_HKD / (EQUITY_PARENT * 1000 / SHARES_30SEP26 * HKD_PER_USD), 2),
    "tnav_per_share_hkd": round((EQUITY_PARENT - GOODWILL - TRADEMARKS) * 1000 / SHARES_30SEP26 * HKD_PER_USD, 3),
    "goodwill_plus_trademark_usd_m": round((GOODWILL + TRADEMARKS) / 1000, 1),
    "tangible_equity_usd_m": round((EQUITY_PARENT - INTANGIBLES) / 1000, 1),
    "goodwill_pct_of_assets": round((GOODWILL + TRADEMARKS) / 76480312 * 100, 2),
    "adj_ttm_eps_usd": round(adj_ttm / ADJ_DILUTED, 4),
    "adj_ttm_eps_hkd": round(adj_ttm / ADJ_DILUTED * HKD_PER_USD, 3),
    "pe_on_adj_ttm_x": round(PRICE_HKD / (adj_ttm / ADJ_DILUTED * HKD_PER_USD), 2),
    "fully_diluted_shares_m": round((SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) / 1e6, 1),
    "fully_diluted_shares_incl_2033_m": round((SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES + CB2033_SHARES) / 1e6, 1),
    "dilution_pct_so_far": round((SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) / SHARES_30SEP26 * 100 - 100, 1),
    "adj_ttm_eps_fully_diluted_hkd": round(adj_ttm * 1000 / (SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) * HKD_PER_USD, 3),
    "pe_on_fully_diluted_adj_x": round(PRICE_HKD / (adj_ttm * 1000 / (SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) * HKD_PER_USD), 2),
    "roe_reported_ttm_pct": round(T["2027H1_TTM"]["scale_yi"]["net_profit_parent"] * 1e5 / EQUITY_PARENT * 100, 1),
    "roe_adj_ttm_pct": round(adj_ttm / EQUITY_PARENT * 100, 1),
    "roe_adj_ttm_ex_warrant_liab_pct": round(adj_ttm / (EQUITY_PARENT + WARRANT_LIAB) * 100, 1),
}

# ---------- 5. Cash conversion / profit quality ----------
cash_q = {
    "FY2025_ocf_over_adj": round(1099822 / adj_parent["FY2025"], 2),
    "FY2026_ocf_over_adj": round(4023705 / adj_parent["FY2026"], 2),
    "H1FY2026_ocf_over_adj": round(2762085 / adj_parent["H1FY2026"], 2),
    "H1FY2027_ocf_over_adj": round(1990068 / adj_parent["H1FY2027"], 2),
    "TTM_ocf_over_adj": round(ttm_ocf / adj_ttm, 2),
    "FY2026_fcf_usd_m": round((4023705 - 1858974) / 1000, 1),
    "H1FY2027_fcf_usd_m": round((1990068 - 783511) / 1000, 1),
    "TTM_fcf_usd_m": round((ttm_ocf - ttm_capex) / 1000, 1),
    "FY2026_capex_over_dna": round(1858974 / (521892 + 777958 + 58512), 2),
    "TTM_capex_over_dna": round(ttm_capex / (521892 + 777958 + 58512), 2),
}

# ---------- 5b. Extra core/segment/leverage metrics & post-audit valuation ratios ----------
h1_inc = h1_27["income_statement"]
h1_bs = h1_27["balance_sheet"]
core_gross_minus_3exp = (
    h1_inc["revenue"] - h1_inc["operating_cost"]
    - h1_inc["selling_expenses"] - h1_inc["admin_expenses"] - h1_inc["rd_expenses"]
)
core_after_recurring_other = core_gross_minus_3exp + h1_inc["other_income"]
core_after_finance = core_after_recurring_other - h1_inc["finance_expenses"]
net_cash_company_k = (h1_bs["monetary_funds"] + h1_bs["bank_deposits"]) - (
    h1_bs["bonds_payable"] + h1_bs["short_term_borrowings"]
)
LEASE_TOTAL_H1_K = 378000  # 2026-09-30 流動+非流動租賃負債合計（附註 17(b)）
ADJ_OP_TTM_USD_M = 5196.3  # 非 HKFRS 經調整經營溢利 TTM（FY26 + H1FY27 - H1FY26）
ev_usd_bn_fully_diluted = round(
    PRICE_HKD * (SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) / HKD_PER_USD / 1e9
    - net_cash_company_k / 1e6 + LEASE_TOTAL_H1_K / 1e6,
    1,
)
adj_ttm_eps_basic_hkd = round(adj_ttm * 1000 / SHARES_30SEP26 * HKD_PER_USD, 3)

per_share.update({
    "ev_usd_bn_fully_diluted": ev_usd_bn_fully_diluted,
    "ev_over_adj_ebit_ttm_x": round(ev_usd_bn_fully_diluted * 1000 / ADJ_OP_TTM_USD_M, 2),
    "p_fcf_ttm_x": round((MKTCAP_USD / 1e6) / cash_q["TTM_fcf_usd_m"], 1),
    "fcf_conversion_ttm_pct": round(cash_q["TTM_fcf_usd_m"] / (adj_ttm / 1000) * 100, 1),
    "adj_ttm_eps_basic_hkd": adj_ttm_eps_basic_hkd,
    "pe_on_adj_ttm_basic_x": round(PRICE_HKD / adj_ttm_eps_basic_hkd, 2),
    "pe_note": "pe_on_adj_ttm_basic_x = 基本股數口徑；pe_on_fully_diluted_adj_x = 全稀釋口徑（含認股權證及 2028 債券轉股）",
})

# 分部數據來自 2025/26 年報附註 3 及 2026/27 中期報告附註 2(a)（USD'000）
ADJ_EPS_FY26_HKD = round(0.1651 * HKD_PER_USD, 3)  # 年報非 HKFRS 基本 EPS 16.51 美仙
DIV_FY26_HKD = 0.422                                # 2026 全年股息 42.2 港仙（8.5 + 33.7）
extra = {
    "tax_rate_on_adj_pretax_h1_pct": round(617611 / 3058826 * 100, 2),
    "rd_pct_rev_h1": round(h1_inc["rd_expenses"] / h1_inc["revenue"] * 100, 2),
    "isg_margin_h1_pct": round(1869199 / 19854887 * 100, 2),
    "idg_margin_h1_pct": round(2436404 / 34473620 * 100, 2),
    "ssg_margin_h1_pct": round(1497515 / 5960708 * 100, 2),
    "isg_margin_fy26_pct": 0.38,
    "idg_margin_fy26_pct": 7.16,
    "ssg_margin_fy26_pct": 22.35,
    "core_gross_minus_3exp_usd_k": core_gross_minus_3exp,
    "core_after_recurring_other_usd_k": core_after_recurring_other,
    "core_after_finance_usd_k": core_after_finance,
    "interest_cover_core_h1_x": round((core_after_finance + h1_inc["interest_expenses"]) / h1_inc["interest_expenses"], 2),
    "adj_op_ttm_usd_m": ADJ_OP_TTM_USD_M,
    "net_cash_company_usd_m": round(net_cash_company_k / 1000, 1),
    "net_debt_incl_warrant_usd_m": round((WARRANT_LIAB - net_cash_company_k) / 1000, 1),
    "net_debt_incl_warrant_lease_usd_m": round((WARRANT_LIAB + LEASE_TOTAL_H1_K - net_cash_company_k) / 1000, 1),
    "adj_eps_fy26_hkd": ADJ_EPS_FY26_HKD,
    "payout_ratio_fy26_pct": round(DIV_FY26_HKD / ADJ_EPS_FY26_HKD * 100, 1),
    "div_yield_fy26_pct": round(DIV_FY26_HKD / PRICE_HKD * 100, 2),
    "rev_per_employee_usd_k": round(ttm_rev / 75200, 1),
}

# ---------- 6. Working-capital cash drag in H1 FY2026/27 ----------
wc_drag = {
    "inventory_change_usd_m": round((20591289 - 11720885) / 1000, 1),
    "receivables_change_usd_m": round(((19861695 + 9460145) - (14502738 + 7429782)) / 1000, 1),
    "payables_change_usd_m": round(((28670898 + 21953690) - (19236706 + 17279079)) / 1000, 1),
    "net_wc_cash_absorbed_usd_m": round(((20591289 + 19861695 + 9460145 - 28670898 - 21953690)
                                          - (11720885 + 14502738 + 7429782 - 19236706 - 17279079)) / 1000, 1),
}

# ---------- 7. Receivables ageing ----------
ageing = {
    "over_90d_hkd": {"2026-03-31": 589663, "2026-09-30": 1534141,
                     "change_pct": round(1534141 / 589663 * 100 - 100, 1)},
    "overdue_net": {"2026-03-31": 590155, "2026-09-30": 1359740,
                    "change_pct": round(1359740 / 590155 * 100 - 100, 1)},
    "loss_allowance": {"2026-03-31": 203536, "2026-09-30": 364901},
    "overdue_share_of_ar_pct": {"2026-03-31": round(590155 / 14134149 * 100, 2),
                                "2026-09-30": round(1359740 / 19411993 * 100, 2)},
}

# ---------- 8. Five-year summary (annual report p.267) ----------
five_year = {
    "revenue": {"FY2022": 71618216, "FY2023": 61946854, "FY2024": 56863784, "FY2025": 69076968, "FY2026": 83074555},
    "pbt": {"FY2022": 2767731, "FY2023": 2135987, "FY2024": 1365454, "FY2025": 1480870, "FY2026": 2669908},
    "net_parent": {"FY2022": 2029818, "FY2023": 1607722, "FY2024": 1010506, "FY2025": 1384445, "FY2026": 1911951},
    "eps_basic_us_c": {"FY2022": 17.45, "FY2023": 13.50, "FY2024": 8.41, "FY2025": 11.30, "FY2026": 15.63},
    "total_assets": {"FY2022": 44510444, "FY2023": 38920057, "FY2024": 38750954, "FY2025": 44230812, "FY2026": 57129094},
    "net_assets": {"FY2022": 5394701, "FY2023": 6047021, "FY2024": 6081187, "FY2025": 6659917, "FY2026": 8443613},
}
five_year["roe_pct"] = {k: round(five_year["net_parent"][k] / five_year["net_assets"][k] * 100, 1)
                        for k in five_year["net_parent"]}
five_year["revenue_yoy_pct"] = {
    k: round(five_year["revenue"][k] / five_year["revenue"][p] * 100 - 100, 1)
    for k, p in zip(["FY2023", "FY2024", "FY2025", "FY2026"], ["FY2022", "FY2023", "FY2024", "FY2025"])}

# ---------- 9. Scenario prices ----------
def scenario(profit_usd_m, pe, shares_m):
    mcap_usd_m = profit_usd_m * pe
    return round(mcap_usd_m * HKD_PER_USD / shares_m, 1)

DIL = (SHARES_30SEP26 + WARRANT_SHARES + CB2028_SHARES) / 1e6
scenarios = {
    "bear": {"assumption": "AI 伺服器毛利回落＋PC 成本受壓；經調整年度利潤 US$2.0bn、10x、全稀釋",
             "price_hkd": scenario(2000, 10, DIL)},
    "base": {"assumption": "AI 伺服器盈利可持續但增速放緩；US$3.6bn、12x、全稀釋",
             "price_hkd": scenario(3600, 12, DIL)},
    "bull": {"assumption": "訂單儲備兌現、ISG 利潤率企穩 9%＋；US$5.0bn、14x、全稀釋",
             "price_hkd": scenario(5000, 14, DIL)},
}

out = {
    "ttm_to_2026_09_30": {
        "revenue_usd_m": round(ttm_rev / 1000, 1),
        "cogs_usd_m": round(ttm_cogs / 1000, 1),
        "ocf_usd_m": round(ttm_ocf / 1000, 1),
        "capex_usd_m": round(ttm_capex / 1000, 1),
        "adj_parent_profit_usd_m": round(adj_ttm / 1000, 1),
    },
    "working_capital_days": wc,
    "per_share_and_valuation": per_share,
    "cash_quality": cash_q,
    "working_capital_cash_drag_h1fy2027": wc_drag,
    "receivables_ageing": ageing,
    "five_year": five_year,
    "scenarios": scenarios,
    "adjusted_profit_reported": adj_parent,
    "extra": extra,
}
Path("workspace/report_metrics.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=2))