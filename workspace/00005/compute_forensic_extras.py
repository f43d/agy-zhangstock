#!/usr/bin/env python3
"""Deterministic forensic supplemental metrics for HSBC Holdings plc (00005.HK).
Avoids any mental arithmetic in forensic_findings.md.
"""
import json
from pathlib import Path

raw = json.loads(Path("workspace/00005/raw_extracted.json").read_text(encoding="utf-8"))
rm = json.loads(Path("workspace/00005/report_metrics.json").read_text(encoding="utf-8"))
by_p = {p["period_id"]: p for p in raw["periods"]}


def pct(num, den):
    return round(num / den * 100.0, 2) if den else None


def ratio(num, den):
    return round(num / den, 2) if den else None


# 1. Financial investments AC vs FVOCI (from H1 2026 Note 9, p.99 / print p.97)
fi_2025 = {"fvoci": 385122, "ac": 182089, "total": 567211}
fi_2026h1 = {"fvoci": 386439, "ac": 218320, "total": 604759}
fi_breakdown = {
    "2025FY": {
        "fvoci_share_pct": pct(fi_2025["fvoci"], fi_2025["total"]),
        "ac_share_pct": pct(fi_2025["ac"], fi_2025["total"]),
        "fi_to_assets_pct": pct(fi_2025["total"], by_p["2025FY"]["balance_sheet"]["total_assets"]),
    },
    "2026H1": {
        "fvoci_share_pct": pct(fi_2026h1["fvoci"], fi_2026h1["total"]),
        "ac_share_pct": pct(fi_2026h1["ac"], fi_2026h1["total"]),
        "fi_to_assets_pct": pct(fi_2026h1["total"], by_p["2026H1"]["balance_sheet"]["total_assets"]),
        "ac_growth_h1_pct": pct(fi_2026h1["ac"] - fi_2025["ac"], fi_2025["ac"]),
        "fvoci_growth_h1_pct": pct(fi_2026h1["fvoci"] - fi_2025["fvoci"], fi_2025["fvoci"]),
    },
    "2026Q3": {
        "fi_to_assets_pct": pct(
            by_p["2026Q3"]["balance_sheet"]["debt_investments"],
            by_p["2026Q3"]["balance_sheet"]["total_assets"],
        ),
        "trading_plus_fv_assets_m": (
            by_p["2026Q3"]["balance_sheet"]["trading_financial_assets"]
            + by_p["2026Q3"]["balance_sheet"]["other_non_current_financial_assets"]
        ),
        "trading_plus_fv_to_assets_pct": pct(
            by_p["2026Q3"]["balance_sheet"]["trading_financial_assets"]
            + by_p["2026Q3"]["balance_sheet"]["other_non_current_financial_assets"],
            by_p["2026Q3"]["balance_sheet"]["total_assets"],
        ),
    },
}

# 2. Segment LDR, Revenue share, PBT share (9M26 & FY25)
seg_analysis = {}
for pid in ("2025FY", "2026_9M"):
    s = rm["segments_const_fx"][pid]
    rev_ex_cc = sum(s[k]["rev"] for k in ("HK", "UK", "CIB", "IWPB"))
    pbt_ex_cc = sum(s[k]["pbt"] for k in ("HK", "UK", "CIB", "IWPB"))
    seg_analysis[pid] = {
        "rev_ex_cc_m": rev_ex_cc,
        "pbt_ex_cc_m": pbt_ex_cc,
        "segments": {},
    }
    for k in ("HK", "UK", "CIB", "IWPB"):
        seg_analysis[pid]["segments"][k] = {
            "rev_share_ex_cc_pct": pct(s[k]["rev"], rev_ex_cc),
            "pbt_share_ex_cc_pct": pct(s[k]["pbt"], pbt_ex_cc),
            "ldr_pct": pct(s[k]["loans"], s[k]["deposits"]),
            "cir_pct": pct(abs(s[k]["opex"]), s[k]["rev"]),
            "ecl_to_rev_pct": pct(abs(s[k]["ecl"]), s[k]["rev"]),
        }

# 3. Credit quality & CRE extras
cre_extras = {
    "global_cre_to_gross_loans_2026H1_pct": pct(67741, 1033846),
    "hk_cre_ex_ml_to_gross_loans_2026Q3_pct": pct(28924, 1041209),
    "hk_cre_ex_ml_drop_24_to_26q3_pct": pct(28924 - 33201, 33201),
    "hk_cre_maturity_lt1y_2026H1_pct": pct(14985, 30841),
    "hk_cre_maturity_lt2y_2026H1_pct": pct(14985 + 7939, 30841),
    "ml_cre_drop_24_to_26h1_pct": pct(5091 - 7259, 7259),
    "ml_cre_hk_booked_share_2026H1_pct": pct(1817, 5091),
    "ml_cre_impaired_share_2026H1_pct": pct(1383, 5091),
    "ml_cre_ecl_to_impaired_2026H1_pct": pct(946, 1383),
    "hang_seng_share_of_hk_cre_2025FY_pct": pct(14962, 30624),
    "hang_seng_share_of_hk_cre_s3_2025FY_pct": pct(3467, 6306),
    "hang_seng_hk_cre_s3_rate_2025FY_pct": pct(3467, 14962),
    "uk_cib_500m_share_of_9m26_ecl_pct": pct(500, 3185),
    "hk_cre_300m_share_of_9m26_ecl_pct": pct(300, 3185),
    "stage2_past_due_30d_plus_2025FY_m": 1427,
    "stage2_past_due_30d_plus_share_2025FY_pct": pct(1427, 80936),
    "stage2_past_due_backstop_2026H1_pct": pct(293, 85937),
}

# 4. Capital 8A & AT1 & Hang Seng extras
cap_extras = {
    "rwa_growth_2024_to_2026Q3_pct": pct(922394 - 838254, 838254),
    "rwa_growth_2025_to_2026Q3_pct": pct(922394 - 888647, 888647),
    "rwa_density_2025FY_pct": pct(888647, 3233034),
    "rwa_density_2026Q3_pct": pct(922394, 3444821),
    "goodwill_intang_to_cet1_pre_2025FY_pct": pct(13107, 172987),
    "goodwill_intang_to_cet1_pre_2026H1_pct": pct(12728, 167958),
    "dta_to_cet1_2025FY_pct": pct(7235, 132593),
    "dta_to_cet1_2026H1_pct": pct(7687, 127692),
    "at1_share_of_tier1_2025FY_pct": pct(20804, 153397),
    "at1_share_of_tier1_2026H1_pct": pct(23652, 151344),
    "at1_share_of_tier1_2026Q3_pct": pct(22400, 150500),
    "at1_implied_coupon_rate_ttm_pct": pct(1320, 22400),
    "at1_coupon_share_of_net_profit_ttm_pct": pct(1320, 28079),
    "cet1_shortfall_to_14pct_2026Q3_m": round(922394 * 0.14 - 128100, 1),
    "basel_3_1_cet1_equiv_low_m": round(922394 * 0.004, 1),
    "basel_3_1_cet1_equiv_high_m": round(922394 * 0.005, 1),
    "hang_seng_price_to_nci_x": ratio(13643, 7001),
    "hang_seng_synergy_to_opex_2025_pct": pct(300, 36428),
    "funding_cost_trading_9m26_m": 7150,
    "funding_cost_share_of_reported_nii_9m26_pct": pct(7150, 27540),
    "funding_cost_share_of_banking_nii_9m26_pct": pct(7150, 34552),
    "funding_cost_share_of_trading_fv_9m26_pct": pct(7150, 15459),
}

# 5. ROE x ROA x Leverage dual decomposition (FY2025 & 9M2026 annualized)
# Note: 9M2026 avg assets approximated by avg(2025FY 3,233,034, 2026H1 3,438,161, 2026Q3 3,444,821)
avg_assets_9m26_m = round((3233034 + 3438161 + 3444821) / 3, 1)
ann_np_total_9m26_m = round(22892 * 4 / 3, 1)
ann_np_ord_9m26_m = round(21716 * 4 / 3, 1)
avg_total_eq_9m26_m = round((205666 + 197081 + 196275) / 3, 1)

roe_dual = {
    "2025FY": {
        "roa_total_np_pct": pct(23131, 3198379),
        "roa_ord_np_pct": pct(21102, 3198379),
        "lev_assets_to_ord_eq_x": ratio(3198379, 171611),
        "lev_assets_to_tangible_eq_x": ratio(3198379, 159571),
        "roe_ord_check_pct": pct(21102, 171611),
        "rote_check_pct": pct(21102, 159571),
        "notable_drag_on_rote_pp": round(17.2 - 13.3, 2),
    },
    "9M2026_ann": {
        "avg_assets_3pt_m": avg_assets_9m26_m,
        "ann_np_total_m": ann_np_total_9m26_m,
        "ann_np_ord_m": ann_np_ord_9m26_m,
        "roa_total_ann_pct": pct(ann_np_total_9m26_m, avg_assets_9m26_m),
        "roa_ord_ann_pct": pct(ann_np_ord_9m26_m, avg_assets_9m26_m),
        "lev_assets_to_total_eq_x": ratio(avg_assets_9m26_m, avg_total_eq_9m26_m),
        "lev_assets_to_ord_eq_x": ratio(avg_assets_9m26_m, 174639),
        "lev_assets_to_tangible_eq_x": ratio(avg_assets_9m26_m, 162283),
        "roe_ord_check_pct": pct(ann_np_ord_9m26_m, 174639),
        "rote_check_pct": pct(ann_np_ord_9m26_m, 162283),
        "notable_drag_on_rote_pp": round(18.8 - 18.0, 2),
    },
    "wealth_and_wtb_9M26": {
        "wealth_fee_other_m": 8150,
        "wealth_fee_other_yoy_pct": pct(8150 - 7243, 7243),
        "wealth_share_of_rev_ex_notable_pct": pct(8150, 56848),
        "wtb_fee_other_m": 8916,
        "wtb_fee_other_yoy_pct": pct(8916 - 8271, 8271),
        "wtb_share_of_rev_ex_notable_pct": pct(8916, 56848),
        "combined_fee_engines_share_pct": pct(8150 + 8916, 56848),
        "simplify_progress_pct": pct(1900, 2000),
    },
}

# 6. 8D BoCom extras
bocom_extras = {
    "gap_2026H1_bps_of_rwa_if_full_hit": round(11992 / 906417 * 10000, 0),
    "bocom_profit_share_of_hsbc_pbt_2025_pct": pct(2132, 29907),
    "bocom_profit_share_of_hsbc_pbt_2026H1_pct": pct(1187, 19522),
    "bocom_viu_low_vs_carrying_gap_m": round(14800 - 24141, 0),
    "bocom_implied_pb_at_carrying_x": ratio(22456, 162639 * 0.16),
    "bocom_implied_pb_at_fv_x": ratio(11713, 162639 * 0.16),
    "bocom_div_yield_on_carrying_2025_pct": pct(744, 22456),
    "bocom_div_yield_on_fv_2025_pct": pct(744, 11713),
}

# 7. 8E Notable Items & A13 Provisions 3-way
# Notable items total PBT drag:
# 2024FY: 34,122 - 32,309 = 1,813 (or positive/negative mix: Canada gain +4,963, Argentina loss, etc.)
# 2025FY: 36,617 - 29,907 = 6,710
# 9M2025: 28,031 - 23,105 = 4,926
# 9M2026: 30,416 - 29,154 = 1,262
# TTM26Q3: 39,002 - 35,956 = 3,046
notable_8e = {
    "pbt_notable_net_drag_2024FY_m": 32309 - 34122,
    "pbt_notable_net_drag_2025FY_m": 29907 - 36617,
    "pbt_notable_net_drag_9M25_m": 23105 - 28031,
    "pbt_notable_net_drag_9M26_m": 29154 - 30416,
    "pbt_notable_net_drag_TTM_m": 35956 - 39002,
    "notable_drag_pct_of_ex_notable_pbt_2025FY": pct(36617 - 29907, 36617),
    "notable_drag_pct_of_ex_notable_pbt_9M26": pct(30416 - 29154, 30416),
    "notable_drag_pct_of_ex_notable_pbt_TTM": pct(39002 - 35956, 39002),
    "provisions_3way_2025FY": {
        "bs_ex_commitments_open_m": 1036,
        "bs_ex_commitments_add_m": 2784,
        "bs_ex_commitments_release_m": -257,
        "bs_ex_commitments_net_pnl_m": 2784 - 257,  # 2,527
        "bs_ex_commitments_used_m": -808,
        "bs_ex_commitments_close_m": 2806,
        "cf_provisions_incl_pension_m": 2103,
        "legal_provision_share_of_close_2025_pct": pct(1662, 2806),
        "restructuring_share_of_close_2025_pct": pct(578, 2806),
    },
    "provisions_3way_2026H1": {
        "bs_ex_commitments_open_m": 2806,
        "bs_ex_commitments_add_m": 371,
        "bs_ex_commitments_release_m": -107,
        "bs_ex_commitments_net_pnl_m": 371 - 107,  # 264
        "bs_ex_commitments_used_m": -803,
        "bs_ex_commitments_close_m": 2276,
        "cf_provisions_incl_pension_m": 175,
        "legal_provision_share_of_close_2026H1_pct": pct(1277, 2276),
    },
}

# 8. 8F Liability 3-way & Parent Company & Shareholder Returns
parent_and_8f = {
    "liab_8f_2025FY": {
        "total_liab_m": 3027368,
        "lease_liab_m": 3320,
        "employee_benefit_liab_m": 1071,
        "employee_benefit_asset_m": 8246,
        "net_pension_surplus_m": 8246 - 1071,
        "provisions_total_m": 3441,
        "dtl_m": 2100,
        "dta_m": 7235,
        "net_dta_m": 7235 - 2100,
        "subordinated_liab_amortized_m": 28406,
        "subordinated_liab_fv_m": 9175,
        "subordinated_liab_total_m": 37581,
    },
    "parent_2025FY": {
        "debt_to_assets_pct": pct(153871, 293020),
        "mrel_debt_and_sub_to_assets_pct": pct(148045, 293020),
        "sub_inv_to_parent_equity_x": ratio(157728, 139149),
        "distributable_reserves_vs_2025_payout_x": ratio(46200, 20800),
        "distributable_reserves_vs_ord_div_x": ratio(46200, 11581),
        "buyback_2024_m": 11348,
        "buyback_2025_m": 9091,
        "buyback_2026_announced_m": 2000,
        "buyback_drop_2026_vs_2025_pct": pct(2000 - 9091, 9091),
        "total_shareholder_cash_2025_m": 11581 + 9091,  # ordinary div paid ~11,581 (or total div paid 13,482 incl NCI/AT1) + buyback 9,091
        "total_div_plus_buyback_2025_cf_m": 13482 + 9091,
        "shares_reduction_2023_to_2026Q3_pct": pct(17111 - 19006, 19006),
        "shares_reduction_2025_to_2026Q3_pct": pct(17111 - 17140, 17140),
    },
}

out = {
    "fi_breakdown": fi_breakdown,
    "seg_analysis": seg_analysis,
    "cre_extras": cre_extras,
    "cap_extras": cap_extras,
    "roe_dual": roe_dual,
    "bocom_extras": bocom_extras,
    "notable_8e": notable_8e,
    "parent_and_8f": parent_and_8f,
}

Path("workspace/00005/forensic_extras.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(out, ensure_ascii=False, indent=2))
