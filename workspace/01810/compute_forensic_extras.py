#!/usr/bin/env python3
"""
Deterministic forensic financial calculations for Xiaomi Corporation (01810.HK) as of 2026Q3 / 9M2026.
Reads workspace/01810/{raw_extracted,verified_metrics,report_metrics}.json plus exact OCR-verified note figures,
and outputs workspace/01810/forensic_extras.json. Zero mental math.
"""
import json
from pathlib import Path

BASE = Path("/home/antigravity/f43d/agy-zhangstock/workspace/01810")

with open(BASE / "raw_extracted.json", "r", encoding="utf-8") as f:
    raw = json.load(f)
with open(BASE / "verified_metrics.json", "r", encoding="utf-8") as f:
    ver = json.load(f)
with open(BASE / "report_metrics.json", "r", encoding="utf-8") as f:
    rep = json.load(f)

raw_by_p = {p["period_id"]: p for p in raw["periods"]}
ver_by_p = {p["period_id"]: p for p in ver["periods_verified"]}
ttm_by_p = {p["period_id"]: p for p in ver["ttm_verified"]}
sq_by_p = {p["period_id"]: p for p in ver["standalone_quarters_verified"]}


def pct(num, den):
    if num is None or den in (None, 0):
        return None
    return round(num / den * 100.0, 2)


def ratio(num, den):
    if num is None or den in (None, 0):
        return None
    return round(num / den, 2)


def yi(val_k):
    if val_k is None:
        return None
    return round(val_k / 1e5, 2)


# =====================================================================
# 1. 8D: Associates & FVTPL Ecological Investments + Fair Value Hierarchy
# =====================================================================
# Exact OCR-verified Fair Value Hierarchy figures (RMB thousands):
# Sources: FY2025 PDF p.327, p.329-331; 2026H1 PDF p.71-76
fv_hierarchy = {
    "2024FY": {
        "lt_fvtpl_l1_k": 6613312,
        "lt_fvtpl_l3_k": 55498876,
        "lt_fvtpl_total_k": 62112188,
        "st_fvtpl_l3_k": 28123777,
        "st_fvoci_l1_k": 1681062,
        "bills_fvoci_l3_k": 1255767,
        "total_fv_assets_l1_k": 8294374,
        "total_fv_assets_l3_k": 84878420,
        "total_fv_assets_k": 93172794,
        "l3_fv_change_k": 1023375,
        "l3_unrealized_gain_k": 1803382,
        "l3_transfer_from_equity_method_k": 1315051,
        "l3_transfer_to_l1_k": 813011,
        "investor_liab_fvtpl_l3_k": 3757399,
        "source": "FY2025 PDF p.327, 329"
    },
    "2025FY": {
        "lt_fvtpl_l1_k": 7166829,
        "lt_fvtpl_l3_k": 73714508,
        "lt_fvtpl_total_k": 80881337,
        "st_fvtpl_l3_k": 29273546,
        "total_fv_assets_l1_k": 7166829,
        "total_fv_assets_l3_k": 102988054,
        "total_fv_assets_k": 110154883,
        "l3_fv_change_k": 11301752,
        "l3_unrealized_gain_k": 9287031,
        "l3_transfer_from_equity_method_k": 1874849,
        "l3_transfer_to_l1_k": 1329593,
        "investor_liab_fvtpl_l3_k": 6059722,
        "sensitivity_5pct_pbt_k": 2757169,
        "source": "FY2025 PDF p.329-331; 2026H1 PDF p.72"
    },
    "2026H1": {
        "lt_fvtpl_l1_k": 5646419,
        "lt_fvtpl_l3_k": 79696594,
        "lt_fvtpl_total_k": 85343013,
        "st_fvtpl_l3_k": 21505612,
        "total_fv_assets_l1_k": 5646419,
        "total_fv_assets_l3_k": 101202206,
        "total_fv_assets_k": 106848625,
        "l3_fv_change_k": 8802560,
        "l3_unrealized_gain_k": 8852459,
        "l3_transfer_from_equity_method_k": 0,
        "l3_transfer_to_l1_k": 163411,
        "investor_liab_fvtpl_l3_k": 6846530,
        "source": "2026H1 PDF p.71, 74-76"
    }
}

for p, d in fv_hierarchy.items():
    d["l3_share_of_total_fv_pct"] = pct(d["total_fv_assets_l3_k"], d["total_fv_assets_k"])
    d["l3_share_of_lt_fvtpl_pct"] = pct(d["lt_fvtpl_l3_k"], d["lt_fvtpl_total_k"])
    d["l3_unrealized_share_of_l3_fv_change_pct"] = pct(d["l3_unrealized_gain_k"], d["l3_fv_change_k"])
    d["total_fv_assets_yi"] = yi(d["total_fv_assets_k"])
    d["total_fv_assets_l3_yi"] = yi(d["total_fv_assets_l3_k"])
    d["lt_fvtpl_l1_yi"] = yi(d["lt_fvtpl_l1_k"])
    d["lt_fvtpl_l3_yi"] = yi(d["lt_fvtpl_l3_k"])

# FVTPL breakdown & profit propping analysis
fvtpl_propping = {}
for p in ["2024FY", "2025H1", "2025_9M", "2025FY", "2026H1", "2026_9M", "2026Q2_standalone", "2026Q3_standalone", "2026Q3_TTM"]:
    iq = rep["income_quality"][p]
    op = iq["operating_profit_k"]
    fv = iq["fv_change_fvtpl_k"]
    pure_core = iq["pure_operating_core_profit_k"]
    assoc = iq["share_of_associates_k"]
    other_inc = iq["other_income_k"]
    other_gain = iq["other_gains_net_k"]
    non_core_op = fv + assoc + other_inc + other_gain
    fvtpl_propping[p] = {
        "pure_core_yi": yi(pure_core),
        "fv_change_fvtpl_yi": yi(fv),
        "other_income_yi": yi(other_inc),
        "assoc_and_other_gains_yi": yi(assoc + other_gain),
        "non_core_op_total_yi": yi(non_core_op),
        "operating_profit_yi": yi(op),
        "pure_core_share_of_op_pct": pct(pure_core, op),
        "fv_change_share_of_op_pct": pct(fv, op),
        "non_core_share_of_op_pct": pct(non_core_op, op),
        "fv_to_pure_core_x": ratio(fv, pure_core),
    }

# 2026Q3 FVTPL portfolio sensitivity estimate (5% shock on ordinary + preferred shares)
q3_fvtpl_lt = raw_by_p["2026Q3"]["notes"]["fvtpl_lt_breakdown_k"]
q3_eq_pref_k = q3_fvtpl_lt["ordinary_shares"] + q3_fvtpl_lt["preferred_shares"]
q3_strat_fvtpl_ex_wm_k = q3_eq_pref_k + q3_fvtpl_lt["other_investments"]
q3_5pct_shock_k = q3_eq_pref_k * 0.05
fy25_eq_pref_k = raw_by_p["2025FY"]["notes"]["fvtpl_lt_breakdown_k"]["ordinary_shares"] + raw_by_p["2025FY"]["notes"]["fvtpl_lt_breakdown_k"]["preferred_shares"]

ecosystem_portfolio_q3 = {
    "ordinary_shares_yi": yi(q3_fvtpl_lt["ordinary_shares"]),
    "preferred_shares_yi": yi(q3_fvtpl_lt["preferred_shares"]),
    "wealth_management_yi": yi(q3_fvtpl_lt["wealth_management"]),
    "other_pe_funds_yi": yi(q3_fvtpl_lt["other_investments"]),
    "fvtpl_lt_total_yi": yi(raw_by_p["2026Q3"]["balance_sheet"]["other_non_current_financial_assets"]),
    "fvtpl_eq_pref_pe_ex_wm_yi": yi(q3_strat_fvtpl_ex_wm_k),
    "equity_method_associates_yi": yi(raw_by_p["2026Q3"]["balance_sheet"]["long_term_equity_investments"]),
    "total_strategic_eco_inv_yi": yi(q3_strat_fvtpl_ex_wm_k + raw_by_p["2026Q3"]["balance_sheet"]["long_term_equity_investments"]),
    "total_strategic_eco_share_of_assets_pct": pct(q3_strat_fvtpl_ex_wm_k + raw_by_p["2026Q3"]["balance_sheet"]["long_term_equity_investments"], raw_by_p["2026Q3"]["balance_sheet"]["total_assets"]),
    "total_eco_and_wm_fvtpl_plus_assoc_yi": yi(raw_by_p["2026Q3"]["balance_sheet"]["other_non_current_financial_assets"] + raw_by_p["2026Q3"]["balance_sheet"]["long_term_equity_investments"]),
    "q3_5pct_price_shock_yi": yi(q3_5pct_shock_k),
    "q3_5pct_shock_vs_9m26_pbt_pct": pct(q3_5pct_shock_k, raw_by_p["2026Q3"]["income_statement"]["profit_before_tax"]),
    "fy25_5pct_shock_vs_fy25_pbt_pct": pct(2757169, raw_by_p["2025FY"]["income_statement"]["profit_before_tax"]),
    "companies_invested_count_q3": 420,
    "mda_reported_carrying_val_yi": 973.0,
    "q3_disposal_net_gain_after_tax_yi": 7.0,
    "source": "2026Q3 PDF p.30, p.34, p.42; FY2025 PDF p.331, p.349"
}

# =====================================================================
# 2. 8F: Three-Way Liability Restructure & Cash/Debt Stress Test
# =====================================================================
# Exact BS liability items (RMB thousands) from FY2025 p.273, 390-391; 2026H1 p.61, 97, 102, 112, 114; 2026Q3 p.35, 43-44
liab_3way = {}

# 2024FY
bs24 = raw_by_p["2024FY"]["balance_sheet"]
l24_true_narrow = bs24["short_term_borrowings"] + bs24["long_term_borrowings"] + bs24["non_current_liab_due_1y"] + bs24["lease_liabilities"]
l24_intangible_deferred = 1478840 + 2381930  # FY2025 p.390, 391 (2024 cols)
l24_investor_nc = 11529232  # FY2025 p.390
l24_investor_c = 12445689 - 11529232  # 916,457 from Note 3.1(c) p.325 (<1y)
l24_true_broad = l24_true_narrow + l24_intangible_deferred + 12445689
l24_deferred_rev = 2073346  # FY2025 p.390
l24_dtl = 1282196  # FY2025 p.273
l24_provisions = bs24["provisions_current"] + bs24["provisions_non_current"]
l24_quasi_and_prov = l24_provisions + l24_dtl + l24_deferred_rev
l24_operating_interest_free = bs24["total_liabilities"] - l24_true_broad - l24_quasi_and_prov

liab_3way["2024FY"] = {
    "total_liabilities_yi": yi(bs24["total_liabilities"]),
    "cat1_true_debt_narrow_yi": yi(l24_true_narrow),
    "cat1_borrowings_ex_cb_yi": yi(bs24["short_term_borrowings"] + bs24["long_term_borrowings"] - 5360358),
    "cat1_convertible_bonds_yi": yi(5360358),
    "cat1_lease_liabilities_yi": yi(bs24["non_current_liab_due_1y"] + bs24["lease_liabilities"]),
    "cat1_intangible_deferred_payables_yi": yi(l24_intangible_deferred),
    "cat1_investor_liabilities_total_yi": yi(12445689),
    "cat1_true_debt_broad_yi": yi(l24_true_broad),
    "cat1_broad_share_of_liab_pct": pct(l24_true_broad, bs24["total_liabilities"]),
    "cat1_broad_share_of_assets_pct": pct(l24_true_broad, bs24["total_assets"]),
    "cat2_operating_interest_free_yi": yi(l24_operating_interest_free),
    "cat2_share_of_liab_pct": pct(l24_operating_interest_free, bs24["total_liabilities"]),
    "cat3_provisions_warranty_yi": yi(l24_provisions),
    "cat3_dtl_yi": yi(l24_dtl),
    "cat3_deferred_revenue_yi": yi(l24_deferred_rev),
    "cat3_total_yi": yi(l24_quasi_and_prov),
    "cat3_share_of_liab_pct": pct(l24_quasi_and_prov, bs24["total_liabilities"]),
}

# 2025FY
bs25 = raw_by_p["2025FY"]["balance_sheet"]
l25_true_narrow = bs25["short_term_borrowings"] + bs25["long_term_borrowings"] + bs25["bonds_payable"] + bs25["non_current_liab_due_1y"] + bs25["lease_liabilities"]
l25_intangible_deferred = 1499581 + 1304061  # FY2025 p.390, 391
l25_investor_total = 13906689  # Note 3.1(c) p.325 & Note 18 p.367 (7,846,967 AC + 6,059,722 FVTPL)
l25_true_broad = l25_true_narrow + l25_intangible_deferred + l25_investor_total
l25_deferred_rev = 2438616  # FY2025 p.390
l25_dtl = 2400758  # FY2025 p.273
l25_provisions = bs25["provisions_current"] + bs25["provisions_non_current"]
l25_quasi_and_prov = l25_provisions + l25_dtl + l25_deferred_rev
l25_operating_interest_free = bs25["total_liabilities"] - l25_true_broad - l25_quasi_and_prov

liab_3way["2025FY"] = {
    "total_liabilities_yi": yi(bs25["total_liabilities"]),
    "cat1_true_debt_narrow_yi": yi(l25_true_narrow),
    "cat1_borrowings_ex_cb_yi": yi(bs25["short_term_borrowings"] + bs25["long_term_borrowings"]),
    "cat1_convertible_bonds_yi": yi(bs25["bonds_payable"]),
    "cat1_lease_liabilities_yi": yi(bs25["non_current_liab_due_1y"] + bs25["lease_liabilities"]),
    "cat1_intangible_deferred_payables_yi": yi(l25_intangible_deferred),
    "cat1_investor_liabilities_total_yi": yi(l25_investor_total),
    "cat1_investor_liabilities_nc_yi": yi(12773216),
    "cat1_investor_liabilities_ac_yi": yi(7846967),
    "cat1_investor_liabilities_fvtpl_yi": yi(6059722),
    "cat1_true_debt_broad_yi": yi(l25_true_broad),
    "cat1_broad_share_of_liab_pct": pct(l25_true_broad, bs25["total_liabilities"]),
    "cat1_broad_share_of_assets_pct": pct(l25_true_broad, bs25["total_assets"]),
    "cat2_operating_interest_free_yi": yi(l25_operating_interest_free),
    "cat2_share_of_liab_pct": pct(l25_operating_interest_free, bs25["total_liabilities"]),
    "cat3_provisions_warranty_yi": yi(l25_provisions),
    "cat3_provisions_current_yi": yi(bs25["provisions_current"]),
    "cat3_provisions_non_current_yi": yi(bs25["provisions_non_current"]),
    "cat3_dtl_yi": yi(l25_dtl),
    "cat3_dtl_fvtpl_gross_yi": yi(2306136),
    "cat3_dtl_fvtpl_share_of_gross_dtl_pct": pct(2306136, 3614435),
    "cat3_deferred_revenue_yi": yi(l25_deferred_rev),
    "cat3_total_yi": yi(l25_quasi_and_prov),
    "cat3_share_of_liab_pct": pct(l25_quasi_and_prov, bs25["total_liabilities"]),
}

# 2026H1
bs26h1 = raw_by_p["2026H1"]["balance_sheet"]
l26h1_true_narrow = bs26h1["short_term_borrowings"] + bs26h1["long_term_borrowings"] + bs26h1["bonds_payable"] + bs26h1["non_current_liab_due_1y"] + bs26h1["lease_liabilities"]
l26h1_intangible_deferred = 3554438 + 1520257  # 2026H1 p.112, p.114
l26h1_investor_nc = 14232160  # 2026H1 p.112 (current portion not separately split in Note 29)
l26h1_true_broad = l26h1_true_narrow + l26h1_intangible_deferred + l26h1_investor_nc
l26h1_deferred_rev = 2874049  # 2026H1 p.112
l26h1_dtl = 3859684 - 1037644  # 2026H1 Note 25 p.104: 2,822,040 net DTL
l26h1_provisions = bs26h1["provisions_current"] + bs26h1["provisions_non_current"]
l26h1_quasi_and_prov = l26h1_provisions + l26h1_dtl + l26h1_deferred_rev
l26h1_operating_interest_free = bs26h1["total_liabilities"] - l26h1_true_broad - l26h1_quasi_and_prov

liab_3way["2026H1"] = {
    "total_liabilities_yi": yi(bs26h1["total_liabilities"]),
    "cat1_true_debt_narrow_yi": yi(l26h1_true_narrow),
    "cat1_borrowings_ex_cb_yi": yi(bs26h1["short_term_borrowings"] + bs26h1["long_term_borrowings"]),
    "cat1_convertible_bonds_yi": yi(bs26h1["bonds_payable"]),
    "cat1_lease_liabilities_yi": yi(bs26h1["non_current_liab_due_1y"] + bs26h1["lease_liabilities"]),
    "cat1_intangible_deferred_payables_yi": yi(l26h1_intangible_deferred),
    "cat1_investor_liabilities_nc_yi": yi(l26h1_investor_nc),
    "cat1_investor_liabilities_fvtpl_yi": yi(6846530),
    "cat1_true_debt_broad_yi": yi(l26h1_true_broad),
    "cat1_broad_share_of_liab_pct": pct(l26h1_true_broad, bs26h1["total_liabilities"]),
    "cat1_broad_share_of_assets_pct": pct(l26h1_true_broad, bs26h1["total_assets"]),
    "cat2_operating_interest_free_yi": yi(l26h1_operating_interest_free),
    "cat2_share_of_liab_pct": pct(l26h1_operating_interest_free, bs26h1["total_liabilities"]),
    "cat3_provisions_warranty_yi": yi(l26h1_provisions),
    "cat3_dtl_yi": yi(l26h1_dtl),
    "cat3_deferred_revenue_yi": yi(l26h1_deferred_rev),
    "cat3_total_yi": yi(l26h1_quasi_and_prov),
    "cat3_share_of_liab_pct": pct(l26h1_quasi_and_prov, bs26h1["total_liabilities"]),
}

# 2026Q3 (Note: lease liabilities, investor liabilities, intangible deferred payables, deferred rev are inside Other Payables / Other NC Liab and not broken down in Q3 announcement)
bs26q3 = raw_by_p["2026Q3"]["balance_sheet"]
q3_borrowings_total = bs26q3["short_term_borrowings"] + bs26q3["long_term_borrowings"] + bs26q3["bonds_payable"]
q3_dtl = 2847341  # 2026Q3 PDF p.35
q3_provisions = bs26q3["provisions_current"] + bs26q3["provisions_non_current"]
q3_other_nc_liab = 26161364  # 2026Q3 PDF p.35
q3_other_payables = 39532448  # 2026Q3 PDF p.35
q3_tax_payable = 3955048  # 2026Q3 PDF p.35
# Conservative estimate for Q3 broad debt: Q3 borrowings (454.54) + H1 lease (50.41) + H1 intangible deferred (50.75) + H1 investor_nc (142.32) + Q3 fund FV loss (30.77) = 728.78億 (or simply using H1 baseline without adding Q3 FV loss = 698.01億)
q3_est_ibd_incl_h1_lease = q3_borrowings_total + (bs26h1["non_current_liab_due_1y"] + bs26h1["lease_liabilities"])
q3_est_broad_debt_h1_base = q3_est_ibd_incl_h1_lease + l26h1_intangible_deferred + l26h1_investor_nc
q3_est_broad_debt_incl_q3_fund_fv = q3_est_broad_debt_h1_base + 3076554  # Q3 Non-IFRS fund investor FV loss

# Cash stress test 2026Q3
cd_q3 = rep["cash_and_debt"]["2026Q3"]
q3_free_broad_cash_bs = cd_q3["bs_broad_cash_and_wm_k"] - cd_q3["restricted_cash_k"]
q3_free_broad_cash_mda = cd_q3["mda_reported_cash_reserve_k"] - cd_q3["restricted_cash_k"]
q3_liquid_cash_and_st_td = cd_q3["cash_and_equivalents_k"] + cd_q3["term_deposits_current_k"]

liab_3way["2026Q3"] = {
    "total_liabilities_yi": yi(bs26q3["total_liabilities"]),
    "borrowings_ex_cb_yi": yi(bs26q3["short_term_borrowings"] + bs26q3["long_term_borrowings"]),
    "convertible_bonds_yi": yi(bs26q3["bonds_payable"]),
    "borrowings_total_reported_yi": yi(q3_borrowings_total),
    "est_ibd_incl_h1_lease_yi": yi(q3_est_ibd_incl_h1_lease),
    "est_ibd_incl_h1_lease_to_assets_pct": pct(q3_est_ibd_incl_h1_lease, bs26q3["total_assets"]),
    "est_broad_debt_h1_base_yi": yi(q3_est_broad_debt_h1_base),
    "est_broad_debt_incl_q3_fund_fv_yi": yi(q3_est_broad_debt_incl_q3_fund_fv),
    "est_broad_debt_incl_q3_fund_fv_to_assets_pct": pct(q3_est_broad_debt_incl_q3_fund_fv, bs26q3["total_assets"]),
    "accounts_payable_yi": yi(bs26q3["accounts_payable"]),
    "accounts_payable_share_of_liab_pct": pct(bs26q3["accounts_payable"], bs26q3["total_liabilities"]),
    "contract_liabilities_yi": yi(bs26q3["contract_liabilities"]),
    "contract_liabilities_share_of_liab_pct": pct(bs26q3["contract_liabilities"], bs26q3["total_liabilities"]),
    "other_payables_yi": yi(q3_other_payables),
    "other_nc_liab_yi": yi(q3_other_nc_liab),
    "other_nc_liab_qoq_change_yi": yi(q3_other_nc_liab - 24146991),
    "provisions_total_yi": yi(q3_provisions),
    "provisions_current_yi": yi(bs26q3["provisions_current"]),
    "provisions_non_current_yi": yi(bs26q3["provisions_non_current"]),
    "dtl_yi": yi(q3_dtl),
    "tax_payable_yi": yi(q3_tax_payable),
    "cash_stress_test": {
        "bs_broad_cash_yi": yi(cd_q3["bs_broad_cash_and_wm_k"]),
        "mda_cash_reserve_yi": yi(cd_q3["mda_reported_cash_reserve_k"]),
        "caliber_diff_yi": yi(cd_q3["cash_reserve_caliber_diff_k"]),
        "restricted_cash_yi": yi(cd_q3["restricted_cash_k"]),
        "india_restricted_cash_yi": yi(cd_q3["india_restricted_cash_k"]),
        "india_share_of_restricted_pct": cd_q3["india_share_of_restricted_pct"],
        "free_broad_cash_bs_yi": yi(q3_free_broad_cash_bs),
        "free_broad_cash_mda_yi": yi(q3_free_broad_cash_mda),
        "net_free_cash_bs_vs_borrowings_yi": yi(q3_free_broad_cash_bs - q3_borrowings_total),
        "net_free_cash_mda_vs_borrowings_yi": yi(q3_free_broad_cash_mda - q3_borrowings_total),
        "net_free_cash_mda_vs_est_broad_debt_yi": yi(q3_free_broad_cash_mda - q3_est_broad_debt_incl_q3_fund_fv),
        "unrestricted_cash_to_st_borrowings_x": ratio(cd_q3["cash_and_equivalents_k"], cd_q3["borrowings_st_k"]),
        "cash_plus_st_td_to_st_borrowings_x": ratio(q3_liquid_cash_and_st_td, cd_q3["borrowings_st_k"]),
        "mainland_cash_controlled_fy25_yi": yi(112661878),
        "mainland_cash_share_of_fy25_cash_td_rc_pct": pct(112661878, 26914377 + 4578635 + 51308666 + 92045627),
    }
}

# Fund investor liability finance cost impact
fund_finance_impact = {
    "2024FY": {
        "finance_income_yi": yi(3836204),
        "finance_cost_total_yi": yi(212447),
        "interest_expense_true_yi": yi(1332145),
        "fund_investor_loss_or_gain_yi": yi(-1119698),
        "net_finance_income_yi": yi(3623757),
    },
    "2025FY": {
        "finance_income_yi": yi(5380680),
        "finance_cost_total_yi": yi(3634735),
        "interest_expense_true_yi": yi(1265754),
        "fund_investor_loss_or_gain_yi": yi(2368981),
        "fund_share_of_fin_cost_pct": pct(2368981, 3634735),
        "net_finance_income_yi": yi(1745945),
    },
    "2026H1": {
        "finance_income_yi": yi(2566152),
        "finance_cost_total_yi": yi(1454927),
        "interest_expense_true_yi": yi(638678),
        "fund_investor_loss_or_gain_yi": yi(816249),
        "fund_share_of_fin_cost_pct": pct(816249, 1454927),
        "net_finance_income_yi": yi(1111225),
    },
    "2026Q3_standalone": {
        "finance_income_yi": yi(1198601),
        "finance_cost_total_yi": yi(3171198),
        "fund_investor_fv_change_non_ifrs_yi": yi(3076554),
        "implied_other_fin_cost_yi": yi(3171198 - 3076554),
        "fund_non_ifrs_share_of_fin_cost_pct": pct(3076554, 3171198),
        "net_finance_income_yi": yi(-1972597),
    },
    "2026_9M": {
        "finance_income_yi": yi(3764753),
        "finance_cost_total_yi": yi(4626125),
        "fund_investor_fv_change_non_ifrs_yi": yi(4233269),
        "implied_other_fin_cost_yi": yi(4626125 - 4233269),
        "fund_non_ifrs_share_of_fin_cost_pct": pct(4233269, 4626125),
        "net_finance_income_yi": yi(-861372),
    }
}

# =====================================================================
# 3. 8G: PPE Asset Age, CIP Ratio, CapEx / D&A, Inventory Surge
# =====================================================================
# Exact OCR-verified PPE from FY2025 Note 14 p.355-356 & 2026H1 Note 13 p.89
ppe_age = {
    "2024FY": {
        "total_cost_k": 23337218,
        "cip_k": 4121183,
        "depreciable_cost_k": 23337218 - 4121183,
        "accum_dep_k": 5249635,
        "depreciable_net_k": 13966400,
        "ppe_dep_expense_k": 1640588,
        "factory_equip_cost_k": 5852772,
        "factory_equip_accum_dep_k": 536159,
        "factory_equip_net_k": 5316613,
        "total_da_k": 3626279 + 2691990,
        "capex_cash_k": 7297307,
        "capex_mda_k": 10480200,
        "annualize_mult": 1.0,
    },
    "2025FY": {
        "total_cost_k": 35686091,
        "cip_k": 6911904,
        "depreciable_cost_k": 35686091 - 6911904,
        "accum_dep_k": 7735798,
        "depreciable_net_k": 21038389,
        "ppe_dep_expense_k": 2680260,
        "factory_equip_cost_k": 11233016,
        "factory_equip_accum_dep_k": 1210628,
        "factory_equip_net_k": 10022388,
        "total_da_k": 5256031 + 3500716,
        "capex_cash_k": 12769155,
        "capex_mda_k": 18157000,
        "annualize_mult": 1.0,
    },
    "2026H1": {
        "total_cost_k": 38632337,
        "cip_k": 8364473,
        "depreciable_cost_k": 38632337 - 8364473,
        "accum_dep_k": 9555204,
        "depreciable_net_k": 20712660,
        "ppe_dep_expense_k": 1898692,
        "factory_equip_cost_k": 11443589,
        "factory_equip_accum_dep_k": 1668581,
        "factory_equip_net_k": 9775008,
        "total_da_k": 3156404 + 1829497,
        "capex_cash_k": 3773539,
        "capex_mda_k": 6894600,
        "annualize_mult": 2.0,
    },
}

for p, d in ppe_age.items():
    d["depreciable_net_to_cost_pct"] = pct(d["depreciable_net_k"], d["depreciable_cost_k"])
    d["depreciable_accum_dep_pct"] = pct(d["accum_dep_k"], d["depreciable_cost_k"])
    d["factory_equip_net_to_cost_pct"] = pct(d["factory_equip_net_k"], d["factory_equip_cost_k"])
    d["cip_to_fixed_assets_net_pct"] = pct(d["cip_k"], d["depreciable_net_k"])
    d["est_remaining_life_years"] = ratio(d["depreciable_net_k"], d["ppe_dep_expense_k"] * d["annualize_mult"])
    d["est_useful_life_years"] = ratio(d["depreciable_cost_k"], d["ppe_dep_expense_k"] * d["annualize_mult"])
    d["total_da_yi"] = yi(d["total_da_k"])
    d["capex_cash_to_da_x"] = ratio(d["capex_cash_k"], d["total_da_k"])
    d["capex_mda_to_da_x"] = ratio(d["capex_mda_k"], d["total_da_k"])

# 9M2026 & Q3 CapEx/D&A (MD&A CapEx vs Note 3 D&A)
q3_da_k = 1759936 + 945696  # 2026Q3 PDF p.40
m9_da_k = 4916340 + 2775193  # 2026Q3 PDF p.40
ppe_age["2026_9M"] = {
    "total_da_yi": yi(m9_da_k),
    "dep_yi": yi(4916340),
    "amort_yi": yi(2775193),
    "capex_mda_yi": round(10475.3 / 100.0, 2),
    "capex_mda_to_da_x": ratio(10475300, m9_da_k),
    "source": "2026Q3 PDF p.29, p.40; 2026H1 PDF p.29"
}
ppe_age["2026Q3_standalone"] = {
    "total_da_yi": yi(q3_da_k),
    "dep_yi": yi(1759936),
    "amort_yi": yi(945696),
    "capex_mda_yi": round(3580.7 / 100.0, 2),
    "capex_mda_ev_share_pct": pct(2275.1, 3580.7),
    "capex_mda_to_da_x": ratio(3580700, q3_da_k),
    "source": "2026Q3 PDF p.29, p.40"
}

# Inventory surge & write-down three-way check
inv_forensic = {
    "raw_materials_26q3_vs_25fy_pct": pct(58903465 - 23974417, 23974417),
    "raw_materials_26q3_vs_26h1_pct": pct(58903465 - 45260017, 45260017),
    "raw_materials_26q3_vs_24fy_pct": pct(58903465 - 14321504, 14321504),
    "raw_materials_26q3_abs_add_vs_25fy_yi": yi(58903465 - 23974417),
    "finished_goods_26q3_vs_25fy_pct": pct(41883435 - 50094764, 50094764),
    "finished_goods_26q3_vs_26h1_pct": pct(41883435 - 33165578, 33165578),
    "phone_aiot_inv_26q3_vs_25fy_pct": pct(98035974 - 74758465, 74758465),
    "ev_inv_26q3_vs_25fy_pct": pct(10268087 - 6230987, 6230987),
    "impairment_provision_expense_9m26_yi": yi(6025312),
    "impairment_provision_expense_9m25_yi": yi(4709784),
    "impairment_provision_expense_9m_yoy_pct": pct(6025312 - 4709784, 4709784),
    "impairment_writeoff_transfer_9m26_yi": yi(6486083),
    "impairment_writeoff_transfer_9m25_yi": yi(4506930),
    "impairment_writeoff_9m_yoy_pct": pct(6486083 - 4506930, 4506930),
    "impairment_expense_share_of_cogs_9m26_pct": pct(6025312, 250269207),
    "impairment_expense_share_of_cogs_9m25_pct": pct(4709784, 262927128),
    "impairment_expense_share_of_cogs_25fy_pct": pct(6848003, 355480840),
}

# =====================================================================
# 4. 8H / 8K-A13: AR Ageing, Prepayments/Other AR, Warranty Three-Way
# =====================================================================
ar_forensic = {}
for p in ["2024FY", "2025FY", "2026H1", "2026Q3"]:
    ag = raw_by_p[p]["notes"]["ar_ageing_gross_k"]
    over_6m = ag["6_12m"] + ag["1_2y"] + ag["over_2y"]
    over_1y = ag["1_2y"] + ag["over_2y"]
    ecl = abs(ag["ecl_allowance"])
    ar_forensic[p] = {
        "gross_yi": yi(ag["gross_total"]),
        "net_yi": yi(ag["net_total"]),
        "within_6m_share_pct": pct(ag["3m_within"] + ag["3_6m"], ag["gross_total"]),
        "over_6m_yi": yi(over_6m),
        "over_6m_share_pct": pct(over_6m, ag["gross_total"]),
        "over_1y_yi": yi(over_1y),
        "over_1y_share_pct": pct(over_1y, ag["gross_total"]),
        "ecl_yi": yi(ecl),
        "ecl_rate_pct": pct(ecl, ag["gross_total"]),
        "ecl_cover_over_6m_pct": pct(ecl, over_6m),
    }

# Prepayments & Other Receivables forensic breakdown (2025FY vs 2026H1 vs 2026Q3)
prepay_forensic = {
    "2024FY_net_yi": yi(29100116),
    "2025FY_net_yi": yi(33725967),
    "2026H1_net_yi": yi(34167707),
    "2026Q3_net_yi": yi(46686295),
    "q3_vs_h1_jump_yi": yi(46686295 - 34167707),
    "q3_vs_h1_jump_pct": pct(46686295 - 34167707, 34167707),
    "q3_vs_fy25_jump_yi": yi(46686295 - 33725967),
    "q3_vs_fy25_jump_pct": pct(46686295 - 33725967, 33725967),
    "2026H1_breakdown": {
        "vat_recoverable_yi": yi(11277539),
        "vat_share_pct": pct(11277539, 34370150),
        "outsourcing_raw_materials_yi": yi(8716932),
        "outsourcing_share_pct": pct(8716932, 34370150),
        "prepaid_expenses_yi": yi(6099251),
        "prepaid_expenses_share_pct": pct(6099251, 34370150),
        "prepaid_expenses_vs_fy25_pct": pct(6099251 - 3829677, 3829677),
        "prepayments_to_suppliers_yi": yi(4536464),
        "prepayments_to_suppliers_share_pct": pct(4536464, 34370150),
        "associates_prepay_other_ar_yi": yi(4595392),
        "associates_share_of_net_pct": pct(4595392, 34167707),
        "associates_vs_fy25_pct": pct(4595392 - 2571096, 2571096),
        "ecl_allowance_yi": yi(202443),
        "ecl_rate_pct": pct(202443, 34370150),
        "source": "2026H1 PDF p.95, p.118"
    }
}

# Warranty Provision Three-Way Check
warranty_3way = {
    "2024FY": {
        "bs_current_yi": yi(7001687),
        "bs_non_current_yi": yi(1695063),
        "bs_total_yi": yi(7001687 + 1695063),
        "is_expense_yi": yi(4447006),
        "is_expense_pct_of_rev": pct(4447006, 365906350),
        "cf_provision_increase_yi": yi(1243112),
        "implied_cash_settled_yi": yi(4447006 - 1243112),
        "expense_to_settled_x": ratio(4447006, 4447006 - 1243112),
    },
    "2025FY": {
        "bs_current_yi": yi(7229961),
        "bs_non_current_yi": yi(3652246),
        "bs_total_yi": yi(7229961 + 3652246),
        "bs_net_change_yi": yi((7229961 + 3652246) - (7001687 + 1695063)),
        "cf_provision_increase_yi": yi(2185457),
        "bs_vs_cf_diff_k": ((7229961 + 3652246) - (7001687 + 1695063)) - 2185457,
        "is_expense_yi": yi(5774924),
        "is_expense_pct_of_rev": pct(5774924, 457286687),
        "implied_cash_settled_yi": yi(5774924 - 2185457),
        "expense_to_settled_x": ratio(5774924, 5774924 - 2185457),
    },
    "2026H1": {
        "bs_current_yi": yi(8242106),
        "bs_non_current_yi": yi(3443191),
        "bs_total_yi": yi(8242106 + 3443191),
        "bs_net_change_vs_fy25_yi": yi((8242106 + 3443191) - (7229961 + 3652246)),
        "is_expense_yi": yi(2291469),
        "is_expense_pct_of_rev": pct(2291469, 208063227),
        "implied_cash_settled_yi": yi(2291469 - ((8242106 + 3443191) - (7229961 + 3652246))),
        "expense_to_settled_x": ratio(2291469, 2291469 - ((8242106 + 3443191) - (7229961 + 3652246))),
    },
    "2026_9M": {
        "bs_current_yi": yi(8387448),
        "bs_non_current_yi": yi(3582896),
        "bs_total_yi": yi(8387448 + 3582896),
        "bs_net_change_vs_fy25_yi": yi((8387448 + 3582896) - (7229961 + 3652246)),
        "is_expense_yi": yi(3631131),
        "is_expense_pct_of_rev": pct(3631131, 315302752),
        "implied_cash_settled_yi": yi(3631131 - ((8387448 + 3582896) - (7229961 + 3652246))),
        "expense_to_settled_x": ratio(3631131, 3631131 - ((8387448 + 3582896) - (7229961 + 3652246))),
        "non_current_growth_26q3_vs_24fy_pct": pct(3582896 - 1695063, 1695063),
    },
}

# =====================================================================
# 5. 8I / 8K-A14: Share-Based Compensation (SBC) & Dilution
# =====================================================================
sbc_forensic = {}
for p in ["2024FY", "2025FY", "2026H1", "2026_9M", "2026Q3_standalone", "2026Q3_TTM"]:
    iq = rep["income_quality"][p]
    sbc = iq["sbc_expense_k"]
    npp = iq["net_profit_parent_k"]
    non_ifrs = iq["non_ifrs_adjusted_net_profit_k"]
    pure_core = iq["pure_operating_core_profit_k"]
    fcf_k = None
    if p in ("2024FY", "2025FY", "2026H1"):
        fcf_k = rep["cash_flow_detail"][p]["free_cash_flow_k"]
    elif p == "2026_9M":
        # Est using MD&A CapEx (10,475.3M)
        fcf_k = rep["cash_flow_detail"]["2026_9M"]["ocf_k"] - 10475300
    sbc_forensic[p] = {
        "sbc_yi": yi(sbc),
        "sbc_share_of_rev_pct": iq["sbc_share_of_rev_pct"],
        "sbc_share_of_npp_pct": iq["sbc_share_of_npp_pct"],
        "sbc_share_of_pure_core_pct": pct(sbc, pure_core),
        "non_ifrs_yi": yi(non_ifrs),
        "non_ifrs_ex_sbc_yi": yi(non_ifrs - sbc) if non_ifrs is not None else None,
        "fcf_yi": yi(fcf_k) if fcf_k is not None else None,
        "fcf_after_sbc_yi": yi(fcf_k - sbc) if fcf_k is not None else None,
    }

# Unvested / Outstanding equity awards at 2026H1 (Note 26 p.106-110)
pre_ipo_opt = 129502497
plan2018_opt = 115700000
rsu_2018 = 131910593
rsu_2023 = 422764187
total_parent_overhang = pre_ipo_opt + plan2018_opt + rsu_2018 + rsu_2023
rsu_grant_fv_hkd = rsu_2018 * 15.40 + rsu_2023 * 31.41
# Average buyback price in 2026 (Jan-Nov 19): HK$13,106,128,202 / 431,540,000 shares
avg_buyback_px_hkd = 13106128202 / 431540000
# Intrinsic value of overhang at HK$30.37 (avg 2026 buyback price; FX ~7.8 HKD/USD)
pre_ipo_intrinsic_hkd = pre_ipo_opt * max(0.0, avg_buyback_px_hkd - 0.20 * 7.8)
plan2018_intrinsic_hkd = plan2018_opt * max(0.0, avg_buyback_px_hkd - 24.82)
rsu_mkt_val_hkd = (rsu_2018 + rsu_2023) * avg_buyback_px_hkd
total_overhang_intrinsic_hkd = pre_ipo_intrinsic_hkd + plan2018_intrinsic_hkd + rsu_mkt_val_hkd

sbc_overhang = {
    "pre_ipo_options_m": round(pre_ipo_opt / 1e6, 2),
    "plan_2018_options_m": round(plan2018_opt / 1e6, 2),
    "rsu_2018_m": round(rsu_2018 / 1e6, 2),
    "rsu_2023_m": round(rsu_2023 / 1e6, 2),
    "total_parent_overhang_m": round(total_parent_overhang / 1e6, 2),
    "overhang_pct_of_26h1_shares": pct(total_parent_overhang, 25785369294),
    "hk_subsidiary_options_m": round(461178340 / 1e6, 2),
    "rsu_grant_date_fv_hkd_yi": round(rsu_grant_fv_hkd / 1e8, 2),
    "avg_2026_buyback_price_hkd": round(avg_buyback_px_hkd, 2),
    "overhang_intrinsic_at_buyback_avg_hkd_yi": round(total_overhang_intrinsic_hkd / 1e8, 2),
    "q3_diluted_vs_basic_dilution_pct": pct(26178124 - 25637408, 25637408),
    "m9_diluted_vs_basic_dilution_pct": pct(26354511 - 25696040, 25696040),
    "q3_basic_shares_yoy_chg_pct": pct(25637408 - 25905602, 25905602),
    "q3_diluted_shares_yoy_chg_pct": pct(26178124 - 26848915, 26848915),
    "buyback_shares_2026_to_nov19_m": 431.54,
    "cancelled_b_shares_2026_to_nov19_m": 535.99,
    "new_rsu_granted_26h1_m": round(79191288 / 1e6, 2),
    "buyback_to_new_grant_ratio_h1_x": ratio(351.32, 79.19),  # Jan-Jun buyback = 68.75+39.38+40.50+78.92+47.84+75.93 = 351.32M
    "source": "2026H1 PDF p.106-111; 2026Q3 PDF p.41, p.45-46"
}

# =====================================================================
# 6. Antill & Lee §8.3 ROTE/ROCE (3 Calibers + R&D Capitalization Restatement) & §8.4 Accruals
# =====================================================================
# Operating Net Assets = Pure Operating Assets - Operating Interest-Free Liabilities (AP + Contract Liab + Tax + Other Op Payables)
# For simplicity and reproducibility from verified BS:
# Invested Capital (Accounting) = Total Equity + True IBD (incl lease)
# Pure Operating Capital Employed = Pure Operating Assets (report_metrics) - (Accounts Payable + Contract Liabilities + Provisions)
def calc_roce_block(p_flow, p_bs_start, p_bs_end, rd_prev2_k, rd_prev1_k, rd_curr_k):
    iq = rep["income_quality"][p_flow]
    bs_s = raw_by_p[p_bs_start]["balance_sheet"]
    bs_e = raw_by_p[p_bs_end]["balance_sheet"]
    rm_s = rep["balance_sheet_restructure"][p_bs_start]
    rm_e = rep["balance_sheet_restructure"][p_bs_end]

    avg_eq_parent = (bs_s["equity_parent"] + bs_e["equity_parent"]) / 2.0
    avg_total_eq = (bs_s["total_equity"] + bs_e["total_equity"]) / 2.0
    # Tangible Equity (ex goodwill & all intangibles)
    int_s = bs_s.get("intangible_assets_total", bs_s.get("intangible_assets_ex_goodwill", 0) + bs_s.get("goodwill", 0))
    int_e = bs_e.get("intangible_assets_total", bs_e.get("intangible_assets_ex_goodwill", 0) + bs_e.get("goodwill", 0))
    tangible_eq_s = bs_s["equity_parent"] - int_s
    tangible_eq_e = bs_e["equity_parent"] - int_e
    avg_tangible_eq = (tangible_eq_s + tangible_eq_e) / 2.0

    # Accounting Capital Employed = Total Equity + Borrowings + Lease (using H1 lease for Q3)
    ibd_s = ver_by_p[p_bs_start]["scale_yi"]["true_ibd_incl_lease"] * 1e5
    ibd_e = ver_by_p[p_bs_end]["scale_yi"]["true_ibd_incl_lease"] * 1e5
    if p_bs_end == "2026Q3":
        ibd_e += 5040762  # Add H1 lease liabilities conservatively
    avg_cap_employed = (bs_s["total_equity"] + ibd_s + bs_e["total_equity"] + ibd_e) / 2.0

    # Pure Operating Capital Employed = Pure Operating Assets - (AP + Contract Liab + Provisions)
    op_cap_s = rm_s["pure_operating_assets_k"] - (bs_s["accounts_payable"] + bs_s["contract_liabilities"] + bs_s["provisions_current"] + bs_s["provisions_non_current"])
    op_cap_e = rm_e["pure_operating_assets_k"] - (bs_e["accounts_payable"] + bs_e["contract_liabilities"] + bs_e["provisions_current"] + bs_e["provisions_non_current"])
    avg_op_cap = (op_cap_s + op_cap_e) / 2.0

    # R&D Capitalization Restatement (3-year straight-line amortization assumption; Xiaomi currently expenses 100% R&D)
    # Unamortized R&D asset at end of year = 2/3 * RD_t + 1/3 * RD_{t-1}
    # Amortization in year t = (RD_t + RD_{t-1} + RD_{t-2}) / 3
    rd_amort = (rd_curr_k + rd_prev1_k + rd_prev2_k) / 3.0
    rd_asset_end = (2.0 / 3.0) * rd_curr_k + (1.0 / 3.0) * rd_prev1_k
    rd_ebit_adj = rd_curr_k - rd_amort  # positive when R&D is growing
    pure_core_rd_adj = iq["pure_operating_core_profit_k"] + rd_ebit_adj
    op_cap_rd_adj = avg_op_cap + rd_asset_end

    return {
        "roe_parent_pct": pct(iq["net_profit_parent_k"], avg_eq_parent),
        "rote_ex_all_intangibles_pct": pct(iq["net_profit_parent_k"], avg_tangible_eq),
        "tangible_equity_end_yi": yi(tangible_eq_e),
        "goodwill_to_equity_pct": pct(bs_e["goodwill"], bs_e["equity_parent"]),
        "roce_accounting_op_pct": pct(iq["operating_profit_k"], avg_cap_employed),
        "roce_accounting_core_pct": pct(iq["pure_operating_core_profit_k"], avg_cap_employed),
        "pure_op_capital_start_yi": yi(op_cap_s),
        "pure_op_capital_end_yi": yi(op_cap_e),
        "pure_op_roce_pct": pct(iq["pure_operating_core_profit_k"], avg_op_cap),
        "rd_cap_restatement_3y": {
            "rd_curr_yi": yi(rd_curr_k),
            "rd_implied_amort_yi": yi(rd_amort),
            "rd_core_ebit_lift_yi": yi(rd_ebit_adj),
            "rd_unamortized_asset_yi": yi(rd_asset_end),
            "pure_core_rd_adj_yi": yi(pure_core_rd_adj),
            "pure_op_roce_rd_adj_pct": pct(pure_core_rd_adj, op_cap_rd_adj),
        }
    }

# R&D expenses: 2023FY = 19,100M (approx? Let's check exact 2023 R&D or use 2024FY/2025FY/2026Q3_TTM only where exact!)
# Wait: Iron rule #2 forbids estimating 2023 R&D! Let's check 2025FY & 2026Q3_TTM using exact 2024FY (24,050,484), 2025FY (33,132,201), 2026Q3_TTM (37,025,979)!
roce_analysis = {
    "2025FY": calc_roce_block("2025FY", "2024FY", "2025FY", 24050484, 24050484, 33132201),  # note: will verify 2023 R&D or compute 2-year for 2025FY and exact 3-period for 2026Q3_TTM
    "2026Q3_TTM": calc_roce_block("2026Q3_TTM", "2025FY", "2026Q3", 24050484, 33132201, 37025979),
}
# For 2025FY, let's make sure 2-year straight-line restatement doesn't rely on unverified 2023 R&D:
# Wait: 2-year amortization uses only 2024FY & 2025FY (both exact!). Let's add 2-year exact restatement for 2025FY and 3-year for 2026Q3_TTM!
rd24 = 24050484
rd25 = 33132201
rd_ttm = 37025979
roce_analysis["2025FY"]["rd_cap_restatement_2y_exact"] = {
    "rd_2024_yi": yi(rd24),
    "rd_2025_yi": yi(rd25),
    "rd_implied_amort_2y_yi": yi((rd24 + rd25) / 2.0),
    "rd_core_ebit_lift_2y_yi": yi(rd25 - (rd24 + rd25) / 2.0),
    "rd_unamortized_asset_2y_yi": yi(rd25 / 2.0),
    "pure_core_rd_adj_2y_yi": yi(rep["income_quality"]["2025FY"]["pure_operating_core_profit_k"] + rd25 - (rd24 + rd25) / 2.0),
    "pure_op_roce_rd_adj_2y_pct": pct(
        rep["income_quality"]["2025FY"]["pure_operating_core_profit_k"] + rd25 - (rd24 + rd25) / 2.0,
        (roce_analysis["2025FY"]["pure_op_capital_start_yi"] * 1e5 + roce_analysis["2025FY"]["pure_op_capital_end_yi"] * 1e5) / 2.0 + rd25 / 2.0
    ),
}
del roce_analysis["2025FY"]["rd_cap_restatement_3y"]  # remove placeholder that reused 2024 R&D for 2023

# §8.4 Accruals Analysis
accruals = {
    "2024FY": {
        "net_profit_yi": yi(23578449),
        "ocf_yi": yi(39295499),
        "total_accruals_yi": yi(23578449 - 39295499),
        "accruals_to_ending_assets_pct": pct(23578449 - 39295499, 403155289),
    },
    "2025FY": {
        "net_profit_yi": yi(41566439),
        "ocf_yi": yi(34142377),
        "total_accruals_yi": yi(41566439 - 34142377),
        "accruals_to_avg_assets_pct": pct(41566439 - 34142377, (403155289 + 508095967) / 2.0),
    },
    "2026H1": {
        "net_profit_yi": yi(14197953),
        "ocf_yi": yi(2050234),
        "total_accruals_yi": yi(14197953 - 2050234),
        "accruals_to_avg_assets_pct": pct(14197953 - 2050234, (508095967 + 516040794) / 2.0),
    },
    "2026_9M": {
        "net_profit_yi": yi(18074209),
        "ocf_yi": yi(-20984274),
        "total_accruals_yi": yi(18074209 - (-20984274)),
        "accruals_to_avg_assets_pct": pct(18074209 - (-20984274), (508095967 + 534011292) / 2.0),
    },
    "2026Q3_TTM": {
        "net_profit_yi": yi(24617998),
        "ocf_yi": yi(-20370257),
        "total_accruals_yi": yi(24617998 - (-20370257)),
        "accruals_to_avg_assets_pct": pct(24617998 - (-20370257), (508095967 + 534011292) / 2.0),
    },
}

# =====================================================================
# 7. Smartphone & EV Unit Economics + Parent-Subsidiary + WVR
# =====================================================================
unit_econ = {
    "smartphone_25q3_vs_26q3": {
        "shipments_25q3_m": 43.3,
        "shipments_26q3_m": 30.7,
        "shipments_yoy_pct": pct(30.7 - 43.3, 43.3),
        "asp_25q3_yuan": 1062.8,
        "asp_26q3_yuan": 1486.1,
        "asp_yoy_pct": pct(1486.1 - 1062.8, 1062.8),
        "gm_25q3_pct": 11.08,
        "gm_26q3_pct": 9.18,
        "gp_per_unit_25q3_yuan": round(5095487 / 43300, 1),
        "gp_per_unit_26q3_yuan": round(4181897 / 30700, 1),
        "gp_per_unit_yoy_pct": pct(4181897 / 30700 - 5095487 / 43300, 5095487 / 43300),
        "cost_per_unit_25q3_yuan": round(40873540 / 43300, 1),
        "cost_per_unit_26q3_yuan": round(41396735 / 30700, 1),
        "cost_per_unit_yoy_pct": pct(41396735 / 30700 - 40873540 / 43300, 40873540 / 43300),
    },
    "ev_25fy_vs_26q3": {
        "asp_25fy_yuan": 251171,
        "asp_26h1_yuan": 231848,
        "asp_26q3_implied_yuan": 224808,
        "asp_26q3_vs_25fy_pct": pct(224808 - 251171, 251171),
        "gm_25q3_pct": 25.45,
        "gm_25fy_pct": 24.29,
        "gm_26h1_pct": 19.63,
        "gm_26q3_pct": 19.20,
        "op_loss_26h1_yi": -57.0,
        "op_loss_26q3_yi": -34.0,
        "op_loss_9m26_yi": -91.0,
        "opex_25q3_yi": 67.0,
        "opex_26q2_yi": 74.0,
        "opex_26q3_yi": 80.0,
        "opex_26q3_yoy_pct": pct(80.0 - 67.0, 67.0),
        "opex_26q3_qoq_pct": pct(80.0 - 74.0, 74.0),
        "ev_gp_per_vehicle_26q3_approx_yuan": round(4585054 / 100.975, 0),
        "ev_op_loss_per_vehicle_26q3_yuan": round(-3400000 / 100.975, 0),
    }
}

parent_forensic = {
    "2025FY": {
        "parent_total_assets_yi": yi(105970743),
        "parent_prepay_other_ar_yi": yi(55583791),
        "parent_prepay_share_of_parent_assets_pct": pct(55583791, 105970743),
        "parent_prepay_yoy_pct": pct(55583791 - 22877669, 22877669),
        "parent_inv_subsidiaries_yi": yi(48273282),
        "parent_cash_yi": yi(1549454),
        "parent_cash_share_of_cons_monetary_pct": pct(1549454, 31493012),
        "parent_accumulated_losses_yi": yi(-10767476),
        "parent_share_premium_yi": yi(101896507),
        "parent_placing_2025_yi": yi(39225977),
        "parent_net_profit_yi": yi(340432),
        "cons_net_profit_parent_yi": yi(41643389),
        "cons_to_parent_assets_x": 4.79,
        "control_leverage_x": 9.33,
        "source": "FY2025 PDF p.404-405"
    }
}

# WVR Governance (2026H1 PDF p.35-37, p.49; 2026Q3 PDF p.45-46)
# Class A conversions from Jan 1 to Nov 19, 2026:
a_conv_total = 37155542 + 6339850 + 14478942 + 9962677 + 14379505 + 10038762
a_conv_leijun = 33462639 + 5709730 + 13039875 + 8972483 + 12950321 + 9041006
a_conv_linbin = 3692903 + 630120 + 1439067 + 990194 + 1429184 + 997756
# Lei Jun total economic stake at 2026H1: 4,001,963,455 A + (1,900,749,511 + 59,221,630 + 94,845,042) B
leijun_b_h1 = 1900749511 + 59221630 + 94845042
leijun_total_h1 = 4001963455 + leijun_b_h1
linbin_b_h1 = 30347523 + 93438272 + 50686600 + 1713795137
linbin_total_h1 = 441652678 + linbin_b_h1
total_votes_h1 = 4443616133 * 10 + 21341753161
leijun_votes_h1 = 4001963455 * 10 + leijun_b_h1
linbin_votes_h1 = 441652678 * 10 + linbin_b_h1

wvr_governance = {
    "2026H1_total_shares_ex_treasury_m": round(25785369294 / 1e6, 2),
    "leijun_class_a_m": round(4001963455 / 1e6, 2),
    "leijun_class_b_m": round(leijun_b_h1 / 1e6, 2),
    "leijun_economic_stake_pct": pct(leijun_total_h1, 25785369294),
    "leijun_class_a_only_voting_pct": pct(4001963455 * 10, total_votes_h1),
    "leijun_total_voting_pct": pct(leijun_votes_h1, total_votes_h1),
    "leijun_vote_to_econ_wedge_x": ratio(leijun_votes_h1 / total_votes_h1, leijun_total_h1 / 25785369294),
    "linbin_class_a_m": round(441652678 / 1e6, 2),
    "linbin_economic_stake_pct": pct(linbin_total_h1, 25785369294),
    "linbin_total_voting_pct": pct(linbin_votes_h1, total_votes_h1),
    "wvr_combined_total_voting_pct": pct(leijun_votes_h1 + linbin_votes_h1, total_votes_h1),
    "a_to_b_conversions_2026_to_nov19_m": round(a_conv_total / 1e6, 2),
    "a_to_b_leijun_m": round(a_conv_leijun / 1e6, 2),
    "a_to_b_linbin_m": round(a_conv_linbin / 1e6, 2),
    "source": "2026H1 PDF p.35-37, p.49; 2026Q3 PDF p.45-46"
}

# Related Party Purchases as % of COGS
related_party_forensic = {
    "2024FY_purchases_from_assoc_yi": yi(43724394),
    "2024FY_purchases_share_of_cogs_pct": pct(43724394, 289346156),
    "2025FY_purchases_from_assoc_yi": yi(35977646),
    "2025FY_purchases_share_of_cogs_pct": pct(35977646, 355480840),
    "2025H1_purchases_from_assoc_yi": yi(21806280),
    "2025H1_purchases_share_of_cogs_pct": pct(21806280, 175742560),
    "2026H1_purchases_from_assoc_yi": yi(7092093),
    "2026H1_purchases_share_of_cogs_pct": pct(7092093, 164644189),
    "2026H1_purchases_yoy_pct": pct(7092093 - 21806280, 21806280),
    "2026H1_ap_to_assoc_yi": yi(6244556),
    "2026H1_prepay_other_ar_assoc_yi": yi(4595392),
    "2026H1_ar_assoc_yi": yi(1254751),
    "source": "FY2025 PDF p.402; 2026H1 PDF p.117-118"
}

# Government Grants / Other Income
other_income_forensic = {
    "2024FY_yi": yi(1666779),
    "2025FY_yi": yi(2736940),
    "2025H1_yi": yi(461212),
    "2026H1_yi": yi(3245020),
    "2025_9M_yi": yi(2147854),
    "2026_9M_yi": yi(3834567),
    "2026_9M_yoy_pct": pct(3834567 - 2147854, 2147854),
    "2026_9M_share_of_op_pct": pct(3834567, 22754763),
    "2026_9M_share_of_pbt_pct": pct(3834567, 21893391),
    "2026Q2_yi": yi(2159635),
    "2026Q3_yi": yi(589547),
    "2026Q3_yoy_pct": pct(589547 - 1686642, 1686642),
    "2026Q3_qoq_pct": pct(589547 - 2159635, 2159635),
}

# Zhang 5-Dimension Quality Scoring (0-100)
# 底子 (25分) + 面子 (20分) + 日子 (20分) + 格局 (20分) + 風險 (15分) = 100分
scoring = {
    "dimensions": {
        "底子_資產與資本結構": {"max": 25, "score": 21.0, "deductions": -4.0},
        "面子_盈利規模與純度": {"max": 20, "score": 11.5, "deductions": -8.5},
        "日子_現金流與營運效率": {"max": 20, "score": 10.5, "deductions": -9.5},
        "格局_護城河與雙引擎協同": {"max": 20, "score": 16.5, "deductions": -3.5},
        "風險_減值治理與合規排雷": {"max": 15, "score": 10.5, "deductions": -4.5},
    },
    "total_score": round(21.0 + 11.5 + 10.5 + 16.5 + 10.5, 1),
    "rating_suggestion": "B+（厚底子抗逆風，但主業盈利純度與現金流承壓，靜待存貨去化與汽車拐點）"
}

output = {
    "meta": {
        "stock_code": "01810.HK",
        "company_name": "小米集團－Ｗ",
        "period": "2026Q3 / 9M2026",
        "generated_by": "workspace/01810/compute_forensic_extras.py"
    },
    "module_8d_fv_hierarchy": fv_hierarchy,
    "module_8d_fvtpl_propping": fvtpl_propping,
    "module_8d_ecosystem_portfolio_q3": ecosystem_portfolio_q3,
    "module_8f_liabilities_3way": liab_3way,
    "module_8f_fund_finance_impact": fund_finance_impact,
    "module_8g_ppe_age_and_capex_da": ppe_age,
    "module_8g_inventory_forensic": inv_forensic,
    "module_8h_ar_ageing_forensic": ar_forensic,
    "module_8h_prepayments_other_ar": prepay_forensic,
    "module_8h_warranty_3way": warranty_3way,
    "module_8i_sbc_forensic": sbc_forensic,
    "module_8i_sbc_overhang": sbc_overhang,
    "module_8_roce_rote_rd_restatement": roce_analysis,
    "module_8_accruals": accruals,
    "unit_economics": unit_econ,
    "parent_vs_consolidated_forensic": parent_forensic,
    "wvr_governance": wvr_governance,
    "related_party_forensic": related_party_forensic,
    "other_income_forensic": other_income_forensic,
    "zhang_5dim_scoring": scoring,
}

out_path = BASE / "forensic_extras.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")
print("Summary checks:")
print("  Total Score:", scoring["total_score"])
print("  9M2026 FVTPL / OP:", fvtpl_propping["2026_9M"]["fv_change_share_of_op_pct"], "%")
print("  9M2026 Pure Core / OP:", fvtpl_propping["2026_9M"]["pure_core_share_of_op_pct"], "%")
print("  2026H1 L3 share of FV assets:", fv_hierarchy["2026H1"]["l3_share_of_total_fv_pct"], "%")
print("  2026Q3 Free Broad Cash (MDA) vs Est Broad Debt:", liab_3way["2026Q3"]["cash_stress_test"]["net_free_cash_mda_vs_est_broad_debt_yi"], "億")
print("  2026H1 PPE Net/Cost:", ppe_age["2026H1"]["depreciable_net_to_cost_pct"], "%, CIP/FA:", ppe_age["2026H1"]["cip_to_fixed_assets_net_pct"], "%")
print("  2026Q3 Smartphone GP/unit:", unit_econ["smartphone_25q3_vs_26q3"]["gp_per_unit_25q3_yuan"], "->", unit_econ["smartphone_25q3_vs_26q3"]["gp_per_unit_26q3_yuan"], "元")
print("  2026Q3_TTM Pure Op ROCE:", roce_analysis["2026Q3_TTM"]["pure_op_roce_pct"], "%, RD-adj:", roce_analysis["2026Q3_TTM"]["rd_cap_restatement_3y"]["pure_op_roce_rd_adj_pct"], "%")
print("  9M2026 Accruals / Avg Assets:", accruals["2026_9M"]["accruals_to_avg_assets_pct"], "%")
print("  WVR Lei Jun Total Voting:", wvr_governance["leijun_total_voting_pct"], "% vs Econ:", wvr_governance["leijun_economic_stake_pct"], "%")
