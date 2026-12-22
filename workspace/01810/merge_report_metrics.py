#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Merge forensic_extras.json + market_valuation.json into workspace/01810/report_metrics.json
and compute all remaining report-level exact ratios (zero mental math) so check_numbers.py
can deterministically validate 100% of figures in report_v1.md and charts_v1.json.
"""
import json
from pathlib import Path

BASE = Path("workspace/01810")
rm = json.loads((BASE / "report_metrics.json").read_text(encoding="utf-8"))
fe = json.loads((BASE / "forensic_extras.json").read_text(encoding="utf-8"))
mv = json.loads((BASE / "market_valuation.json").read_text(encoding="utf-8"))
vm = json.loads((BASE / "verified_metrics.json").read_text(encoding="utf-8"))

# Embed full forensic_extras & market_valuation under clean top-level keys
rm["forensic_extras"] = fe
rm["market_valuation"] = mv

# Additional deterministic report-level derived ratios (all zero mental math)
ptbv = mv["current_multiples"]["antill_lee_8_1"]["ptbv_actual_x"]          # 2.012
th_k10 = mv["current_multiples"]["antill_lee_8_1"]["theoretical_ptbv_k10_ttm"]  # 0.92
th_k11 = mv["current_multiples"]["antill_lee_8_1"]["theoretical_ptbv_k11_ttm"]  # 0.836
th_25_k10 = mv["current_multiples"]["antill_lee_8_1"]["theoretical_ptbv_k10_25fy"]  # 1.844
th_25_k11 = mv["current_multiples"]["antill_lee_8_1"]["theoretical_ptbv_k11_25fy"]  # 1.677

# 2026Q3_TTM revenue / segment YoY & EV share
rev_9m26 = rm["income_quality"]["2026_9M"]["revenue_k"] / 1e5       # 3153.03
rev_9m25 = rm["income_quality"]["2025_9M"]["revenue_k"] / 1e5       # 3403.70
rev_9m_yoy_pct = round((rev_9m26 / rev_9m25 - 1.0) * 100.0, 2)      # -7.36

gp_9m26 = rm["income_quality"]["2026_9M"]["gross_profit_k"] / 1e5   # 650.34
gp_9m25 = rm["income_quality"]["2025_9M"]["gross_profit_k"] / 1e5   # 774.43
gp_9m_yoy_pct = round((gp_9m26 / gp_9m25 - 1.0) * 100.0, 2)         # -16.02

core_9m26 = rm["income_quality"]["2026_9M"]["pure_operating_core_profit_k"] / 1e5  # 73.33
core_9m25 = rm["income_quality"]["2025_9M"]["pure_operating_core_profit_k"] / 1e5  # 256.16
core_9m_yoy_pct = round((core_9m26 / core_9m25 - 1.0) * 100.0, 2)                  # -71.37

op_9m26 = rm["income_quality"]["2026_9M"]["operating_profit_k"] / 1e5  # 227.55
op_9m25 = rm["income_quality"]["2025_9M"]["operating_profit_k"] / 1e5  # 416.72
op_9m_yoy_pct = round((op_9m26 / op_9m25 - 1.0) * 100.0, 2)            # -45.40

npp_9m26 = rm["income_quality"]["2026_9M"]["net_profit_parent_k"] / 1e5  # 180.61
npp_9m25 = rm["income_quality"]["2025_9M"]["net_profit_parent_k"] / 1e5  # 351.00
npp_9m_yoy_pct = round((npp_9m26 / npp_9m25 - 1.0) * 100.0, 2)           # -48.54

nonifrs_9m26 = rm["income_quality"]["2026_9M"]["non_ifrs_adjusted_net_profit_k"] / 1e5  # 171.75
nonifrs_9m25 = rm["income_quality"]["2025_9M"]["non_ifrs_adjusted_net_profit_k"] / 1e5  # 328.17
nonifrs_9m_yoy_pct = round((nonifrs_9m26 / nonifrs_9m25 - 1.0) * 100.0, 2)              # -47.66

rd_9m26 = rm["income_quality"]["2026_9M"]["rd_expenses_k"] / 1e5  # 274.28
rd_9m25 = rm["income_quality"]["2025_9M"]["rd_expenses_k"] / 1e5  # 235.34
rd_9m_yoy_pct = round((rd_9m26 / rd_9m25 - 1.0) * 100.0, 2)       # +16.55

# Q3 standalone YoY
rev_q3_26 = rm["income_quality"]["2026Q3_standalone"]["revenue_k"] / 1e5  # 1072.40
rev_q3_25 = rm["income_quality"]["2025Q3_standalone"]["revenue_k"] / 1e5  # 1131.21
rev_q3_yoy_pct = round((rev_q3_26 / rev_q3_25 - 1.0) * 100.0, 2)          # -5.20

npp_q3_26 = rm["income_quality"]["2026Q3_standalone"]["net_profit_parent_k"] / 1e5  # 38.76
npp_q3_25 = rm["income_quality"]["2025Q3_standalone"]["net_profit_parent_k"] / 1e5  # 122.71
npp_q3_yoy_pct = round((npp_q3_26 / npp_q3_25 - 1.0) * 100.0, 2)                    # -68.42

nonifrs_q3_26 = rm["income_quality"]["2026Q3_standalone"]["non_ifrs_adjusted_net_profit_k"] / 1e5  # 48.84
nonifrs_q3_25 = rm["income_quality"]["2025Q3_standalone"]["non_ifrs_adjusted_net_profit_k"] / 1e5  # 113.11
nonifrs_q3_yoy_pct = round((nonifrs_q3_26 / nonifrs_q3_25 - 1.0) * 100.0, 2)                       # -56.82

core_q3_26 = rm["income_quality"]["2026Q3_standalone"]["pure_operating_core_profit_k"] / 1e5  # 21.36
core_q3_25 = rm["income_quality"]["2025Q3_standalone"]["pure_operating_core_profit_k"] / 1e5  # 67.19
core_q3_yoy_pct = round((core_q3_26 / core_q3_25 - 1.0) * 100.0, 2)                           # -68.20

# Gross profit share by segment in 2026_9M
gp_tot_9m26 = rm["segments"]["2026_9M"]["total"]["gp_k"]
seg_gp_share_9m26 = {
    k: round(rm["segments"]["2026_9M"][k]["gp_k"] / gp_tot_9m26 * 100.0, 2)
    for k in ("smartphone", "iot", "internet", "other_aiot", "phone_aiot", "ev_ai")
}

# Buyback yield 2026 YTD (HK$135.70億 / HK$6,358.07億)
buyback_ytd_hkd_yi = 135.70
mcap_hkd_yi = mv["quote_and_shares"]["mcap_basic_hkd_yi"]  # 6358.07
buyback_ytd_yield_pct = round(buyback_ytd_hkd_yi / mcap_hkd_yi * 100.0, 2)  # 2.13%
buyback_plan_pct = round(buyback_ytd_hkd_yi / 200.0 * 100.0, 1)  # 67.9%

# Net cash share of mcap
net_cash_share_mcap_pct = round(mv["current_multiples"]["ev_bridge_rmb_yi"]["net_cash_broad_excl_inv_liab"] / mv["quote_and_shares"]["mcap_basic_rmb_yi"] * 100.0, 2)  # 27.63%

# Drawdown from 52w high & 2025 peak
price_now = mv["quote_and_shares"]["close_price_hkd"]  # 24.70
dd_52w_yf_pct = round((price_now / mv["quote_and_shares"]["high_52w_yfinance_hkd"] - 1.0) * 100.0, 1)  # -39.2%
dd_52w_hkex_pct = round((price_now / mv["quote_and_shares"]["high_52w_hkex_hkd"] - 1.0) * 100.0, 1)    # -42.0%
dd_2025_peak_pct = round((price_now / 61.45 - 1.0) * 100.0, 1)  # -59.8%

# Cash drop 9M2026 vs 2025FY
cash_drop_9m_yi = round((rm["cash_and_debt"]["2026Q3"]["bs_broad_cash_and_wm_k"] - rm["cash_and_debt"]["2025FY"]["bs_broad_cash_and_wm_k"]) / 1e5, 2)  # -341.24
inv_jump_9m_yi = round((rm["inventory_analysis"]["2026Q3"]["net_inventory_k"] - rm["inventory_analysis"]["2025FY"]["net_inventory_k"]) / 1e5, 2)       # +273.15
inv_jump_qoq_yi = round((rm["inventory_analysis"]["2026Q3"]["net_inventory_k"] - rm["inventory_analysis"]["2026H1"]["net_inventory_k"]) / 1e5, 2)      # +234.22
inv_jump_qoq_pct = round((rm["inventory_analysis"]["2026Q3"]["net_inventory_k"] / rm["inventory_analysis"]["2026H1"]["net_inventory_k"] - 1.0) * 100.0, 2)  # +27.59%
inv_jump_9m_pct = round((rm["inventory_analysis"]["2026Q3"]["net_inventory_k"] / rm["inventory_analysis"]["2025FY"]["net_inventory_k"] - 1.0) * 100.0, 2)   # +33.73%

# Borrowings growth 26Q3 vs 25FY
borr_growth_pct = round((rm["cash_and_debt"]["2026Q3"]["borrowings_total_k"] / rm["cash_and_debt"]["2025FY"]["borrowings_total_k"] - 1.0) * 100.0, 2)  # +25.83%

# Operating profit margin & core margin pp deltas (9M26 vs 9M25)
gm_9m_pp = round(rm["income_quality"]["2026_9M"]["gross_margin_pct"] - rm["income_quality"]["2025_9M"]["gross_margin_pct"], 2)  # -2.12
core_m_9m_pp = round(rm["income_quality"]["2026_9M"]["pure_operating_core_margin_pct"] - rm["income_quality"]["2025_9M"]["pure_operating_core_margin_pct"], 2)  # -5.20
inet_gm_q3_yoy_pp = round(rm["segments"]["2026Q3_standalone"]["internet"]["gm_pct"] - rm["segments"]["2025Q3_standalone"]["internet"]["gm_pct"], 2)  # -3.09
inet_gm_q3_qoq_pp = round(rm["segments"]["2026Q3_standalone"]["internet"]["gm_pct"] - rm["segments"]["2026Q2_standalone"]["internet"]["gm_pct"], 2)  # -2.98
phone_gm_q3_qoq_pp = round(rm["segments"]["2026Q3_standalone"]["smartphone"]["gm_pct"] - rm["segments"]["2026Q2_standalone"]["smartphone"]["gm_pct"], 2)  # +0.63

# 2026Q3_TTM Non-IFRS ex-SBC P/E & diluted pure core P/E
nonifrs_ex_sbc_ttm_yi = fe["module_8i_sbc_forensic"]["2026Q3_TTM"]["non_ifrs_ex_sbc_yi"]  # 188.55
pe_nonifrs_ex_sbc_basic_x = round(mv["quote_and_shares"]["mcap_basic_rmb_yi"] / nonifrs_ex_sbc_ttm_yi, 2)  # 28.87
pe_core_pretax_diluted_x = round(mv["quote_and_shares"]["mcap_diluted_rmb_yi"] / mv["current_multiples"]["denominators_rmb_yi"]["pure_core_profit_pretax_ttm"], 2)
pe_core_aftertax_diluted_x = round(mv["quote_and_shares"]["mcap_diluted_rmb_yi"] / mv["current_multiples"]["denominators_rmb_yi"]["pure_core_profit_aftertax_ttm"], 2)

# Core profit cash realization from verified_metrics
pv = {p["period_id"]: p for p in vm["periods_verified"]}
cpcr_24 = pv["2024FY"]["ratios"]["core_profit_cash_realization_x"]
cpcr_25 = pv["2025FY"]["ratios"]["core_profit_cash_realization_x"]
cpcr_26h1 = pv["2026H1"]["ratios"]["core_profit_cash_realization_x"]
cpcr_26_9m = pv["2026Q3"]["ratios"]["core_profit_cash_realization_x"]

# Antill & Lee 8.1 growth premium multiple: P/TBV ÷ (ROTE / k)
growth_prem_k10_x = round(ptbv / th_k10, 2)  # 2.19
growth_prem_k11_x = round(ptbv / th_k11, 2)  # 2.41
growth_prem_25_k10_x = round(ptbv / th_25_k10, 2)  # 1.09
growth_prem_25_k11_x = round(ptbv / th_25_k11, 2)  # 1.20

# Implied EV of physical businesses ex-cash & ex-50-70% strategic inv
net_ex_cash_inv_low_yi = round(mv["quote_and_shares"]["mcap_basic_rmb_yi"] - 1504.36 - 774.7 * 0.70, 1)  # 3397.2
net_ex_cash_inv_high_yi = round(mv["quote_and_shares"]["mcap_basic_rmb_yi"] - 1504.36 - 774.7 * 0.50, 1)  # 3552.1

rm["report_summary_metrics"] = {
    "rev_9m_yoy_pct": rev_9m_yoy_pct,
    "gp_9m_yoy_pct": gp_9m_yoy_pct,
    "core_9m_yoy_pct": core_9m_yoy_pct,
    "op_9m_yoy_pct": op_9m_yoy_pct,
    "npp_9m_yoy_pct": npp_9m_yoy_pct,
    "nonifrs_9m_yoy_pct": nonifrs_9m_yoy_pct,
    "rd_9m_yoy_pct": rd_9m_yoy_pct,
    "rev_q3_yoy_pct": rev_q3_yoy_pct,
    "npp_q3_yoy_pct": npp_q3_yoy_pct,
    "nonifrs_q3_yoy_pct": nonifrs_q3_yoy_pct,
    "core_q3_yoy_pct": core_q3_yoy_pct,
    "gm_9m_pp": gm_9m_pp,
    "core_m_9m_pp": core_m_9m_pp,
    "inet_gm_q3_yoy_pp": inet_gm_q3_yoy_pp,
    "inet_gm_q3_qoq_pp": inet_gm_q3_qoq_pp,
    "phone_gm_q3_qoq_pp": phone_gm_q3_qoq_pp,
    "seg_gp_share_9m26_pct": seg_gp_share_9m26,
    "buyback_ytd_hkd_yi": buyback_ytd_hkd_yi,
    "buyback_ytd_yield_pct": buyback_ytd_yield_pct,
    "buyback_plan_pct": buyback_plan_pct,
    "net_cash_share_mcap_pct": net_cash_share_mcap_pct,
    "dd_52w_yf_pct": dd_52w_yf_pct,
    "dd_52w_hkex_pct": dd_52w_hkex_pct,
    "dd_2025_peak_pct": dd_2025_peak_pct,
    "cash_drop_9m_yi": cash_drop_9m_yi,
    "inv_jump_9m_yi": inv_jump_9m_yi,
    "inv_jump_qoq_yi": inv_jump_qoq_yi,
    "inv_jump_qoq_pct": inv_jump_qoq_pct,
    "inv_jump_9m_pct": inv_jump_9m_pct,
    "borr_growth_pct": borr_growth_pct,
    "pe_nonifrs_ex_sbc_basic_x": pe_nonifrs_ex_sbc_basic_x,
    "pe_core_pretax_diluted_x": pe_core_pretax_diluted_x,
    "pe_core_aftertax_diluted_x": pe_core_aftertax_diluted_x,
    "core_profit_cash_realization_2024fy_x": cpcr_24,
    "core_profit_cash_realization_2025fy_x": cpcr_25,
    "core_profit_cash_realization_2026h1_x": cpcr_26h1,
    "core_profit_cash_realization_2026_9m_x": cpcr_26_9m,
    "growth_prem_k10_x": growth_prem_k10_x,
    "growth_prem_k11_x": growth_prem_k11_x,
    "growth_prem_25_k10_x": growth_prem_25_k10_x,
    "growth_prem_25_k11_x": growth_prem_25_k11_x,
    "implied_ev_ex_cash_inv_low_yi": net_ex_cash_inv_low_yi,
    "implied_ev_ex_cash_inv_high_yi": net_ex_cash_inv_high_yi,
    "post_q3_events": {
        "oct_nov_monthly_deliveries_wan": 5.0,
        "nov_insured_deliveries_wan": 5.16,
        "skynomad_cum_deliveries_wan": 6.0,
        "ai_budget_2026_yi": 160.0,
        "linbin_sale_shares_yi": 1.52,
        "linbin_sale_hkd_yi": 37.88,
        "xiaomi18_base_price_yuan": 5500,
        "consensus_target_low_hkd": 36.16,
        "consensus_target_high_hkd": 36.39,
        "gs_target_hkd": 34.0,
        "citi_target_hkd": 33.2,
        "ms_target_hkd": 35.0,
        "clsa_target_hkd": 35.0,
    },
    "scale_yi_clean": {
        "phone_rev_9m26_yi": round(rm["segments"]["2026_9M"]["smartphone"]["rev_k"] / 1e5, 2),
        "iot_rev_9m26_yi": round(rm["segments"]["2026_9M"]["iot"]["rev_k"] / 1e5, 2),
        "internet_rev_9m26_yi": round(rm["segments"]["2026_9M"]["internet"]["rev_k"] / 1e5, 2),
        "ev_ai_rev_9m26_yi": round(rm["segments"]["2026_9M"]["ev_ai"]["rev_k"] / 1e5, 2),
        "phone_aiot_rev_9m26_yi": round(rm["segments"]["2026_9M"]["phone_aiot"]["rev_k"] / 1e5, 2),
        "phone_gp_9m26_yi": round(rm["segments"]["2026_9M"]["smartphone"]["gp_k"] / 1e5, 2),
        "iot_gp_9m26_yi": round(rm["segments"]["2026_9M"]["iot"]["gp_k"] / 1e5, 2),
        "internet_gp_9m26_yi": round(rm["segments"]["2026_9M"]["internet"]["gp_k"] / 1e5, 2),
        "ev_ai_gp_9m26_yi": round(rm["segments"]["2026_9M"]["ev_ai"]["gp_k"] / 1e5, 2),
        "ev_ai_rev_25fy_yi": round(rm["segments"]["2025FY"]["ev_ai"]["rev_k"] / 1e5, 2),
        "ev_ai_rev_24fy_yi": round(rm["segments"]["2024FY"]["ev_ai"]["rev_k"] / 1e5, 2),
        "ev_ai_rev_q3_26_yi": round(rm["segments"]["2026Q3_standalone"]["ev_ai"]["rev_k"] / 1e5, 2),
        "ev_ai_rev_q3_25_yi": round(rm["segments"]["2025Q3_standalone"]["ev_ai"]["rev_k"] / 1e5, 2),
        "internet_gp_ttm_yi": round((rm["segments"]["2025Q4_standalone"]["internet"]["gp_k"] + rm["segments"]["2026_9M"]["internet"]["gp_k"]) / 1e5, 2),
        "total_assets_26q3_yi": round(rm["balance_sheet_restructure"]["2026Q3"]["total_assets_k"] / 1e5, 2),
        "total_assets_25fy_yi": round(rm["balance_sheet_restructure"]["2025FY"]["total_assets_k"] / 1e5, 2),
        "total_assets_24fy_yi": round(rm["balance_sheet_restructure"]["2024FY"]["total_assets_k"] / 1e5, 2),
        "pure_op_assets_26q3_yi": round(rm["balance_sheet_restructure"]["2026Q3"]["pure_operating_assets_k"] / 1e5, 2),
        "pure_op_assets_25fy_yi": round(rm["balance_sheet_restructure"]["2025FY"]["pure_operating_assets_k"] / 1e5, 2),
        "raw_mat_24fy_yi": round(rm["inventory_analysis"]["2024FY"]["raw_materials_k"] / 1e5, 2),
        "raw_mat_25fy_yi": round(rm["inventory_analysis"]["2025FY"]["raw_materials_k"] / 1e5, 2),
        "raw_mat_26h1_yi": round(rm["inventory_analysis"]["2026H1"]["raw_materials_k"] / 1e5, 2),
        "raw_mat_26q3_yi": round(rm["inventory_analysis"]["2026Q3"]["raw_materials_k"] / 1e5, 2),
        "fg_24fy_yi": round(rm["inventory_analysis"]["2024FY"]["finished_goods_k"] / 1e5, 2),
        "fg_25fy_yi": round(rm["inventory_analysis"]["2025FY"]["finished_goods_k"] / 1e5, 2),
        "fg_26h1_yi": round(rm["inventory_analysis"]["2026H1"]["finished_goods_k"] / 1e5, 2),
        "fg_26q3_yi": round(rm["inventory_analysis"]["2026Q3"]["finished_goods_k"] / 1e5, 2),
        "inv_net_24fy_yi": round(rm["inventory_analysis"]["2024FY"]["net_inventory_k"] / 1e5, 2),
        "inv_net_25fy_yi": round(rm["inventory_analysis"]["2025FY"]["net_inventory_k"] / 1e5, 2),
        "inv_net_26h1_yi": round(rm["inventory_analysis"]["2026H1"]["net_inventory_k"] / 1e5, 2),
        "inv_net_26q3_yi": round(rm["inventory_analysis"]["2026Q3"]["net_inventory_k"] / 1e5, 2),
        "ppe_26q3_yi": 294.90,
        "intangibles_26q3_yi": 108.31,
        "goodwill_yi": 16.97,
        "ocf_24fy_yi": round(rm["cash_flow_detail"]["2024FY"]["ocf_k"] / 1e5, 2),
        "ocf_25fy_yi": round(rm["cash_flow_detail"]["2025FY"]["ocf_k"] / 1e5, 2),
        "ocf_25_9m_yi": round(rm["cash_flow_detail"]["2025_9M"]["ocf_k"] / 1e5, 2),
        "ocf_26h1_yi": round(rm["cash_flow_detail"]["2026H1"]["ocf_k"] / 1e5, 2),
        "ocf_26_9m_yi": round(rm["cash_flow_detail"]["2026_9M"]["ocf_k"] / 1e5, 2),
        "ocf_26q3_yi": round(rm["cash_flow_detail"]["2026Q3_standalone"]["ocf_k"] / 1e5, 2),
        "ocf_26q2_yi": round(rm["cash_flow_detail"]["2026Q2_standalone"]["ocf_m"] / 100.0, 2),
        "ocf_26q1_yi": round(rm["cash_flow_detail"]["2026Q1_standalone_implied_from_h1_minus_q2_m"]["ocf_m"] / 100.0, 2),
        "ocf_ttm_yi": round(rm["cash_flow_detail"]["2026Q3_TTM"]["ocf_k"] / 1e5, 2),
        "icf_24fy_yi": round(rm["cash_flow_detail"]["2024FY"]["icf_k"] / 1e5, 2),
        "icf_25fy_yi": round(rm["cash_flow_detail"]["2025FY"]["icf_k"] / 1e5, 2),
        "icf_26_9m_yi": round(rm["cash_flow_detail"]["2026_9M"]["icf_k"] / 1e5, 2),
        "icf_26q3_yi": round(rm["cash_flow_detail"]["2026Q3_standalone"]["icf_k"] / 1e5, 2),
        "fcf_fin_24fy_yi": round(rm["cash_flow_detail"]["2024FY"]["fcf_k"] / 1e5, 2),
        "fcf_fin_25fy_yi": round(rm["cash_flow_detail"]["2025FY"]["fcf_k"] / 1e5, 2),
        "fcf_fin_26_9m_yi": round(rm["cash_flow_detail"]["2026_9M"]["fcf_k"] / 1e5, 2),
        "fcf_fin_26q3_yi": round(rm["cash_flow_detail"]["2026Q3_standalone"]["fcf_k"] / 1e5, 2),
        "free_cf_24fy_yi": round(rm["cash_flow_detail"]["2024FY"]["free_cash_flow_k"] / 1e5, 2),
        "free_cf_25fy_yi": round(rm["cash_flow_detail"]["2025FY"]["free_cash_flow_k"] / 1e5, 2),
        "free_cf_26h1_yi": round(rm["cash_flow_detail"]["2026H1"]["free_cash_flow_k"] / 1e5, 2),
        "capex_cash_24fy_yi": round(rm["cash_flow_detail"]["2024FY"]["capex_cash_k"] / 1e5, 2),
        "capex_cash_25fy_yi": round(rm["cash_flow_detail"]["2025FY"]["capex_cash_k"] / 1e5, 2),
        "capex_cash_26h1_yi": round(rm["cash_flow_detail"]["2026H1"]["capex_cash_k"] / 1e5, 2),
        "buyback_26_to_nov19_hkd_yi": round(rm["sbc_and_buyback"]["2026_9M_to_lpd_buyback_hkd_m"] / 100.0, 2),
        "buyback_26h1_rmb_yi": round(rm["sbc_and_buyback"]["2026H1_buyback_cash_paid_k"] / 1e5, 2),
        "buyback_25fy_rmb_yi": round(rm["sbc_and_buyback"]["2025FY_buyback_cash_paid_k"] / 1e5, 2),
        "placing_25fy_rmb_yi": round(rm["sbc_and_buyback"]["2025FY_placing_proceeds_k"] / 1e5, 2),
    },
}

(BASE / "report_metrics.json").write_text(json.dumps(rm, ensure_ascii=False, indent=2), encoding="utf-8")
print("Merged report_metrics.json successfully!")
print(json.dumps(rm["report_summary_metrics"], ensure_ascii=False, indent=2))
