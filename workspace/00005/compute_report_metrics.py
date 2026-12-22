#!/usr/bin/env python3
"""Deterministic banking & forensic metrics for HSBC Holdings plc (00005.HK).
Reads workspace/00005/raw_extracted.json & verified_metrics.json, writes workspace/00005/report_metrics.json.
"""
import json
from pathlib import Path

raw = json.loads(Path("workspace/00005/raw_extracted.json").read_text(encoding="utf-8"))
vm = json.loads(Path("workspace/00005/verified_metrics.json").read_text(encoding="utf-8"))

by_p = {p["period_id"]: p for p in raw["periods"]}

def pct(num, den):
    return round(num / den * 100.0, 2) if den else None

def ratio(num, den):
    return round(num / den, 2) if den else None

# 1. TTM & Standalone Q calculations (USD millions)
p25fy = by_p["2025FY"]
p25_9m = by_p["2025Q3"]
p26_9m = by_p["2026Q3"]
p26_h1 = by_p["2026H1"]
p25_h1 = by_p["2025H1"]
p24fy = by_p["2024FY"]

ttm_rev_m = p25fy["income_statement"]["revenue"] - p25_9m["income_statement"]["revenue"] + p26_9m["income_statement"]["revenue"]
ttm_nii_m = p25fy["income_statement"]["net_interest_income"] - p25_9m["income_statement"]["net_interest_income"] + p26_9m["income_statement"]["net_interest_income"]
ttm_bnii_m = p25fy["notes"]["banking_nii"] - 32362 + p26_9m["notes"]["banking_nii"]
ttm_fee_m = p25fy["income_statement"]["net_fee_income"] - p25_9m["income_statement"]["net_fee_income"] + p26_9m["income_statement"]["net_fee_income"]
ttm_trading_m = p25fy["income_statement"]["trading_fv_income"] - p25_9m["income_statement"]["trading_fv_income"] + p26_9m["income_statement"]["trading_fv_income"]
ttm_ecl_m = p25fy["income_statement"]["ecl_charge"] - p25_9m["income_statement"]["ecl_charge"] + p26_9m["income_statement"]["ecl_charge"]
ttm_opex_m = p25fy["income_statement"]["operating_expenses"] - p25_9m["income_statement"]["operating_expenses"] + p26_9m["income_statement"]["operating_expenses"]
ttm_pbt_m = p25fy["income_statement"]["profit_before_tax"] - p25_9m["income_statement"]["profit_before_tax"] + p26_9m["income_statement"]["profit_before_tax"]
ttm_np_m = p25fy["income_statement"]["net_profit"] - p25_9m["income_statement"]["net_profit"] + p26_9m["income_statement"]["net_profit"]
ttm_np_ord_m = p25fy["income_statement"]["net_profit_parent"] - p25_9m["income_statement"]["net_profit_parent"] + p26_9m["income_statement"]["net_profit_parent"]
ttm_at1_coupons_m = p25fy["income_statement"]["other_equity_holders_profit"] - p25_9m["income_statement"]["other_equity_holders_profit"] + p26_9m["income_statement"]["other_equity_holders_profit"]

# Underlying ex-notable items (USD millions)
ex_notable_pbt_2024_m = 34122
ex_notable_pbt_2025_m = 36617
ex_notable_pbt_9m25_m = 28031
ex_notable_pbt_9m26_m = 30416
ex_notable_pbt_ttm_m = ex_notable_pbt_2025_m - ex_notable_pbt_9m25_m + ex_notable_pbt_9m26_m

ex_notable_rev_2025_m = 71020
ex_notable_rev_9m25_m = 53297
ex_notable_rev_9m26_m = 56848
ex_notable_rev_ttm_m = ex_notable_rev_2025_m - ex_notable_rev_9m25_m + ex_notable_rev_9m26_m

# TTM EPS (using 9M2026 weighted avg shares 17,146m, or TTM ordinary profit / latest basic shares)
eps_2025_usd = 1.21
eps_ex_notable_2025_usd = 1.51
eps_9m25_usd = 0.93
eps_9m26_usd = 1.27
eps_ex_notable_9m26_usd = 1.30
eps_ttm_reported_usd = round(eps_2025_usd - eps_9m25_usd + eps_9m26_usd, 2)  # 1.21 - 0.93 + 1.27 = 1.55
# Note: also check exact TTM profit / 2026Q3 weighted avg basic shares (17,146m):
eps_ttm_exact_usd = round(ttm_np_ord_m / 17146, 2)  # 26,435 / 17,146 = 1.54

# 2. Balance Sheet & Funding Structure (Banking Module 1)
def bs_metrics(pid):
    b = by_p[pid]["balance_sheet"]
    ta = b["total_assets"]
    loans = b["customer_loans"]
    deps = b["customer_deposits"]
    eq = b["total_equity"]
    eq_p = b["equity_parent"]
    return {
        "total_assets_bn": round(ta / 1000, 2),
        "customer_loans_bn": round(loans / 1000, 2),
        "customer_deposits_bn": round(deps / 1000, 2),
        "ldr_pct": pct(loans, deps),
        "loans_to_assets_pct": pct(loans, ta),
        "deposits_to_liab_pct": pct(deps, b["total_liabilities"]),
        "equity_to_assets_pct": pct(eq, ta),
        "parent_equity_bn": round(eq_p / 1000, 2),
        "minority_equity_m": b["minority_equity"],
        "financial_investments_bn": round(b["debt_investments"] / 1000, 2),
    }

# 3. Credit Quality & Stage 1-3 + CRE (Banking Module 2)
def stage_metrics(pid):
    n = by_p[pid]["notes"]
    g = n["gross_loans_amortized"]
    s1, s2, s3, poci = n["stage1_loans"], n["stage2_loans"], n["stage3_loans"], n["poci_loans"]
    ecl = n["ecl_allowance_loans"]
    return {
        "gross_loans_m": g,
        "stage1_m": s1, "stage1_pct": pct(s1, g),
        "stage2_m": s2, "stage2_pct": pct(s2, g),
        "stage3_m": s3, "stage3_pct": pct(s3, g),
        "poci_m": poci,
        "ecl_allowance_m": ecl,
        "ecl_to_gross_loans_pct": pct(ecl, g),
        "ecl_to_stage3_all_pct": pct(ecl, s3),
    }

# Specific Stage ECL coverages directly from 2025 AR p.114, Interim p.50, Q3 p.45:
stage_coverage_reported = {
    "2024FY": {"stage1_pct": 0.1, "stage2_pct": 2.7, "stage3_pct": 26.7, "total_pct": 1.0, "stage3_ecl_m": 6040, "stage2_ecl_m": 2546},
    "2025FY": {"stage1_pct": 0.1, "stage2_pct": 2.9, "stage3_pct": 29.1, "total_pct": 1.1, "stage3_ecl_m": 7097, "stage2_ecl_m": 2318},
    "2026H1": {"stage1_pct": 0.1, "stage2_pct": 2.8, "stage3_pct": 33.3, "total_pct": 1.1, "stage3_ecl_m": 7986, "stage2_ecl_m": 2397},
    "2026Q3": {"stage1_pct": 0.1, "stage2_pct": 3.0, "stage3_pct": 34.3, "total_pct": 1.1, "stage3_ecl_m": 7658, "stage2_ecl_m": 2380},
}

cre_metrics = {
    "global_cre_2024FY_m": 72333, "global_cre_2025FY_m": 69338, "global_cre_2026H1_m": 67741,
    "global_cre_ecl_2024FY_m": 2055, "global_cre_ecl_2025FY_m": 2610, "global_cre_ecl_2026H1_m": 2728,
    "hk_cre_ex_ml_2024FY_m": 33201, "hk_cre_ex_ml_2025FY_m": 30624, "hk_cre_ex_ml_2026H1_m": 29298, "hk_cre_ex_ml_2026Q3_m": 28924,
    "hk_cre_ex_ml_stage3_2024FY_m": 4554, "hk_cre_ex_ml_stage3_2025FY_m": 6306, "hk_cre_ex_ml_stage3_2026H1_m": 5989, "hk_cre_ex_ml_stage3_2026Q3_m": 5593,
    "hk_cre_ex_ml_ecl_2024FY_m": 405, "hk_cre_ex_ml_ecl_2025FY_m": 1077, "hk_cre_ex_ml_ecl_2026H1_m": 1331, "hk_cre_ex_ml_ecl_2026Q3_m": 1405,
    "hk_cre_ex_ml_stage3_pct_2024FY": pct(4554, 33201),
    "hk_cre_ex_ml_stage3_pct_2025FY": pct(6306, 30624),
    "hk_cre_ex_ml_stage3_pct_2026H1": pct(5989, 29298),
    "hk_cre_ex_ml_stage3_pct_2026Q3": pct(5593, 28924),
    "hk_cre_ex_ml_cov_pct_2024FY": pct(405, 33201),
    "hk_cre_ex_ml_cov_pct_2025FY": pct(1077, 30624),
    "hk_cre_ex_ml_cov_pct_2026H1": pct(1331, 29298),
    "hk_cre_ex_ml_cov_pct_2026Q3": pct(1405, 28924),
    "hk_cre_ex_ml_ecl_vs_s3_pct_2026Q3": pct(1405, 5593),
    "hk_cre_impaired_ltv_2024FY_pct": 58.0, "hk_cre_impaired_ltv_2025FY_pct": 71.0,
    "hk_cre_impaired_ltv_2026H1_pct": 82.0, "hk_cre_impaired_ltv_2026Q3_pct": 83.0,
    "ml_cre_2024FY_m": 7259, "ml_cre_2025FY_m": 5802, "ml_cre_2026H1_m": 5091,
    "ml_cre_ecl_2024FY_m": 1158, "ml_cre_ecl_2025FY_m": 1018, "ml_cre_ecl_2026H1_m": 946,
    "ml_cre_cov_pct_2024FY": 16.0, "ml_cre_cov_pct_2025FY": 17.6, "ml_cre_cov_pct_2026H1": 18.6,
    "ml_cre_hk_booked_cov_pct_2026H1": 42.4,
    "hang_seng_hk_cre_2025FY_m": 14962, "hang_seng_hk_cre_stage3_2025FY_m": 3467, "hang_seng_hk_cre_ecl_2025FY_m": 652,
}

# 4. Provisions vs Write-offs (Banking Module 3 & 8A Red Flag #2)
provisions_writeoffs = {
    "2024FY": {"loan_ecl_pnl_m": 3125, "total_ecl_pnl_m": 3414, "write_offs_m": 4459, "ecl_to_writeoff_x": ratio(3125, 4459)},
    "2025FY": {"loan_ecl_pnl_m": 3929, "total_ecl_pnl_m": 3850, "write_offs_m": 3569, "ecl_to_writeoff_x": ratio(3929, 3569)},
    "2026H1": {"loan_ecl_pnl_m": 2384, "total_ecl_pnl_m": 2353, "write_offs_m": 1462, "ecl_to_writeoff_x": ratio(2384, 1462)},
    "2026_9M": {"total_ecl_pnl_m": 3185, "write_offs_approx_m": 2800, "ecl_to_writeoff_x": ratio(3185, 2800)},
}

# 5. NIM & Non-interest income quality (Banking Module 4 & 8A Red Flag #1)
income_quality = {
    "2024FY": {
        "revenue_m": 65854, "nii_m": 32733, "banking_nii_const_fx_m": 43550,
        "net_fee_m": 12301, "trading_fv_m": 21116,
        "nii_share_pct": pct(32733, 65854), "fee_share_pct": pct(12301, 65854), "trading_fv_share_pct": pct(21116, 65854),
        "nim_pct": 1.56, "cost_efficiency_pct": 50.2,
    },
    "2025FY": {
        "revenue_m": 68274, "nii_m": 34794, "banking_nii_m": 44084,
        "net_fee_m": 13343, "trading_fv_m": 19682,
        "nii_share_pct": pct(34794, 68274), "fee_share_pct": pct(13343, 68274), "trading_fv_share_pct": pct(19682, 68274),
        "nim_pct": 1.59, "cost_efficiency_pct": 53.4,
    },
    "2026H1": {
        "revenue_m": 37742, "nii_m": 18233, "banking_nii_m": 22896,
        "net_fee_m": 7277, "trading_fv_m": 10520,
        "nii_share_pct": pct(18233, 37742), "fee_share_pct": pct(7277, 37742), "trading_fv_share_pct": pct(10520, 37742),
        "nim_pct": 1.61, "cost_efficiency_pct": 46.2,
    },
    "2026_9M": {
        "revenue_m": 56362, "nii_m": 27540, "banking_nii_m": 34552,
        "net_fee_m": 10844, "trading_fv_m": 15459,
        "nii_share_pct": pct(27540, 56362), "fee_share_pct": pct(10844, 56362), "trading_fv_share_pct": pct(15459, 56362),
        "nim_pct": 1.60, "cost_efficiency_pct": 46.6,
    },
    "2026Q3_TTM": {
        "revenue_m": ttm_rev_m, "nii_m": ttm_nii_m, "banking_nii_m": ttm_bnii_m,
        "net_fee_m": ttm_fee_m, "trading_fv_m": ttm_trading_m,
        "nii_share_pct": pct(ttm_nii_m, ttm_rev_m), "fee_share_pct": pct(ttm_fee_m, ttm_rev_m),
        "trading_fv_share_pct": pct(ttm_trading_m, ttm_rev_m),
    },
}

# 6. Capital Quality Scorecard (Banking Module 5 & 8A)
capital_8a = {
    "2024FY": {
        "cet1_pre_adj_m": 164071, "cet1_reg_adj_m": -39160, "cet1_m": 124911,
        "cet1_deduction_pct": pct(39160, 164071),
        "at1_m": 19216, "tier1_m": 144127, "tier2_m": 28259, "total_cap_m": 172386,
        "hybrid_share_of_total_pct": pct(19216 + 28259, 172386),
        "rwa_m": 838254, "cet1_pct": 14.9, "tier1_pct": 17.2, "total_cap_pct": 20.6,
        "leverage_pct": 5.6, "lcr_pct": 138.0, "nsfr_pct": 143.0,
    },
    "2025FY": {
        "cet1_pre_adj_m": 172987, "cet1_reg_adj_m": -40394, "cet1_m": 132593,
        "cet1_deduction_pct": pct(40394, 172987),
        "at1_m": 20804, "tier1_m": 153397, "tier2_m": 28974, "total_cap_m": 182371,
        "hybrid_share_of_total_pct": pct(20804 + 28974, 182371),
        "rwa_m": 888647, "cet1_pct": 14.9, "tier1_pct": 17.3, "total_cap_pct": 20.5,
        "leverage_pct": 5.3, "lcr_pct": 137.0, "nsfr_pct": 143.0,
    },
    "2026H1": {
        "cet1_pre_adj_m": 167958, "cet1_reg_adj_m": -40266, "cet1_m": 127692,
        "cet1_deduction_pct": pct(40266, 167958),
        "at1_m": 23652, "tier1_m": 151344, "tier2_m": 27432, "total_cap_m": 178776,
        "hybrid_share_of_total_pct": pct(23652 + 27432, 178776),
        "rwa_m": 906417, "cet1_pct": 14.1, "tier1_pct": 16.7, "total_cap_pct": 19.7,
        "leverage_pct": 4.9, "lcr_pct": 134.0,
    },
    "2026Q3": {
        "cet1_m": 128100, "at1_m": 22400, "tier1_m": 150500, "tier2_m": 26300, "total_cap_m": 176800,
        "hybrid_share_of_total_pct": pct(176800 - 128100, 176800),
        "rwa_m": 922394, "cet1_pct": 13.9, "tier1_pct": 16.3, "total_cap_pct": 19.2,
        "leverage_pct": 4.9, "lcr_pct": 132.0, "hqla_m": 719376,
        "pillar2a_total_pct": 2.5, "pillar2a_cet1_pct": 1.4,
        "basel_3_1_uplift_bps_low": 40, "basel_3_1_uplift_bps_high": 50,
    },
}

# 7. 8D Associate Look-Through: Bank of Communications (BoCom)
bocom_assets_m = 2216915
bocom_liab_m = 2031980
bocom_share = 0.16
hsbc_2025_assets_m = by_p["2025FY"]["balance_sheet"]["total_assets"]
bocom_8d = {
    "share_pct_before_jun2025": 19.03, "share_pct_after": 16.00,
    "dilution_loss_2025_m": 1104, "viu_impairment_2025_m": 1000, "total_hit_2025_m": 2104,
    "carrying_2024FY_m": 22367, "fair_value_2024FY_m": 11631, "gap_2024FY_m": 22367 - 11631,
    "carrying_2025FY_m": 22456, "fair_value_2025FY_m": 11713, "gap_2025FY_m": 22456 - 11713,
    "carrying_2026H1_m": 24141, "fair_value_2026H1_m": 12149, "gap_2026H1_m": 24141 - 12149,
    "gap_pct_of_2026H1_tangible_equity": pct(24141 - 12149, 160652),
    "gap_pct_of_2026H1_cet1": pct(24141 - 12149, 127692),
    "carrying_to_fv_2026H1_x": ratio(24141, 12149),
    "viu_range_2026H1_low_bn": 14.8, "viu_range_2026H1_high_bn": 32.6,
    "viu_discount_rate_2026H1_pct": 7.83, "viu_discount_rate_2025FY_pct": 8.08,
    "bocom_total_assets_2025_09_m": bocom_assets_m,
    "bocom_total_liab_2025_09_m": bocom_liab_m,
    "look_through_assets_16pct_m": round(bocom_assets_m * bocom_share, 0),
    "look_through_liab_16pct_m": round(bocom_liab_m * bocom_share, 0),
    "look_through_assets_pct_of_hsbc": pct(bocom_assets_m * bocom_share, hsbc_2025_assets_m),
    "hsbc_share_assoc_commitments_2025_m": 70900,
    "profit_share_2025FY_m": 2132, "profit_share_2026H1_m": 1187, "div_received_2025FY_m": 744,
    "div_cash_payout_2025_pct": pct(744, 2132),
}

# 8. Parent Company (HSBC Holdings plc) & Shareholder Returns
parent_metrics = {
    "2024FY": {
        "total_assets_m": 274257, "total_liabilities_m": 138118, "total_equity_m": 136139,
        "debt_and_sub_liab_m": 64320 + 41582 + 23548,  # 129,450
        "investments_in_subsidiaries_m": 152337, "distributable_reserves_m": 28300,
        "subsidiary_dividends_m": 33846, "net_interest_expense_m": -5758,
        "subsidiary_impairment_m": -11490, "net_profit_m": 21048,
    },
    "2025FY": {
        "total_assets_m": 293020, "total_liabilities_m": 153871, "total_equity_m": 139149,
        "debt_and_sub_liab_m": 69024 + 52907 + 26114,  # 148,045
        "investments_in_subsidiaries_m": 157728, "distributable_reserves_m": 46200,
        "capital_reduction_reclass_m": 16565,  # 14,810 share premium + 1,755 CRR = 16,565 (~16.6bn)
        "subsidiary_dividends_m": 23816, "net_interest_expense_m": -5455,
        "subsidiary_impairment_reversal_m": 2720, "net_profit_m": 22611,
        "cons_to_parent_assets_x": ratio(3233034, 293020),
        "control_investment_leverage_x": ratio(3233034 - 293020 + 157728, 157728),
        "parent_div_cover_of_ordinary_div_x": ratio(23816, 11581),
    },
}

# 9. Business Segments (Constant FX, USD millions)
segments_const_fx = {
    "2025FY": {
        "HK": {"rev": 15878, "ecl": -1476, "opex": -4826, "pbt": 9576, "rote_pct": 35.5, "pbt_share_ex_cc_pct": pct(9576, 9576+6705+11386+4367), "loans": 229491, "deposits": 543381},
        "UK": {"rev": 12938, "ecl": -696, "opex": -5537, "pbt": 6705, "rote_pct": 22.6, "pbt_share_ex_cc_pct": pct(6705, 9576+6705+11386+4367), "loans": 303698, "deposits": 364323},
        "CIB": {"rev": 27637, "ecl": -696, "opex": -15556, "pbt": 11386, "rote_pct": 14.9, "pbt_share_ex_cc_pct": pct(11386, 9576+6705+11386+4367), "loans": 305022, "deposits": 597719},
        "IWPB": {"rev": 14520, "ecl": -892, "opex": -9285, "pbt": 4367, "rote_pct": 17.8, "pbt_share_ex_cc_pct": pct(4367, 9576+6705+11386+4367), "loans": 150047, "deposits": 281058},
        "CorpCentre": {"rev": -2699, "ecl": -90, "opex": -1224, "assoc": 1886, "pbt": -2127, "rote_pct": -5.6},
    },
    "2026_9M": {
        "HK": {"rev": 12228, "ecl": -788, "opex": -3737, "pbt": 7703, "rote_pct": 43.3, "pbt_share_ex_cc_pct": pct(7703, 7703+5174+10855+3741), "loans": 237207, "deposits": 557280},
        "UK": {"rev": 9949, "ecl": -687, "opex": -4088, "pbt": 5174, "rote_pct": 21.3, "pbt_share_ex_cc_pct": pct(5174, 7703+5174+10855+3741), "loans": 314191, "deposits": 349008},
        "CIB": {"rev": 23177, "ecl": -1110, "opex": -11212, "pbt": 10855, "rote_pct": 18.0, "pbt_share_ex_cc_pct": pct(10855, 7703+5174+10855+3741), "loans": 336446, "deposits": 647278},
        "IWPB": {"rev": 11491, "ecl": -600, "opex": -7181, "pbt": 3741, "rote_pct": 23.4, "pbt_share_ex_cc_pct": pct(3741, 7703+5174+10855+3741), "loans": 141873, "deposits": 282619},
        "CorpCentre": {"rev": -483, "ecl": 0, "opex": -30, "assoc": 2194, "pbt": 1681, "rote_pct": 2.9},
    },
}

# 10. Per-share, Dividend, Buyback & Share Count Trajectory
share_metrics = {
    "2023FY": {"shares_end_m": 19006, "bvps_usd": 8.82, "tnav_per_share_usd": 8.19, "eps_usd": 1.15, "dps_declared_usd": 0.61, "dps_paid_usd": 0.53},
    "2024FY": {"shares_end_m": 17918, "bvps_usd": 9.26, "tnav_per_share_usd": 8.61, "eps_usd": 1.25, "dps_declared_usd": 0.87, "dps_special_usd": 0.21, "dps_paid_usd": 0.82},
    "2025FY": {"shares_end_m": 17140, "bvps_usd": 10.36, "tnav_per_share_usd": 9.64, "eps_usd": 1.21, "eps_ex_notable_usd": 1.51, "dps_declared_usd": 0.75, "dps_paid_usd": 0.66, "buyback_cash_m": 9091},
    "2026H1": {"shares_end_m": 17164, "bvps_usd": 10.08, "tnav_per_share_usd": 9.36, "eps_usd": 0.85, "eps_ex_notable_usd": 0.88, "dps_declared_usd": 0.20, "dps_paid_usd": 0.55},
    "2026Q3": {"shares_end_m": 17111, "shares_diluted_end_m": 17220, "bvps_usd": 10.14, "tnav_per_share_usd": 9.41, "eps_9m_usd": 1.27, "eps_9m_ex_notable_usd": 1.30, "dps_9m_declared_usd": 0.30, "dps_9m_paid_usd": 0.65, "q3_buyback_announced_m": 1000, "q4_buyback_announced_m": 1000},
    "2026Q3_TTM": {"eps_ttm_usd": eps_ttm_reported_usd, "eps_ttm_exact_usd": eps_ttm_exact_usd, "dps_ttm_usd": 0.75},  # 0.45 (4Q25) + 0.10 + 0.10 + 0.10 = 0.75!
}

report_metrics = {
    "summary_ttm_m": {
        "revenue_m": ttm_rev_m, "revenue_ex_notable_m": ex_notable_rev_ttm_m,
        "nii_m": ttm_nii_m, "banking_nii_m": ttm_bnii_m,
        "net_fee_m": ttm_fee_m, "trading_fv_m": ttm_trading_m,
        "ecl_charge_m": ttm_ecl_m, "operating_expenses_m": ttm_opex_m,
        "pbt_m": ttm_pbt_m, "pbt_ex_notable_m": ex_notable_pbt_ttm_m,
        "net_profit_m": ttm_np_m, "net_profit_ordinary_m": ttm_np_ord_m,
        "at1_coupons_m": ttm_at1_coupons_m,
    },
    "bs_structure": {p: bs_metrics(p) for p in ("2021FY", "2022FY", "2023FY", "2024FY", "2025FY", "2026H1", "2026Q3")},
    "credit_stages": {p: stage_metrics(p) for p in ("2024FY", "2025FY", "2026H1", "2026Q3")},
    "stage_coverage_reported": stage_coverage_reported,
    "cre_metrics": cre_metrics,
    "provisions_writeoffs": provisions_writeoffs,
    "income_quality": income_quality,
    "capital_8a": capital_8a,
    "bocom_8d": bocom_8d,
    "parent_metrics": parent_metrics,
    "segments_const_fx": segments_const_fx,
    "share_metrics": share_metrics,
    "roe_decomposition_2025FY": {
        "avg_assets_m": 3198379,
        "avg_total_equity_m": 191598,
        "avg_ordinary_equity_m": 171611,
        "avg_tangible_equity_m": 159571,
        "roa_pct": 0.7,
        "equity_multiplier_total_x": ratio(3198379, 191598),
        "roe_ordinary_pct": 12.3,
        "rote_pct": 13.3,
        "rote_ex_notable_pct": 17.2,
    },
    "roe_decomposition_9M2026": {
        "roe_ordinary_ann_pct": 16.6,
        "rote_ann_pct": 18.0,
        "rote_ex_notable_ann_pct": 18.8,
        "avg_ordinary_equity_m": 174639,
        "avg_tangible_equity_m": 162283,
    },
}

Path("workspace/00005/report_metrics.json").write_text(json.dumps(report_metrics, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote workspace/00005/report_metrics.json")
print("TTM 2026Q3:", report_metrics["summary_ttm_m"])
print("BoCom 8D:", report_metrics["bocom_8d"])
print("HK CRE Stage3 % trajectory:", [cre_metrics[f"hk_cre_ex_ml_stage3_pct_{k}"] for k in ("2024FY", "2025FY", "2026H1", "2026Q3")])
print("HK CRE ECL cov % trajectory:", [cre_metrics[f"hk_cre_ex_ml_cov_pct_{k}"] for k in ("2024FY", "2025FY", "2026H1", "2026Q3")])
