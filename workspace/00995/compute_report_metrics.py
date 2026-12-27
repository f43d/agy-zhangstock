#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deterministic derived metrics calculator for 00995 (Anhui Expressway).
Reads ONLY verified_metrics.json, raw_extracted.json, market_quotes.json,
and explicitly documented primary-filing footnote constants (with OCR page refs).
Outputs workspace/00995/report_metrics.json for forensic_findings.md, report_v1.md,
and check_numbers.py traceability. Zero mental math.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
VERIFIED = json.loads((BASE / "verified_metrics.json").read_text(encoding="utf-8"))
RAW = json.loads((BASE / "raw_extracted.json").read_text(encoding="utf-8"))
MARKET = json.loads((BASE / "market_quotes.json").read_text(encoding="utf-8"))

def r(val, nd=2):
    return None if val is None else round(val, nd)

def pct(num, den, nd=2):
    if den in (None, 0) or num is None:
        return None
    return round(num / den * 100.0, nd)

def ratio(num, den, nd=2):
    if den in (None, 0) or num is None:
        return None
    return round(num / den, nd)

def yoy(curr, prev, nd=2):
    if prev in (None, 0) or curr is None:
        return None
    return round((curr - prev) / abs(prev) * 100.0, nd)

# Helper maps
raw_p = {p["period_id"]: p for p in RAW["periods"]}
ver_p = {p["period_id"]: p for p in VERIFIED["periods_verified"]}
ver_sq = {p["period_id"]: p for p in VERIFIED["standalone_quarters_verified"]}
ver_ttm = {p["period_id"]: p for p in VERIFIED["ttm_verified"]}

# Primary FX & Market Constants
hkd_per_usd = MARKET["fx_rates"]["HKD=X"]   # 7.8377
rmb_per_usd = MARKET["fx_rates"]["CNY=X"]   # 6.6808
rmb_per_hkd = rmb_per_usd / hkd_per_usd     # ~0.852393
hkd_per_rmb = 1.0 / rmb_per_hkd

quote_h = MARKET["quotes"][0]
price_h_hkd = quote_h["close_price"]        # 14.78
price_h_rmb = price_h_hkd * rmb_per_hkd
price_a_rmb = 18.55                         # yfinance 600012.SS 2026-12-25 (market_context.md)
cn10y_pct = 1.56                            # TradingEconomics 2026-12-25 (market_context.md)
us10y_pct = MARKET["benchmark_rf_10y"]["yield_pct"]  # 5.028

# Shares
shares_2024 = raw_p["2024FY"]["notes"]["shares_total"]        # 1,658,610,000
shares_pre = raw_p["2025FY"]["notes"]["shares_total"]         # 1,708,591,889
shares_a = raw_p["2025FY"]["notes"]["shares_a"]               # 1,165,600,000
shares_h_pre = raw_p["2025FY"]["notes"]["shares_h"]           # 542,991,889
new_h_shares = 53_087_876                                     # ann_20261217_hshare_ocr.md
shares_post = shares_pre + new_h_shares                       # 1,761,679,765
shares_h_post = shares_h_pre + new_h_shares                   # 596,079,765

# ---------------------------------------------------------------------------
# 1. IFRIC 12 / CAS Interpretation 14 — Ex-Construction Core Adjustments
# ---------------------------------------------------------------------------
# Note: 2025Q3 ex-construction revenue derived from 2026Q3_ocr p.11 disclosed YoY -2.29%,
# and 2026H1 exact yuan construction service rev from 2026H1_ocr p.22 (689,799,531.10).
const_2024_yi = raw_p["2024FY"]["notes"]["construction_service_revenue_k"] / 1e5
const_2025h1_yi = raw_p["2025H1"]["notes"]["construction_service_revenue_k"] / 1e5
const_2025fy_yi = raw_p["2025FY"]["notes"]["construction_service_revenue_k"] / 1e5
const_2026h1_yi = raw_p["2026H1"]["notes"]["construction_service_revenue_k"] / 1e5
const_2026h1_exact_yuan = 689_799_531.10   # 2026H1_ocr p.22
const_2026q3_9m_yuan = raw_p["2026Q3"]["notes"]["construction_service_revenue_yuan"]
const_2026q3_9m_yi = const_2026q3_9m_yuan / 1e8
const_2026q3_sa_yi = (const_2026q3_9m_yuan - const_2026h1_exact_yuan) / 1e8
# Derive 2025Q3 9M construction from disclosed 2026Q3 9M ex-const YoY = -2.29%
# Also cross-check against 2025Q3 rev - toll - other; label explicitly as derived_from_disclosed_yoy
rev_2025q3_9m_yuan = raw_p["2025Q3"]["income_statement"]["revenue"]
rev_2026q3_9m_yuan = raw_p["2026Q3"]["income_statement"]["revenue"]
ex_const_2026q3_9m_yuan = raw_p["2026Q3"]["notes"]["ex_construction_revenue_yuan"]
ex_const_2025q3_9m_est_yuan = ex_const_2026q3_9m_yuan / (1.0 - 0.0229)
const_2025q3_9m_est_yi = (rev_2025q3_9m_yuan - ex_const_2025q3_9m_est_yuan) / 1e8

def ex_const_block(rev_k_or_y, cost_k_or_y, const_val):
    ex_rev = rev_k_or_y - const_val
    ex_cost = cost_k_or_y - const_val
    gp = rev_k_or_y - cost_k_or_y
    return {
        "reported_rev_yi": r(rev_k_or_y, 4),
        "construction_rev_yi": r(const_val, 4),
        "construction_share_pct": pct(const_val, rev_k_or_y),
        "ex_construction_rev_yi": r(ex_rev, 4),
        "reported_gross_profit_yi": r(gp, 4),
        "reported_gm_pct": pct(gp, rev_k_or_y),
        "ex_construction_gm_pct": pct(gp, ex_rev),
        "gm_distortion_pp": r(pct(gp, ex_rev) - pct(gp, rev_k_or_y), 2),
    }

ifric12 = {
    "2024FY": ex_const_block(
        raw_p["2024FY"]["income_statement"]["revenue"] / 1e5,
        raw_p["2024FY"]["income_statement"]["operating_cost"] / 1e5,
        const_2024_yi,
    ),
    "2025H1": ex_const_block(
        raw_p["2025H1"]["income_statement"]["revenue"] / 1e5,
        raw_p["2025H1"]["income_statement"]["operating_cost"] / 1e5,
        const_2025h1_yi,
    ),
    "2025FY": ex_const_block(
        raw_p["2025FY"]["income_statement"]["revenue"] / 1e5,
        raw_p["2025FY"]["income_statement"]["operating_cost"] / 1e5,
        const_2025fy_yi,
    ),
    "2026H1": ex_const_block(
        raw_p["2026H1"]["income_statement"]["revenue"] / 1e5,
        raw_p["2026H1"]["income_statement"]["operating_cost"] / 1e5,
        const_2026h1_yi,
    ),
    "2026Q3_9M": ex_const_block(
        rev_2026q3_9m_yuan / 1e8,
        raw_p["2026Q3"]["income_statement"]["operating_cost"] / 1e8,
        const_2026q3_9m_yi,
    ),
    "2025Q3_9M_implied": ex_const_block(
        rev_2025q3_9m_yuan / 1e8,
        raw_p["2025Q3"]["income_statement"]["operating_cost"] / 1e8,
        const_2025q3_9m_est_yi,
    ),
    "2026Q3_standalone": ex_const_block(
        ver_sq["2026Q3_standalone"]["scale_yi"]["revenue"],
        (raw_p["2026Q3"]["income_statement"]["operating_cost"] / 1e8) - (raw_p["2026H1"]["income_statement"]["operating_cost"] / 1e5),
        const_2026q3_sa_yi,
    ),
    "yoy_growth": {
        "2025FY_vs_2024FY_reported_rev_pct": yoy(raw_p["2025FY"]["income_statement"]["revenue"], raw_p["2024FY"]["income_statement"]["revenue"]),
        "2025FY_vs_2024FY_ex_const_rev_pct": yoy(raw_p["2025FY"]["notes"]["ex_construction_revenue_k"], raw_p["2024FY"]["notes"]["ex_construction_revenue_k"]),
        "2025FY_vs_2024FY_toll_rev_pct": yoy(raw_p["2025FY"]["notes"]["toll_revenue_k"], raw_p["2024FY"]["notes"]["toll_revenue_k"]),
        "2025FY_vs_2024FY_const_rev_pct": yoy(const_2025fy_yi, const_2024_yi),
        "2026H1_vs_2025H1_reported_rev_pct": yoy(raw_p["2026H1"]["income_statement"]["revenue"], raw_p["2025H1"]["income_statement"]["revenue"]),
        "2026H1_vs_2025H1_ex_const_rev_pct": yoy(raw_p["2026H1"]["notes"]["ex_construction_revenue_k"], raw_p["2025H1"]["notes"]["ex_construction_revenue_k"]),
        "2026H1_vs_2025H1_toll_rev_pct": yoy(raw_p["2026H1"]["notes"]["toll_revenue_k"], raw_p["2025H1"]["notes"]["toll_revenue_k"]),
        "2026H1_vs_2025H1_const_rev_pct": yoy(const_2026h1_yi, const_2025h1_yi),
        "2026Q3_9M_vs_2025Q3_9M_reported_rev_pct": yoy(rev_2026q3_9m_yuan, rev_2025q3_9m_yuan),
        "2026Q3_9M_vs_2025Q3_9M_ex_const_rev_pct_disclosed": -2.29,
        "2026Q3_9M_vs_2025Q3_9M_toll_rev_pct": yoy(raw_p["2026Q3"]["notes"]["toll_revenue_after_tax_yuan"], raw_p["2025Q3"]["notes"]["toll_revenue_after_tax_yuan"]),
        "2026Q3_sa_toll_rev_pct_disclosed": -8.50,
    },
    "2025FY_cost_ex_const_yoy_pct": yoy(
        raw_p["2025FY"]["income_statement"]["operating_cost"] - raw_p["2025FY"]["notes"]["construction_service_cost_k"],
        raw_p["2024FY"]["income_statement"]["operating_cost"] - raw_p["2024FY"]["notes"]["construction_service_cost_k"],
    ),
}

# ---------------------------------------------------------------------------
# 2. CAS vs HKFRS OCF & Cash Realization Normalization
# ---------------------------------------------------------------------------
def ocf_norm_block(pid, is_cas=False):
    vp = ver_p[pid]
    rp = raw_p[pid]
    core_p = vp["scale_yi"]["core_profit_full_fin"]
    np_p = vp["scale_yi"]["net_profit_parent"]
    if not is_cas:
        hk_ocf_yi = rp["cash_flow"]["ocf"] / 1e5
        int_paid_yi = rp["notes"]["interest_paid_in_ocf_k"] / 1e5
        cas_ocf_yi = rp["notes"]["cas_summary"]["ocf_yuan"] / 1e8
        adj_ocf_ex_int_yi = hk_ocf_yi + int_paid_yi
        # Core profit cash realization using CAS OCF (excluding interest paid) vs HKFRS OCF
        core_int_only_yi = vp["scale_yi"]["core_profit_int_only"]
        return {
            "standard": "HKFRS",
            "hkfrs_ocf_yi": r(hk_ocf_yi, 4),
            "interest_paid_in_ocf_yi": r(int_paid_yi, 4),
            "hkfrs_ocf_plus_int_paid_yi": r(adj_ocf_ex_int_yi, 4),
            "cas_disclosed_ocf_yi": r(cas_ocf_yi, 4),
            "cas_vs_hkfrs_ocf_diff_yi": r(cas_ocf_yi - hk_ocf_yi, 4),
            "hkfrs_core_cash_realization_x": vp["ratios"]["core_profit_cash_realization_x"],
            "cas_core_cash_realization_x": ratio(cas_ocf_yi, core_int_only_yi),
            "hkfrs_np_cash_content_x": ratio(hk_ocf_yi, np_p),
            "cas_np_cash_content_x": ratio(cas_ocf_yi, np_p),
        }
    else:
        cas_ocf_yi = rp["cash_flow"]["ocf"] / 1e8
        int_exp_yi = rp["income_statement"]["interest_expenses"] / 1e8
        proxy_hkfrs_ocf_yi = cas_ocf_yi - int_exp_yi  # proxy using interest_exp as int paid
        return {
            "standard": "CAS",
            "cas_disclosed_ocf_yi": r(cas_ocf_yi, 4),
            "interest_exp_proxy_yi": r(int_exp_yi, 4),
            "hkfrs_proxy_ocf_yi": r(proxy_hkfrs_ocf_yi, 4),
            "cas_core_cash_realization_x": vp["ratios"]["core_profit_cash_realization_x"],
            "hkfrs_proxy_core_cash_realization_x": ratio(proxy_hkfrs_ocf_yi, vp["scale_yi"]["core_profit_int_only"]),
            "cas_np_cash_content_x": ratio(cas_ocf_yi, np_p),
            "hkfrs_proxy_np_cash_content_x": ratio(proxy_hkfrs_ocf_yi, np_p),
        }

cas_hkfrs_norm = {
    "2024FY": ocf_norm_block("2024FY", False),
    "2025H1": ocf_norm_block("2025H1", False),
    "2025FY": ocf_norm_block("2025FY", False),
    "2026H1": ocf_norm_block("2026H1", False),
    "2025Q3_9M": ocf_norm_block("2025Q3", True),
    "2026Q3_9M": ocf_norm_block("2026Q3", True),
    "2025FY_cas_vs_hkfrs_equity_diff_wan": r((raw_p["2025FY"]["balance_sheet"]["equity_parent"] * 1000 - raw_p["2025FY"]["notes"]["cas_summary"]["equity_parent_yuan"]) / 1e4, 2),
    "2026H1_cas_vs_hkfrs_equity_diff_wan": r((raw_p["2026H1"]["balance_sheet"]["equity_parent"] * 1000 - raw_p["2026H1"]["notes"]["cas_summary"]["equity_parent_yuan"]) / 1e4, 2),
    "2025FY_cas_vs_hkfrs_np_diff_wan": r((raw_p["2025FY"]["income_statement"]["net_profit_parent"] * 1000 - raw_p["2025FY"]["notes"]["cas_summary"]["net_profit_parent_yuan"]) / 1e4, 2),
    "2026H1_cas_vs_hkfrs_np_diff_wan": r((raw_p["2026H1"]["income_statement"]["net_profit_parent"] * 1000 - raw_p["2026H1"]["notes"]["cas_summary"]["net_profit_parent_yuan"]) / 1e4, 2),
}

# ---------------------------------------------------------------------------
# 3. Earnings Quality: Changxin FVTPL Gain, Non-Recurring & Tax Rate
# ---------------------------------------------------------------------------
pbt_2026q3_yi = raw_p["2026Q3"]["income_statement"]["profit_before_tax"] / 1e8
pbt_2025q3_yi = raw_p["2025Q3"]["income_statement"]["profit_before_tax"] / 1e8
fvtpl_2026q3_9m_yi = raw_p["2026Q3"]["notes"]["fv_change_fvtpl_yuan"] / 1e8          # 4.1957
fvtpl_2026h1_yi = raw_p["2026H1"]["notes"]["fv_change_fvtpl_k"] / 1e5                # 1.1823
fvtpl_2026q3_sa_yi = fvtpl_2026q3_9m_yi - fvtpl_2026h1_yi                            # 3.0135
fvtpl_2025q3_9m_yi = raw_p["2025Q3"]["notes"]["fv_change_fvtpl_yuan"] / 1e8          # 0.3198
fvtpl_2025h1_yi = raw_p["2025H1"]["notes"]["fv_change_fvtpl_k"] / 1e5                # 0.5851
fvtpl_2025q3_sa_yi = fvtpl_2025q3_9m_yi - fvtpl_2025h1_yi                            # -0.2653
fvtpl_2025fy_yi = raw_p["2025FY"]["notes"]["fv_change_fvtpl_k"] / 1e5                # 0.1068
fvtpl_2024fy_yi = raw_p["2024FY"]["notes"]["fv_change_fvtpl_k"] / 1e5                # -0.3185

# Non-recurring net profit (扣非歸母淨利, CAS disclosed)
kf_2025fy_yuan = raw_p["2025FY"]["notes"]["cas_summary"]["net_profit_parent_ex_non_recurring_yuan"]
kf_2026h1_yuan = raw_p["2026H1"]["notes"]["cas_summary"]["net_profit_parent_ex_non_recurring_yuan"]
kf_2026q3_9m_yuan = raw_p["2026Q3"]["notes"]["net_profit_parent_ex_non_recurring_yuan"]
kf_2025q3_9m_yuan = 1_373_686_500.0  # 2026Q3_ocr p.11 ("137,368.65萬元")
kf_2026q3_sa_yuan = raw_p["2026Q3"]["notes"]["q3_standalone_cas_disclosed_yuan"]["net_profit_parent_ex_non_recurring"]
kf_2026q3_ttm_yuan = kf_2025fy_yuan + kf_2026q3_9m_yuan - kf_2025q3_9m_yuan
non_rec_2026q3_9m_aftertax_yuan = 325_984_080.10  # 2026Q3_ocr p.5
non_rec_2026q3_sa_aftertax_yuan = 229_721_393.49  # 2026Q3_ocr p.5

# CAS standalone Q3 2026 & 2025
np_2026q3_sa_cas_yuan = raw_p["2026Q3"]["notes"]["q3_standalone_cas_disclosed_yuan"]["net_profit_parent"]
pbt_2026q3_sa_cas_yuan = raw_p["2026Q3"]["notes"]["q3_standalone_cas_disclosed_yuan"]["pbt"]
np_2025q3_sa_cas_yuan = raw_p["2025Q3"]["notes"]["cas_2025_quarterly_standalone_yuan"]["Q3"]["net_profit_parent"]
non_rec_diff_2026q3_9m_yi = (raw_p["2026Q3"]["income_statement"]["net_profit_parent"] - kf_2026q3_9m_yuan) / 1e8

# Effective tax rates
etr = {}
for pid in ["2024FY", "2025H1", "2025Q3", "2025FY", "2026H1", "2026Q3"]:
    inc = raw_p[pid]["income_statement"]
    etr[pid] = pct(inc["income_tax"], inc["profit_before_tax"])

# 2025FY tax reconciliation (Note 10c, p.223)
statutory_tax_2025_yi = 652_235 / 1e5
actual_tax_2025_yi = 748_340 / 1e5
unrecog_loss_tax_2025_yi = 112_667 / 1e5

# TTM reported (CAS mixed from verified_metrics.json = 21.4765 yi; also pure CAS 2025FY+9M-9M)
np_ttm_2026q3_yi = ver_ttm["2026Q3_TTM"]["scale_yi"]["net_profit_parent"]  # 21.4765
np_ttm_2026q3_pure_cas_yi = (
    raw_p["2025FY"]["notes"]["cas_summary"]["net_profit_parent_yuan"]
    + raw_p["2026Q3"]["income_statement"]["net_profit_parent"]
    - raw_p["2025Q3"]["income_statement"]["net_profit_parent"]
) / 1e8
# Check 2026Q3 9M ex-FVTPL after-tax proxy (25% CIT, no NCI adj)
fvtpl_2026q3_9m_after25_yi = fvtpl_2026q3_9m_yi * 0.75
fvtpl_2025q3_9m_after25_yi = fvtpl_2025q3_9m_yi * 0.75
np_2026q3_9m_yi = raw_p["2026Q3"]["income_statement"]["net_profit_parent"] / 1e8
np_2025q3_9m_yi = raw_p["2025Q3"]["income_statement"]["net_profit_parent"] / 1e8

earnings_quality = {
    "fvtpl_pre_tax_yi": {
        "2024FY": r(fvtpl_2024fy_yi, 4),
        "2025H1": r(fvtpl_2025h1_yi, 4),
        "2025Q3_9M": r(fvtpl_2025q3_9m_yi, 4),
        "2025Q3_sa": r(fvtpl_2025q3_sa_yi, 4),
        "2025FY": r(fvtpl_2025fy_yi, 4),
        "2026H1": r(fvtpl_2026h1_yi, 4),
        "2026Q3_9M": r(fvtpl_2026q3_9m_yi, 4),
        "2026Q3_sa": r(fvtpl_2026q3_sa_yi, 4),
    },
    "fvtpl_share_of_pbt_pct": {
        "2025FY": pct(fvtpl_2025fy_yi, raw_p["2025FY"]["income_statement"]["profit_before_tax"] / 1e5),
        "2026H1": pct(fvtpl_2026h1_yi, raw_p["2026H1"]["income_statement"]["profit_before_tax"] / 1e5),
        "2026Q3_9M": pct(fvtpl_2026q3_9m_yi, pbt_2026q3_yi),
        "2026Q3_sa": pct(fvtpl_2026q3_sa_yi, pbt_2026q3_sa_cas_yuan / 1e8),
    },
    "ex_fvtpl_pbt_yi": {
        "2025Q3_9M": r(pbt_2025q3_yi - fvtpl_2025q3_9m_yi, 4),
        "2026Q3_9M": r(pbt_2026q3_yi - fvtpl_2026q3_9m_yi, 4),
        "yoy_pct": yoy(pbt_2026q3_yi - fvtpl_2026q3_9m_yi, pbt_2025q3_yi - fvtpl_2025q3_9m_yi),
    },
    "ex_fvtpl_np_25tax_proxy_yi": {
        "2025Q3_9M": r(np_2025q3_9m_yi - fvtpl_2025q3_9m_after25_yi, 4),
        "2026Q3_9M": r(np_2026q3_9m_yi - fvtpl_2026q3_9m_after25_yi, 4),
        "yoy_pct": yoy(np_2026q3_9m_yi - fvtpl_2026q3_9m_after25_yi, np_2025q3_9m_yi - fvtpl_2025q3_9m_after25_yi),
    },
    "non_recurring_and_kf_yi": {
        "2025FY_kf_np": r(kf_2025fy_yuan / 1e8, 4),
        "2026H1_kf_np": r(kf_2026h1_yuan / 1e8, 4),
        "2025Q3_9M_kf_np": r(kf_2025q3_9m_yuan / 1e8, 4),
        "2026Q3_9M_kf_np": r(kf_2026q3_9m_yuan / 1e8, 4),
        "2026Q3_9M_kf_yoy_pct": yoy(kf_2026q3_9m_yuan, kf_2025q3_9m_yuan),
        "2026Q3_9M_non_rec_aftertax": r(non_rec_2026q3_9m_aftertax_yuan / 1e8, 4),
        "2026Q3_9M_non_rec_share_of_np_pct": pct(non_rec_2026q3_9m_aftertax_yuan, raw_p["2026Q3"]["income_statement"]["net_profit_parent"]),
        "2026Q3_sa_reported_np_cas": r(np_2026q3_sa_cas_yuan / 1e8, 4),
        "2026Q3_sa_reported_yoy_cas_pct": yoy(np_2026q3_sa_cas_yuan, np_2025q3_sa_cas_yuan),
        "2026Q3_sa_kf_np": r(kf_2026q3_sa_yuan / 1e8, 4),
        "2026Q3_sa_non_rec_aftertax": r(non_rec_2026q3_sa_aftertax_yuan / 1e8, 4),
        "2026Q3_sa_non_rec_share_of_np_pct": pct(non_rec_2026q3_sa_aftertax_yuan, np_2026q3_sa_cas_yuan),
        "2026Q3_TTM_reported_np_verified": r(np_ttm_2026q3_yi, 4),
        "2026Q3_TTM_reported_np_pure_cas": r(np_ttm_2026q3_pure_cas_yi, 4),
        "2026Q3_TTM_kf_np": r(kf_2026q3_ttm_yuan / 1e8, 4),
        "2026Q3_TTM_non_rec_gap_yi": r(np_ttm_2026q3_pure_cas_yi - kf_2026q3_ttm_yuan / 1e8, 4),
        "cas_vs_mixed_q3_sa_diff_wan": r((np_2026q3_sa_cas_yuan / 1e8 - ver_sq["2026Q3_standalone"]["scale_yi"]["net_profit_parent"]) * 1e4, 2),
    },
    "effective_tax_rate_pct": etr,
    "2025FY_tax_reconciliation_yi": {
        "statutory_25pct": r(statutory_tax_2025_yi, 4),
        "actual_tax": r(actual_tax_2025_yi, 4),
        "excess_over_statutory": r(actual_tax_2025_yi - statutory_tax_2025_yi, 4),
        "unrecognized_tax_loss_dta_impact": r(unrecog_loss_tax_2025_yi, 4),
    },
    "finance_expenses_yoy_pct": {
        "2025FY_vs_2024FY_hkfrs": yoy(raw_p["2025FY"]["income_statement"]["finance_expenses"], raw_p["2024FY"]["income_statement"]["finance_expenses"]),
        "2026H1_vs_2025H1_hkfrs": yoy(raw_p["2026H1"]["income_statement"]["finance_expenses"], raw_p["2025H1"]["income_statement"]["finance_expenses"]),
        "2026Q3_9M_vs_2025Q3_9M_cas": yoy(raw_p["2026Q3"]["income_statement"]["finance_expenses"], raw_p["2025Q3"]["income_statement"]["finance_expenses"]),
        "2026Q3_9M_interest_exp_yoy_cas": yoy(raw_p["2026Q3"]["income_statement"]["interest_expenses"], raw_p["2025Q3"]["income_statement"]["interest_expenses"]),
    },
    "investment_income_2026q3_breakdown_yi": {
        "total_inv_inc_incl_fvtpl": r(raw_p["2026Q3"]["income_statement"]["investment_income"] / 1e8, 4),
        "realized_inv_inc": r(raw_p["2026Q3"]["notes"]["investment_income_realized_yuan"] / 1e8, 4),
        "share_of_associates": r(raw_p["2026Q3"]["notes"]["share_of_associates_yuan"] / 1e8, 4),
        "fvtpl_unrealized": r(fvtpl_2026q3_9m_yi, 4),
        "fvtpl_share_of_total_inv_inc_pct": pct(fvtpl_2026q3_9m_yi, raw_p["2026Q3"]["income_statement"]["investment_income"] / 1e8),
    },
    "government_grants_2025FY_yi": {
        "asset_related_amort_k": 12_930,
        "income_related_k": 963,
        "total_grants_yi": r((12_930 + 963) / 1e5, 4),
        "share_of_pbt_pct": pct(12_930 + 963, raw_p["2025FY"]["income_statement"]["profit_before_tax"]),
    },
}

# ---------------------------------------------------------------------------
# 4. Asset Restructuring, Concession, CapEx/D&A, FCF/Dividend & Toll Cliffs
# ---------------------------------------------------------------------------
def inv_asset_share(pid):
    vp = ver_p[pid]
    s = vp["scale_yi"]
    ta = s["total_assets"]
    if not ta:
        return None
    return {
        "total_assets_yi": s["total_assets"],
        "operating_assets_yi": s["operating_assets_broad"],
        "operating_share_pct": pct(s["operating_assets_broad"], ta),
        "investment_assets_yi": s["investment_assets"],
        "investment_share_pct": pct(s["investment_assets"], ta),
        "monetary_funds_yi": s["monetary_funds"],
        "unrestricted_cash_yi": s["unrestricted_cash"],
        "restricted_or_term_cash_yi": r(s["monetary_funds"] - s["unrestricted_cash"], 4),
        "restricted_cash_share_of_mf_pct": pct(s["monetary_funds"] - s["unrestricted_cash"], s["monetary_funds"]),
        "true_ibd_yi": s["true_ibd_incl_lease"],
        "net_debt_ex_unrestricted_yi": r(s["true_ibd_incl_lease"] - s["unrestricted_cash"], 4),
        "net_debt_ex_monetary_yi": r(s["true_ibd_incl_lease"] - s["monetary_funds"], 4),
        "st_ibd_share_of_total_ibd_pct": pct(s["true_st_ibd"], s["true_ibd_incl_lease"]),
        "debt_to_asset_pct": vp["ratios"]["debt_to_asset_pct"],
        "true_ibd_ratio_pct": vp["ratios"]["true_ibd_ratio_pct"],
    }

bs_structure = {pid: inv_asset_share(pid) for pid in ["2024FY", "2025FY", "2026H1", "2026Q3"]}
bs_structure["2025FY_shandong_prepay_yi"] = r(raw_p["2025FY"]["balance_sheet"]["other_non_current_assets"] / 1e5, 4)
bs_structure["2026Q3_investment_breakdown_yi"] = {
    "ltei_associates": r(raw_p["2026Q3"]["balance_sheet"]["long_term_equity_investments"] / 1e8, 4),
    "fvoci_equity": r(raw_p["2026Q3"]["balance_sheet"]["other_equity_investments"] / 1e8, 4),
    "fvtpl_funds_reit": r(raw_p["2026Q3"]["balance_sheet"]["other_non_current_financial_assets"] / 1e8, 4),
    "investment_property": r(raw_p["2026Q3"]["balance_sheet"]["investment_property"] / 1e8, 4),
}
bs_structure["2026Q3_intangible_share_of_ta_pct"] = pct(
    raw_p["2026Q3"]["balance_sheet"]["intangible_assets_ex_goodwill"],
    raw_p["2026Q3"]["balance_sheet"]["total_assets"],
)
bs_structure["tangible_net_assets_ex_concession_note"] = "Highway operator: intangible assets are government-granted toll-road concessions (200.29億 at 2026Q3), NOT M&A goodwill (goodwill = 0.00). Thus standard P/B equals P/TBV-ex-goodwill."
bs_structure["debt_jump_2024_to_2026Q3_yi"] = r(ver_p["2026Q3"]["scale_yi"]["true_ibd_incl_lease"] - ver_p["2024FY"]["scale_yi"]["true_ibd_incl_lease"], 4)
bs_structure["debt_jump_2024_to_2026Q3_pct"] = yoy(ver_p["2026Q3"]["scale_yi"]["true_ibd_incl_lease"], ver_p["2024FY"]["scale_yi"]["true_ibd_incl_lease"])
bs_structure["debt_to_asset_jump_2024_to_2026H1_pp"] = r(ver_p["2026H1"]["ratios"]["debt_to_asset_pct"] - ver_p["2024FY"]["ratios"]["debt_to_asset_pct"], 2)
bs_structure["debt_to_asset_jump_2024_to_2026Q3_pp"] = r(ver_p["2026Q3"]["ratios"]["debt_to_asset_pct"] - ver_p["2024FY"]["ratios"]["debt_to_asset_pct"], 2)

# Concession metrics (Note 13 / 2025FY)
conc_2024_gross = raw_p["2024FY"]["notes"]["concession_gross_k"]
conc_2024_acc = raw_p["2024FY"]["notes"]["concession_acc_amort_k"]
conc_2024_amort = raw_p["2024FY"]["notes"]["concession_amort_year_k"]
ppe_2024_dep = raw_p["2024FY"]["notes"]["ppe_depreciation_year_k"]

conc_2025_gross = raw_p["2025FY"]["notes"]["concession_gross_k"]
conc_2025_acc = raw_p["2025FY"]["notes"]["concession_acc_amort_k"]
conc_2025_net = raw_p["2025FY"]["notes"]["concession_net_k"]
conc_2025_amort = raw_p["2025FY"]["notes"]["concession_amort_year_k"]
ppe_2025_dep = raw_p["2025FY"]["notes"]["ppe_depreciation_year_k"]

conc_2026h1_amort = raw_p["2026H1"]["notes"]["concession_amort_period_k"]
ppe_2026h1_dep = raw_p["2026H1"]["notes"]["ppe_depreciation_period_k"]
conc_2025h1_amort = raw_p["2025H1"]["notes"]["concession_amort_period_k"]
ppe_2025h1_dep = raw_p["2025H1"]["notes"]["ppe_depreciation_period_k"]

# CapEx / D&A and FCF / Dividend Coverage
capex_2024_yi = raw_p["2024FY"]["cash_flow"]["capex_cash_paid"] / 1e5
da_2024_yi = (conc_2024_amort + ppe_2024_dep) / 1e5
capex_2025_yi = raw_p["2025FY"]["cash_flow"]["capex_cash_paid"] / 1e5
da_2025_yi = (conc_2025_amort + ppe_2025_dep) / 1e5
capex_2025h1_yi = raw_p["2025H1"]["cash_flow"]["capex_cash_paid"] / 1e5
da_2025h1_yi = (conc_2025h1_amort + ppe_2025h1_dep) / 1e5
capex_2026h1_yi = raw_p["2026H1"]["cash_flow"]["capex_cash_paid"] / 1e5
da_2026h1_yi = (conc_2026h1_amort + ppe_2026h1_dep) / 1e5
capex_2026q3_9m_yi = raw_p["2026Q3"]["cash_flow"]["capex_cash_paid"] / 1e8
capex_2025q3_9m_yi = raw_p["2025Q3"]["cash_flow"]["capex_cash_paid"] / 1e8
capex_ttm_2026q3_yi = capex_2025_yi + capex_2026q3_9m_yi - capex_2025q3_9m_yi

fcf_2024_yi = ver_p["2024FY"]["scale_yi"]["free_cash_flow"]
fcf_2025_yi = ver_p["2025FY"]["scale_yi"]["free_cash_flow"]
fcf_2026h1_yi = ver_p["2026H1"]["scale_yi"]["free_cash_flow"]
fcf_2026q3_9m_yi = ver_p["2026Q3"]["scale_yi"]["free_cash_flow"]
fcf_ttm_2026q3_yi = ver_ttm["2026Q3_TTM"]["scale_yi"]["free_cash_flow"]

div_2024_paid_yi = raw_p["2024FY"]["notes"]["dividend_paid_total_k"] / 1e5        # 9.9683 (for 2023FY)
div_2024_prop_yi = raw_p["2025FY"]["notes"]["dividend_paid_total_k"] / 1e5        # 10.3199 (for 2024FY, paid 2025)
div_2025_prop_yi = raw_p["2025FY"]["notes"]["dividend_proposed_total_k"] / 1e5    # 11.2767 (for 2025FY, paid 2026-07)

# 2027E Stress Test (ann_20261217_hshare_ocr.md)
capex_2027e_gaojie_yi = 29.70
capex_2027e_lianhuo_yi = 12.00
capex_2027e_digital_yi = 2.2189
capex_2027e_total_yi = capex_2027e_gaojie_yi + capex_2027e_lianhuo_yi + capex_2027e_digital_yi  # 43.9189
plan_fin_2027e_yi = 57.00
maturing_2027_banks_yi = 5.0104  # EB 1.95 + CMB 2.625 + CIB 0.4354 (ann_20261217)
# Stress test OCF (HKFRS equivalent) ~ 33.97 (CAS TTM) - 3.31 (annualized int_exp ~ 2.485*4/3)
annualized_int_exp_2026_yi = (raw_p["2026Q3"]["income_statement"]["interest_expenses"] / 1e8) * 4.0 / 3.0
hkfrs_ocf_ttm_est_yi = ver_ttm["2026Q3_TTM"]["scale_yi"]["ocf"] - annualized_int_exp_2026_yi
fcf_2027e_stress_yi = hkfrs_ocf_ttm_est_yi - capex_2027e_total_yi
div_2027e_at_60pct_kf_yi = (kf_2026q3_ttm_yuan / 1e8) * 0.60

concession_and_capex = {
    "2024FY_concession_acc_amort_pct": pct(conc_2024_acc, conc_2024_gross),
    "2025FY_concession_acc_amort_pct": pct(conc_2025_acc, conc_2025_gross),
    "2025FY_concession_net_share_of_ta_pct": pct(conc_2025_net, raw_p["2025FY"]["balance_sheet"]["total_assets"]),
    "2024FY_amort_rate_of_gross_pct": pct(conc_2024_amort, conc_2024_gross),
    "2025FY_amort_rate_of_gross_pct": pct(conc_2025_amort, conc_2025_gross),
    "2025FY_vs_2024FY_concession_amort_yoy_pct": yoy(conc_2025_amort, conc_2024_amort),
    "da_ex_ip_yi": {
        "2024FY": r(da_2024_yi, 4),
        "2025H1": r(da_2025h1_yi, 4),
        "2025FY": r(da_2025_yi, 4),
        "2026H1": r(da_2026h1_yi, 4),
    },
    "capex_yi": {
        "2024FY": r(capex_2024_yi, 4),
        "2025H1": r(capex_2025h1_yi, 4),
        "2025FY": r(capex_2025_yi, 4),
        "2026H1": r(capex_2026h1_yi, 4),
        "2025Q3_9M": r(capex_2025q3_9m_yi, 4),
        "2026Q3_9M": r(capex_2026q3_9m_yi, 4),
        "2026Q3_TTM": r(capex_ttm_2026q3_yi, 4),
    },
    "capex_to_da_x": {
        "2024FY": ratio(capex_2024_yi, da_2024_yi),
        "2025H1": ratio(capex_2025h1_yi, da_2025h1_yi),
        "2025FY": ratio(capex_2025_yi, da_2025_yi),
        "2026H1": ratio(capex_2026h1_yi, da_2026h1_yi),
        "2026Q3_TTM_vs_2025DA_proxy": ratio(capex_ttm_2026q3_yi, da_2025_yi),
        "2027E_plan_vs_2025DA_proxy": ratio(capex_2027e_total_yi, da_2025_yi),
    },
    "capex_to_ex_const_rev_pct": {
        "2024FY": pct(capex_2024_yi, raw_p["2024FY"]["notes"]["ex_construction_revenue_k"] / 1e5),
        "2025FY": pct(capex_2025_yi, raw_p["2025FY"]["notes"]["ex_construction_revenue_k"] / 1e5),
        "2026H1": pct(capex_2026h1_yi, raw_p["2026H1"]["notes"]["ex_construction_revenue_k"] / 1e5),
    },
    "capex_to_reported_rev_pct": {
        "2024FY": pct(capex_2024_yi, ver_p["2024FY"]["scale_yi"]["revenue"]),
        "2025FY": pct(capex_2025_yi, ver_p["2025FY"]["scale_yi"]["revenue"]),
        "2026H1": pct(capex_2026h1_yi, ver_p["2026H1"]["scale_yi"]["revenue"]),
    },
    "fcf_to_dividend_x": {
        "2024FY_fcf_vs_2024_prop_div": ratio(fcf_2024_yi, div_2024_prop_yi),
        "2024FY_fcf_vs_paid_div": ratio(fcf_2024_yi, div_2024_paid_yi),
        "2025FY_fcf_vs_2025_prop_div": ratio(fcf_2025_yi, div_2025_prop_yi),
        "2025FY_fcf_vs_paid_div": ratio(fcf_2025_yi, div_2024_prop_yi),
        "2026Q3_TTM_cas_fcf_vs_2025_prop_div": ratio(fcf_ttm_2026q3_yi, div_2025_prop_yi),
        "2026Q3_TTM_hkfrs_est_fcf_yi": r(hkfrs_ocf_ttm_est_yi - capex_ttm_2026q3_yi, 4),
        "2026Q3_TTM_hkfrs_est_fcf_vs_2025_prop_div": ratio(hkfrs_ocf_ttm_est_yi - capex_ttm_2026q3_yi, div_2025_prop_yi),
    },
    "2027E_stress_test": {
        "planned_capex_yi": r(capex_2027e_total_yi, 4),
        "planned_financing_yi": plan_fin_2027e_yi,
        "maturing_bank_debt_named_yi": maturing_2027_banks_yi,
        "annualized_int_exp_proxy_yi": r(annualized_int_exp_2026_yi, 4),
        "hkfrs_ocf_ttm_est_yi": r(hkfrs_ocf_ttm_est_yi, 4),
        "fcf_2027e_stress_yi": r(fcf_2027e_stress_yi, 4),
        "div_60pct_kf_ttm_yi": r(div_2027e_at_60pct_kf_yi, 4),
        "cash_gap_after_div_yi": r(fcf_2027e_stress_yi - div_2027e_at_60pct_kf_yi, 4),
    },
}

# Toll-road expiry exposure (2025FY road revenues in 萬元 from notes_excerpt.md / 2025FY MD&A p.22-27)
road_rev_2025_wan = {
    "hening": 148701,       # 2026-08-15 (tentative +5y pending)
    "guodao205": 8744,      # 2026-12-31
    "gaojie": 80854,        # 2029-09-30 (under expansion)
    "guangxuan": 65997,     # 2028-12 / 2029-07 (rebuilt 2025-01-27, pending 5y review)
    "fuzhou": 43568,        # 2039-12-26
    "ningxuanhang": 40124,  # 2043-2047
    "anqing_bridge": 33857, # 2033-12-25
    "yuewu": 27380,         # 2045-12-30
    "lianhuo": 25648,       # 2032-06-30 (expansion 2026-2029)
    "sixu": 20503,          # 2042-12-23
    "ninghuai": 12855,      # 2032-06-17
}
total_road_rev_2025_wan = sum(road_rev_2025_wan.values())  # 508,231 (incl tax/rounding vs 502,305.8 ex-tax)
exp_2026_wan = road_rev_2025_wan["hening"] + road_rev_2025_wan["guodao205"]
exp_2028_2029_wan = road_rev_2025_wan["gaojie"] + road_rev_2025_wan["guangxuan"]
exp_by_2029_wan = exp_2026_wan + exp_2028_2029_wan
exp_2032_2033_wan = road_rev_2025_wan["anqing_bridge"] + road_rev_2025_wan["lianhuo"] + road_rev_2025_wan["ninghuai"]

toll_expiry_cliff = {
    "total_2025_road_rev_wan_sum": total_road_rev_2025_wan,
    "expiring_2026_wan": exp_2026_wan,
    "expiring_2026_share_pct": pct(exp_2026_wan, total_road_rev_2025_wan),
    "hening_share_pct": pct(road_rev_2025_wan["hening"], total_road_rev_2025_wan),
    "guodao205_share_pct": pct(road_rev_2025_wan["guodao205"], total_road_rev_2025_wan),
    "expiring_2028_2029_wan": exp_2028_2029_wan,
    "expiring_2028_2029_share_pct": pct(exp_2028_2029_wan, total_road_rev_2025_wan),
    "cumulative_expiring_by_2029_wan": exp_by_2029_wan,
    "cumulative_expiring_by_2029_share_pct": pct(exp_by_2029_wan, total_road_rev_2025_wan),
    "expiring_2032_2033_share_pct": pct(exp_2032_2033_wan, total_road_rev_2025_wan),
    "long_tail_2039_2047_share_pct": pct(total_road_rev_2025_wan - exp_by_2029_wan - exp_2032_2033_wan, total_road_rev_2025_wan),
    "holiday_oct2026_free_yi": 1.3832,
    "holiday_oct2026_share_of_q3_toll_pct": pct(1.38318, 12.336867),
}

# ---------------------------------------------------------------------------
# 5. Parent-Subsidiary, Receivables, NCI & Related-Party Metrics (2025FY)
# ---------------------------------------------------------------------------
parent_2024_ibd_k = 187_067 + 82_933 + 1_498_802          # Note 42 p.281 = 1,768,802
parent_2025_ibd_k = 2_656_970 + 271_890 + 3_497_953 + 800_000  # Note 42 p.281 = 7,226,813
parent_2025_re_k = 11_313_802                             # Note 42 p.281
parent_2025_np_k = raw_p["2025FY"]["parent_income_statement"]["net_profit"]  # 1,497,160
parent_2024_np_k = raw_p["2024FY"]["parent_income_statement"]["net_profit"]  # 1,523,992
cons_2025_ibd_k = raw_p["2025FY"]["balance_sheet"]["short_term_borrowings"] + raw_p["2025FY"]["balance_sheet"]["non_current_liab_due_1y"] + raw_p["2025FY"]["balance_sheet"]["long_term_borrowings"] + raw_p["2025FY"]["balance_sheet"]["bonds_payable"]

parent_and_governance = {
    "parent_2024_ibd_yi": r(parent_2024_ibd_k / 1e5, 4),
    "parent_2025_ibd_yi": r(parent_2025_ibd_k / 1e5, 4),
    "parent_ibd_yoy_pct": yoy(parent_2025_ibd_k, parent_2024_ibd_k),
    "parent_2025_ibd_share_of_cons_pct": pct(parent_2025_ibd_k, cons_2025_ibd_k),
    "parent_2026h1_ibd_share_of_cons_pct": pct(76.22, 154.32),
    "parent_2025_debt_to_asset_pct": pct(raw_p["2025FY"]["parent_balance_sheet"]["total_liabilities"], raw_p["2025FY"]["parent_balance_sheet"]["total_assets"]),
    "parent_2024_debt_to_asset_pct": pct(raw_p["2024FY"]["parent_balance_sheet"]["total_liabilities"], raw_p["2024FY"]["parent_balance_sheet"]["total_assets"]),
    "parent_2025_re_yi": r(parent_2025_re_k / 1e5, 4),
    "parent_re_to_2025_div_x": ratio(parent_2025_re_k, raw_p["2025FY"]["notes"]["dividend_proposed_total_k"]),
    "parent_2025_np_to_2025_div_x": ratio(parent_2025_np_k, raw_p["2025FY"]["notes"]["dividend_proposed_total_k"]),
    "parent_2025_loans_to_subs_yi": r(raw_p["2025FY"]["parent_balance_sheet"]["loans_to_subsidiaries"] / 1e5, 4),
    "parent_2024_loans_to_subs_yi": r(raw_p["2024FY"]["parent_balance_sheet"]["loans_to_subsidiaries"] / 1e5, 4),
    "nci_2025fy_equity_share_pct": pct(raw_p["2025FY"]["balance_sheet"]["minority_equity"], raw_p["2025FY"]["balance_sheet"]["total_equity"]),
    "nci_2025fy_profit_share_pct": pct(raw_p["2025FY"]["income_statement"]["minority_profit"], raw_p["2025FY"]["income_statement"]["net_profit"]),
    "nci_2025fy_divergence_pp": r(
        pct(raw_p["2025FY"]["balance_sheet"]["minority_equity"], raw_p["2025FY"]["balance_sheet"]["total_equity"])
        - pct(raw_p["2025FY"]["income_statement"]["minority_profit"], raw_p["2025FY"]["income_statement"]["net_profit"]),
        2,
    ),
    "xuanguang_2025_debt_to_asset_pct": pct(1_102_500 + 3_883_552, 728_261 + 7_166_566),
    "ningxuanhang_2025_debt_to_asset_pct": pct(339_385 + 3_096_029, 59_994 + 3_432_817),
    "ningxuanhang_2025_net_margin_pct": pct(5_003_887.49, 404_960_570.56),
    "guangci_2025_debt_to_asset_pct": pct(40_811 + 722, 157_218 + 62_399),
    "other_rec_2024_share_of_ta_pct": pct(raw_p["2024FY"]["balance_sheet"]["other_receivables"], raw_p["2024FY"]["balance_sheet"]["total_assets"]),
    "other_rec_2025_share_of_ta_pct": pct(raw_p["2025FY"]["balance_sheet"]["other_receivables"], raw_p["2025FY"]["balance_sheet"]["total_assets"]),
    "other_rec_2026h1_share_of_ta_pct": pct(raw_p["2026H1"]["balance_sheet"]["other_receivables"], raw_p["2026H1"]["balance_sheet"]["total_assets"]),
    "other_rec_2026q3_share_of_ta_pct": pct(raw_p["2026Q3"]["balance_sheet"]["other_receivables"], raw_p["2026Q3"]["balance_sheet"]["total_assets"]),
    "ar_2025_aging_3y_plus_pct": pct(52_063, 321_120),
    "ar_2025_specific_impaired_pct": pct(28_776, 49_694),
    "ar_2025_total_bad_debt_pct": pct(29_886, 321_120),
    "debt_maturity_2025_bank_pct": {
        "within_1y": pct(642_204, 10_258_750),
        "1_to_2y": pct(818_125, 10_258_750),
        "2_to_5y": pct(2_873_230, 10_258_750),
        "over_5y": pct(5_925_191, 10_258_750),
    },
    "related_party_procure_2025_share_of_ex_const_cost_pct": pct(
        935_023,
        raw_p["2025FY"]["income_statement"]["operating_cost"] - raw_p["2025FY"]["notes"]["construction_service_cost_k"],
    ),
    "related_party_procure_2025_share_of_total_cost_pct": pct(935_023, raw_p["2025FY"]["income_statement"]["operating_cost"]),
    "related_party_ap_2025_share_of_total_ap_pct": pct(204_621, raw_p["2025FY"]["balance_sheet"]["accounts_payable"]),
    "nxh_injection_71_4m_share_of_q3_cash_pct": pct(71.40, ver_p["2026Q3"]["scale_yi"]["monetary_funds"] * 100.0),
    "nxh_injection_71_4m_share_of_q3_parent_eq_pct": pct(71.40, raw_p["2026Q3"]["balance_sheet"]["equity_parent"] / 1e6),
    "finance_co_sweep_318_6m_share_of_h1_cash_pct": pct(318.6114, ver_p["2026H1"]["scale_yi"]["monetary_funds"] * 100.0),
    "finance_co_cap_60yi_vs_q3_cash_x": ratio(60.0, ver_p["2026Q3"]["scale_yi"]["monetary_funds"]),
    "shandong_exp_h1_div_on_cost_pct": pct(1.42, 30.1871),
    "shenzhen_exp_cost_est_yi": 11.64,  # 5.03 + 6.61 (notes_excerpt.md)
    "shenzhen_exp_oci_loss_pct": pct(-2.89, 5.03 + 6.61),
}

# ---------------------------------------------------------------------------
# 6. Post-Period H-Share Placement Dilution & Market Valuation / Scenarios
# ---------------------------------------------------------------------------
placement_price_hkd = 13.03
placement_proceeds_hkd_m = 691_735_024.28 / 1e6
placement_proceeds_rmb_m = placement_proceeds_hkd_m * rmb_per_hkd
placement_proceeds_rmb_yi = placement_proceeds_rmb_m / 100.0

equity_2026q3_parent_yuan = raw_p["2026Q3"]["balance_sheet"]["equity_parent"]
bvps_pre_rmb = equity_2026q3_parent_yuan / shares_pre
bvps_post_rmb = (equity_2026q3_parent_yuan + placement_proceeds_rmb_m * 1e6) / shares_post

# Actual combined A+H market cap
mcap_ah_rmb_yi = (shares_a * price_a_rmb + shares_h_pre * price_h_rmb) / 1e8
mcap_ah_post_rmb_yi = (shares_a * price_a_rmb + shares_h_post * price_h_rmb) / 1e8
ah_premium_pct = yoy(price_a_rmb, price_h_rmb)
h_discount_to_a_pct = (1.0 - price_h_rmb / price_a_rmb) * 100.0

# EPS & Implied DPS (60% commitment)
eps_2025fy_pre = (raw_p["2025FY"]["income_statement"]["net_profit_parent"] * 1000) / shares_pre
eps_ttm_rep_pre = (np_ttm_2026q3_yi * 1e8) / shares_pre
eps_ttm_rep_post = (np_ttm_2026q3_yi * 1e8) / shares_post
eps_ttm_kf_pre = kf_2026q3_ttm_yuan / shares_pre
eps_ttm_kf_post = kf_2026q3_ttm_yuan / shares_post

dps_ttm_rep_pre_60 = eps_ttm_rep_pre * 0.60
dps_ttm_rep_post_60 = eps_ttm_rep_post * 0.60
dps_ttm_kf_pre_60 = eps_ttm_kf_pre * 0.60
dps_ttm_kf_post_60 = eps_ttm_kf_post * 0.60

# Placement price 2025-04-11 vs 2026-11-17
disc_2025_pct = ((10.45 - 11.00) / 11.00) * 100.0
disc_2026_sign_pct = ((13.03 - 15.16) / 15.16) * 100.0
disc_2026_5d_pct = ((13.03 - 14.80) / 14.80) * 100.0
disc_2026_curr_pct = ((13.03 - price_h_hkd) / price_h_hkd) * 100.0
placement_pb_q3 = (placement_price_hkd * rmb_per_hkd) / bvps_pre_rmb

placement_and_valuation = {
    "fx": {
        "hkd_per_usd": hkd_per_usd,
        "rmb_per_usd": rmb_per_usd,
        "rmb_per_hkd": r(rmb_per_hkd, 6),
        "hkd_per_rmb": r(hkd_per_rmb, 4),
    },
    "market_pricing": {
        "price_h_hkd": price_h_hkd,
        "price_h_rmb": r(price_h_rmb, 4),
        "price_a_rmb": price_a_rmb,
        "ah_premium_pct": r(ah_premium_pct, 2),
        "h_discount_to_a_pct": r(h_discount_to_a_pct, 2),
        "actual_combined_mcap_rmb_yi": r(mcap_ah_rmb_yi, 2),
        "actual_combined_mcap_post_rmb_yi": r(mcap_ah_post_rmb_yi, 2),
        "cn10y_pct": cn10y_pct,
        "us10y_pct": us10y_pct,
        "h_div_yield_spread_vs_us10y_bps": MARKET["dividend_yield_spread"]["dividend_yield_spread_bps"],
        "h_div_yield_spread_vs_cn10y_bps": r((quote_h["dividend_yield_pct"] - cn10y_pct) * 100.0, 1),
        "a_div_yield_pct": pct(0.66, price_a_rmb),
        "a_div_yield_spread_vs_cn10y_bps": r((0.66 / price_a_rmb * 100.0 - cn10y_pct) * 100.0, 1),
        "h_pe_ttm_reported_calc_x": ratio(price_h_rmb, eps_ttm_rep_pre),
        "h_pe_ttm_kf_pre_x": ratio(price_h_rmb, eps_ttm_kf_pre),
        "h_pe_ttm_kf_post_x": ratio(price_h_rmb, eps_ttm_kf_post),
        "h_pb_q3_pre_x": ratio(price_h_rmb, bvps_pre_rmb),
        "h_pb_q3_post_x": ratio(price_h_rmb, bvps_post_rmb),
        "h_div_yield_2025dps_calc_pct": pct(0.66, price_h_rmb),
    },
    "placement_20261217": {
        "new_h_shares": new_h_shares,
        "shares_pre": shares_pre,
        "shares_post": shares_post,
        "total_share_expansion_pct": pct(new_h_shares, shares_pre),
        "dilution_pct_of_enlarged_total": pct(new_h_shares, shares_post),
        "h_share_expansion_pct": pct(new_h_shares, shares_h_pre),
        "h_dilution_pct_of_enlarged_h": pct(new_h_shares, shares_h_post),
        "price_hkd": placement_price_hkd,
        "proceeds_hkd_m": r(placement_proceeds_hkd_m, 2),
        "proceeds_rmb_m": r(placement_proceeds_rmb_m, 2),
        "discount_vs_signing_pct": r(disc_2026_sign_pct, 2),
        "discount_vs_5d_avg_pct": r(disc_2026_5d_pct, 2),
        "discount_vs_current_pct": r(disc_2026_curr_pct, 2),
        "discount_2025_placement_pct": r(disc_2025_pct, 2),
        "implied_pb_vs_q3_pre_x": r(placement_pb_q3, 2),
        "covers_2027e_capex_pct": pct(placement_proceeds_rmb_yi, capex_2027e_total_yi),
        "covers_2027e_fin_plan_pct": pct(placement_proceeds_rmb_yi, plan_fin_2027e_yi),
        "bvps_pre_rmb": r(bvps_pre_rmb, 4),
        "bvps_post_rmb": r(bvps_post_rmb, 4),
        "bvps_accretion_pct": yoy(bvps_post_rmb, bvps_pre_rmb),
        "eps_ttm_rep_pre_rmb": r(eps_ttm_rep_pre, 4),
        "eps_ttm_rep_post_rmb": r(eps_ttm_rep_post, 4),
        "eps_ttm_kf_pre_rmb": r(eps_ttm_kf_pre, 4),
        "eps_ttm_kf_post_rmb": r(eps_ttm_kf_post, 4),
        "eps_dilution_pct": r((eps_ttm_kf_post - eps_ttm_kf_pre) / eps_ttm_kf_pre * 100.0, 2),
        "dps_60pct_rep_pre_rmb": r(dps_ttm_rep_pre_60, 4),
        "dps_60pct_rep_post_rmb": r(dps_ttm_rep_post_60, 4),
        "dps_60pct_kf_pre_rmb": r(dps_ttm_kf_pre_60, 4),
        "dps_60pct_kf_post_rmb": r(dps_ttm_kf_post_60, 4),
        "yield_at_14_78_kf_post_60pct": pct(dps_ttm_kf_post_60, price_h_rmb),
        "yield_at_14_78_rep_post_60pct": pct(dps_ttm_rep_post_60, price_h_rmb),
    },
    "scenarios_hkd_per_share": {
        "basis_note": f"以擴股後口徑（17.6168億股）之扣非TTM EPS RMB {eps_ttm_kf_post:.4f}、擴股後Q3 BVPS RMB {bvps_post_rmb:.4f}、及扣非60%派息 RMB {dps_ttm_kf_post_60:.4f}換算；匯率 1 HKD = {rmb_per_hkd:.6f} RMB。",
        "bear": {
            "label": "悲觀情景（分流加劇＋美債高企估值向同業回歸）",
            "pe_kf_x": 8.0,
            "price_by_pe_hkd": r((eps_ttm_kf_post * 8.0) * hkd_per_rmb, 2),
            "pb_x": 1.10,
            "price_by_pb_hkd": r((bvps_post_rmb * 1.10) * hkd_per_rmb, 2),
            "target_yield_pct": 7.0,
            "price_by_yield_hkd": r((dps_ttm_kf_post_60 / 0.070) * hkd_per_rmb, 2),
            "upside_vs_current_pe_pct": r((((eps_ttm_kf_post * 8.0) * hkd_per_rmb) / price_h_hkd - 1.0) * 100.0, 1),
        },
        "base": {
            "label": "中性情景（合寧暫續＋高界2027完工後修復＋穩健紅利錨定）",
            "pe_kf_x": 10.5,
            "price_by_pe_hkd": r((eps_ttm_kf_post * 10.5) * hkd_per_rmb, 2),
            "pb_x": 1.40,
            "price_by_pb_hkd": r((bvps_post_rmb * 1.40) * hkd_per_rmb, 2),
            "target_yield_pct": 5.5,
            "price_by_yield_hkd": r((dps_ttm_kf_post_60 / 0.055) * hkd_per_rmb, 2),
            "upside_vs_current_pe_pct": r((((eps_ttm_kf_post * 10.5) * hkd_per_rmb) / price_h_hkd - 1.0) * 100.0, 1),
        },
        "bull": {
            "label": "樂觀情景（改擴建核定延長＋長鑫浮盈兌現＋CN10Y低位重估）",
            "pe_kf_x": 13.0,
            "price_by_pe_hkd": r((eps_ttm_kf_post * 13.0) * hkd_per_rmb, 2),
            "pb_x": 1.75,
            "price_by_pb_hkd": r((bvps_post_rmb * 1.75) * hkd_per_rmb, 2),
            "target_yield_pct": 4.5,
            "price_by_yield_hkd": r((dps_ttm_kf_post_60 / 0.045) * hkd_per_rmb, 2),
            "upside_vs_current_pe_pct": r((((eps_ttm_kf_post * 13.0) * hkd_per_rmb) / price_h_hkd - 1.0) * 100.0, 1),
        },
    },
}

out = {
    "meta": {
        "stock_code": "00995.HK / 600012.SH",
        "company_name": "安徽皖通高速公路股份有限公司",
        "generated_by": "workspace/00995/compute_report_metrics.py",
        "inputs": [
            "workspace/00995/verified_metrics.json",
            "workspace/00995/raw_extracted.json",
            "workspace/00995/market_quotes.json",
        ],
    },
    "ifric12_ex_construction": ifric12,
    "cas_vs_hkfrs_normalization": cas_hkfrs_norm,
    "earnings_quality": earnings_quality,
    "bs_structure_and_leverage": bs_structure,
    "concession_capex_fcf": concession_and_capex,
    "toll_expiry_cliff": toll_expiry_cliff,
    "parent_and_governance": parent_and_governance,
    "placement_and_valuation": placement_and_valuation,
}

out_path = BASE / "report_metrics.json"
out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"[OK] Wrote {out_path} ({len(out_path.read_text(encoding='utf-8'))} bytes)")
print(json.dumps({
    "ex_const_2025_gm_pct": ifric12["2025FY"]["ex_construction_gm_pct"],
    "ex_const_2026h1_gm_pct": ifric12["2026H1"]["ex_construction_gm_pct"],
    "ex_const_2026q3_9m_gm_pct": ifric12["2026Q3_9M"]["ex_construction_gm_pct"],
    "kf_ttm_yi": earnings_quality["non_recurring_and_kf_yi"]["2026Q3_TTM_kf_np"],
    "capex_to_da_2025": concession_and_capex["capex_to_da_x"]["2025FY"],
    "fcf_to_div_2025": concession_and_capex["fcf_to_dividend_x"]["2025FY_fcf_vs_2025_prop_div"],
    "fcf_2027e_stress_yi": concession_and_capex["2027E_stress_test"]["fcf_2027e_stress_yi"],
    "expiring_by_2029_pct": toll_expiry_cliff["cumulative_expiring_by_2029_share_pct"],
    "h_pe_kf_pre": placement_and_valuation["market_pricing"]["h_pe_ttm_kf_pre_x"],
    "h_pe_kf_post": placement_and_valuation["market_pricing"]["h_pe_ttm_kf_post_x"],
    "bear_base_bull_pe_hkd": [
        placement_and_valuation["scenarios_hkd_per_share"]["bear"]["price_by_pe_hkd"],
        placement_and_valuation["scenarios_hkd_per_share"]["base"]["price_by_pe_hkd"],
        placement_and_valuation["scenarios_hkd_per_share"]["bull"]["price_by_pe_hkd"],
    ],
}, ensure_ascii=False, indent=2))
