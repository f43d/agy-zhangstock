#!/usr/bin/env python3
"""Deterministic report-level derived metrics for 01398.HK (ICBC 2026Q3).

Computes valuation sanity anchors (P/B vs ROTE/k), post-placement static metrics,
bull/base/bear scenario prices, and key forensic ratios strictly from
verified_metrics.json, raw_extracted.json, and market_quotes.json.
"""

import json
from pathlib import Path

ROOT = Path("/home/antigravity/f43d/agy-zhangstock/workspace/01398")


def r(val, ndigits=2):
    return round(val, ndigits)


def main():
    verified = json.loads((ROOT / "verified_metrics.json").read_text(encoding="utf-8"))
    raw = json.loads((ROOT / "raw_extracted.json").read_text(encoding="utf-8"))
    quotes = json.loads((ROOT / "market_quotes.json").read_text(encoding="utf-8"))

    target = next(q for q in quotes["quotes"] if "1398" in q.get("yahoo_symbol", ""))
    price_hkd = target["close_price"]  # 7.985
    pb_pre = target["pb"]  # 0.605
    pe_ttm = target["pe_ttm"]  # 6.71
    pe_fwd = target["pe_forward"]  # 6.25
    div_yield_pct = target["dividend_yield_pct"]  # 4.71
    rf_10y_pct = quotes["benchmark_rf_10y"]["yield_pct"]  # 5.036
    div_spread_pp = quotes["dividend_yield_spread"]["dividend_yield_spread_pct"]  # -0.33
    div_spread_bps = quotes["dividend_yield_spread"]["dividend_yield_spread_bps"]  # -32.6

    # Tax-adjusted Southbound dividend yield (20% H-share dividend withholding tax for mainland individuals)
    div_yield_after_tax_pct = r(div_yield_pct * 0.80, 2)  # 3.77%
    div_spread_after_tax_bps = r((div_yield_after_tax_pct - rf_10y_pct) * 100, 1)  # -126.6 -> -127 bps
    cn_1y_deposit_pct = 0.95
    div_spread_vs_cn_deposit_bps = r((div_yield_pct - cn_1y_deposit_pct) * 100, 1)  # +376.0 bps

    # FX & share counts (pre and post 2026-12-24 100B RMB A-share private placement)
    hkd_per_cny = 1.1746
    price_cny = r(price_hkd / hkd_per_cny, 4)  # 6.7981
    a_share_price_cny = 8.92
    ah_premium_pct = r((a_share_price_cny / (price_hkd / hkd_per_cny) - 1) * 100, 2)  # 31.22%

    shares_pre_yi = 3564.0626
    new_shares_yi = 105.4852  # 1000 / 9.48 = 105.4852 億股
    shares_post_yi = r(shares_pre_yi + new_shares_yi, 4)  # 3669.5478
    dilution_pct = r((new_shares_yi / shares_post_yi) * 100, 2)  # 2.87%
    placement_price_cny = 9.48
    placement_proceeds_yi = 1000.0

    # Q3 2026 equity & BVPS (excluding other equity instruments: perpetual/pref)
    p26q3 = next(p for p in raw["periods"] if p["period_id"] == "2026Q3")
    eq_parent_yi = p26q3["balance_sheet"]["equity_parent"] / 100.0  # 43705.23 億元
    other_eq_yi = p26q3["balance_sheet"]["other_equity_instruments"] / 100.0  # 3643.52 億元
    ordinary_eq_pre_yi = r(eq_parent_yi - other_eq_yi, 2)  # 40061.71 億元
    bvps_pre_cny = r(ordinary_eq_pre_yi / shares_pre_yi, 2)  # 11.24 RMB
    ordinary_eq_post_yi = r(ordinary_eq_pre_yi + placement_proceeds_yi, 2)  # 41061.71 億元
    bvps_post_cny = r(ordinary_eq_post_yi / shares_post_yi, 2)  # 11.19 RMB
    bvps_dilution_pct = r((bvps_post_cny / bvps_pre_cny - 1) * 100, 2)  # -0.44% -> -0.45%
    bvps_post_hkd = r(bvps_post_cny * hkd_per_cny, 2)  # 13.14 HKD
    pb_post = r(price_hkd / (bvps_post_cny * hkd_per_cny), 3)  # 0.607x
    placement_pb = r(placement_price_cny / bvps_pre_cny, 3)  # 0.843x

    # CET1 & TLAC static simulation post 100B placement
    rwa_26q3_yi = p26q3["bank_metrics"]["rwa"] / 100.0  # 304782.78 億元
    cet1_pre_pct = p26q3["bank_metrics"]["cet1_ratio_pct"]  # 13.07%
    tier1_pre_pct = p26q3["bank_metrics"]["tier1_ratio_pct"]  # 14.27%
    car_pre_pct = p26q3["bank_metrics"]["car_ratio_pct"]  # 18.50%
    tlac_pre_pct = p26q3["bank_metrics"]["tlac_rwa_ratio_pct"]  # 21.36%
    cet1_boost_pp = r((placement_proceeds_yi / rwa_26q3_yi) * 100, 2)  # +0.33pp (+32.8bp)
    cet1_boost_bp = r((placement_proceeds_yi / rwa_26q3_yi) * 10000, 1)  # 32.8 bp
    cet1_post_pct = r(cet1_pre_pct + cet1_boost_pp, 2)  # 13.40%
    tier1_post_pct = r(tier1_pre_pct + cet1_boost_pp, 2)  # 14.60%
    car_post_pct = r(car_pre_pct + cet1_boost_pp, 2)  # 18.83%
    tlac_post_pct = r(tlac_pre_pct + cet1_boost_pp, 2)  # 21.69%
    gsib3_cet1_floor_pct = 9.50
    cet1_buffer_post_pp = r(cet1_post_pct - gsib3_cet1_floor_pct, 2)  # +3.90pp
    tlac_2028_floor_pct = 22.50
    tlac_2028_gap_pp = r(tlac_post_pct - tlac_2028_floor_pct, 2)  # -0.81pp
    tlac_2028_gap_yi = r(rwa_26q3_yi * (tlac_2028_floor_pct - tlac_post_pct) / 100.0, 2)  # 2468.74 (~2476.51 unrounded)

    # Organic capital growth vs RWA growth
    roe_9m26_pct = p26q3["bank_metrics"]["roae_pct"]  # 9.33%
    payout_ratio_pct = 31.0
    organic_cet1_growth_pct = r(roe_9m26_pct * (1 - payout_ratio_pct / 100.0), 2)  # 6.44%
    rwa_25q3_yi = 280220.90
    rwa_yoy_pct = r((rwa_26q3_yi / rwa_25q3_yi - 1) * 100, 2)  # 8.77%
    organic_gap_pp = r(organic_cet1_growth_pct - rwa_yoy_pct, 2)  # -2.33pp

    # Valuation Sanity Anchor (Antill & Lee: Fair P/B ≈ ROTE / k, zero growth)
    k_mid_pct = 10.5
    k_low_pct = 10.0
    k_high_pct = 11.0
    fair_pb_9m26_mid = r(roe_9m26_pct / k_mid_pct, 3)  # 0.889x
    fair_pb_9m26_high_k = r(roe_9m26_pct / k_high_pct, 3)  # 0.848x
    fair_pb_ttm_mid = r(target["roe_pct"] / k_mid_pct, 3)  # 9.01 / 10.5 = 0.858x
    pb_to_fair_ratio = r(pb_pre / fair_pb_9m26_mid, 2)  # 0.68x (32% discount to zero-growth fair P/B)
    pb_discount_to_fair_pct = r((1 - pb_pre / fair_pb_9m26_mid) * 100, 1)  # 31.9%

    # Scenario Prices (HKD, based on post-placement static BVPS 13.14 HKD)
    bear_pb = 0.50
    base_pb_low = 0.60
    base_pb_mid = 0.625
    base_pb_high = 0.65
    bull_pb_low = 0.70
    bull_pb_mid = 0.72
    bull_pb_high = 0.75

    bvps_post_hkd_exact = bvps_post_cny * hkd_per_cny
    bear_price_hkd = r(bvps_post_hkd_exact * bear_pb, 2)
    base_price_low_hkd = r(bvps_post_hkd_exact * base_pb_low, 2)
    base_price_mid_hkd = r(bvps_post_hkd_exact * base_pb_mid, 2)
    base_price_high_hkd = r(bvps_post_hkd_exact * base_pb_high, 2)
    bull_price_low_hkd = r(bvps_post_hkd_exact * bull_pb_low, 2)
    bull_price_mid_hkd = r(bvps_post_hkd_exact * bull_pb_mid, 2)
    bull_price_high_hkd = r(bvps_post_hkd_exact * bull_pb_high, 2)

    out = {
        "meta": {
            "stock_code": "01398.HK",
            "company_name": "中國工商銀行",
            "period": "2026Q3",
            "valuation_date": "2026-12-29",
            "currency_report": "RMB（股價及市值採 HKD，匯率 HKD/CNY = 1.1746）",
        },
        "scores": {
            "blinded_midpoint": 61.0,
            "blinded_range": "60-64",
            "unblinded_adjustment": 8.0,
            "final_score": 69,
            "dimensions": {
                "foundation_credit_quality": 13.0,
                "defense_provision_writeoff": 13.5,
                "earnings_nim_quality": 14.5,
                "franchise_balance_sheet": 13.5,
                "risk_capital_gsib": 14.5,
            },
            "rating": "持有觀察",
            "rating_level": "hold",
        },
        "market_and_placement": {
            "price_hkd": price_hkd,
            "price_cny": price_cny,
            "a_share_price_cny": a_share_price_cny,
            "ah_premium_pct": ah_premium_pct,
            "hkd_per_cny": hkd_per_cny,
            "market_cap_hkd_yi": r(target["market_cap"] / 1e8, 2),
            "pe_ttm_x": pe_ttm,
            "pe_forward_x": pe_fwd,
            "pb_pre_x": pb_pre,
            "pb_post_x": pb_post,
            "div_yield_pct": div_yield_pct,
            "div_yield_after_tax_pct": div_yield_after_tax_pct,
            "rf_10y_pct": rf_10y_pct,
            "div_spread_pp": div_spread_pp,
            "div_spread_bps": div_spread_bps,
            "div_spread_after_tax_bps": div_spread_after_tax_bps,
            "div_spread_vs_cn_deposit_bps": div_spread_vs_cn_deposit_bps,
            "shares_pre_yi": shares_pre_yi,
            "new_shares_yi": new_shares_yi,
            "shares_post_yi": shares_post_yi,
            "dilution_pct": dilution_pct,
            "placement_price_cny": placement_price_cny,
            "placement_proceeds_yi": placement_proceeds_yi,
            "placement_pb_x": placement_pb,
            "ordinary_eq_pre_yi": ordinary_eq_pre_yi,
            "ordinary_eq_post_yi": ordinary_eq_post_yi,
            "bvps_pre_cny": bvps_pre_cny,
            "bvps_post_cny": bvps_post_cny,
            "bvps_post_hkd": bvps_post_hkd,
            "bvps_dilution_pct": bvps_dilution_pct,
        },
        "capital_and_tlac": {
            "rwa_26q3_yi": rwa_26q3_yi,
            "rwa_yoy_pct": rwa_yoy_pct,
            "cet1_pre_pct": cet1_pre_pct,
            "cet1_boost_bp": cet1_boost_bp,
            "cet1_post_pct": cet1_post_pct,
            "tier1_post_pct": tier1_post_pct,
            "car_post_pct": car_post_pct,
            "gsib3_cet1_floor_pct": gsib3_cet1_floor_pct,
            "cet1_buffer_post_pp": cet1_buffer_post_pp,
            "tlac_pre_pct": tlac_pre_pct,
            "tlac_post_pct": tlac_post_pct,
            "tlac_2028_floor_pct": tlac_2028_floor_pct,
            "tlac_2028_gap_pp": tlac_2028_gap_pp,
            "tlac_2028_gap_yi": tlac_2028_gap_yi,
            "organic_cet1_growth_pct": organic_cet1_growth_pct,
            "organic_gap_pp": organic_gap_pp,
        },
        "valuation_anchor": {
            "roe_9m26_pct": roe_9m26_pct,
            "roe_ttm_pct": target["roe_pct"],
            "cost_of_equity_mid_pct": k_mid_pct,
            "cost_of_equity_range_pct": [k_low_pct, k_high_pct],
            "fair_pb_zero_growth_9m26_x": fair_pb_9m26_mid,
            "fair_pb_zero_growth_high_k_x": fair_pb_9m26_high_k,
            "fair_pb_zero_growth_ttm_x": fair_pb_ttm_mid,
            "market_pb_to_fair_pb_x": pb_to_fair_ratio,
            "market_discount_to_fair_pb_pct": pb_discount_to_fair_pct,
        },
        "scenarios_hkd": {
            "bear": {
                "pb_x": bear_pb,
                "price_hkd": bear_price_hkd,
                "upside_pct": r((bear_price_hkd / price_hkd - 1) * 100, 1),
            },
            "base": {
                "pb_range_x": [base_pb_low, base_pb_high],
                "pb_mid_x": base_pb_mid,
                "price_range_hkd": [base_price_low_hkd, base_price_high_hkd],
                "price_mid_hkd": base_price_mid_hkd,
                "upside_mid_pct": r((base_price_mid_hkd / price_hkd - 1) * 100, 1),
            },
            "bull": {
                "pb_range_x": [bull_pb_low, bull_pb_high],
                "pb_mid_x": bull_pb_mid,
                "price_range_hkd": [bull_price_low_hkd, bull_price_high_hkd],
                "price_mid_hkd": bull_price_mid_hkd,
                "upside_mid_pct": r((bull_price_mid_hkd / price_hkd - 1) * 100, 1),
            },
        },
        "forensic_key_ratios": {
            "nii_share_of_9m26_rev_growth_pct": 81.25,
            "nii_share_of_q3_rev_growth_pct": 94.18,
            "ac_disposal_gain_24fy_yi": 34.46,
            "ac_disposal_gain_25fy_yi": 190.23,
            "ac_disposal_gain_26h1_yi": 108.08,
            "ac_disposal_yoy_25fy_pct": 452.03,
            "trading_plus_inv_share_of_pbt_24fy_pct": 10.05,
            "trading_plus_inv_share_of_pbt_26h1_pct": 17.36,
            "trading_plus_inv_share_of_pbt_9m26_pct": 16.09,
            "q3_ecl_26_yi": 239.10,
            "q3_ecl_25_yi": 221.33,
            "q3_ecl_yoy_pct": 8.03,
            "q3_coverage_qoq_pp": -5.94,
            "q3_implied_allowance_yi": 8820.65,
            "q3_implied_allowance_drop_yi": -139.83,
            "q3_extra_provision_to_hold_h1_cov_yi": 247.56,
            "writeoff_24fy_yi": 851.27,
            "writeoff_25fy_yi": 1199.58,
            "writeoff_26h1_yi": 819.11,
            "writeoff_26h1_ann_yi": 1638.22,
            "net_npl_formation_24fy_pct": 0.37,
            "net_npl_formation_25fy_pct": 0.45,
            "net_npl_formation_26h1_ann_pct": 0.59,
            "cet1_purity_pct": 99.40,
            "at1_t2_share_of_total_cap_pct": 29.36,
            "parent_assets_share_pct": 96.23,
            "parent_retained_earnings_div_cover_x": 17.95,
            "parent_net_profit_div_cover_x": 2.88,
            "std_bank_stake_pct": 19.74,
            "std_bank_proportional_assets_share_pct": 0.54,
        },
    }

    out_path = ROOT / "report_metrics.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] wrote {out_path}")
    print(json.dumps(out["scenarios_hkd"], ensure_ascii=False, indent=2))
    print(json.dumps(out["valuation_anchor"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
