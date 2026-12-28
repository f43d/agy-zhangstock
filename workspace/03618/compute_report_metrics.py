#!/usr/bin/env python3
"""Deterministic report-level metrics calculator for 03618.HK (CQRCB, 2026Q3)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
verified = json.loads((ROOT / "verified_metrics.json").read_text(encoding="utf-8"))
quotes = json.loads((ROOT / "market_quotes.json").read_text(encoding="utf-8"))

periods = {p["period_id"]: p for p in verified["periods_verified"]}
mv = verified["market_valuation"]
tq = mv["target_quote"]

# Exchange rates & prices from verified_metrics.json (market_valuation)
hkd_per_usd = mv["fx_rates"]["HKD=X"]  # 7.8381
cny_per_usd = mv["fx_rates"]["CNY=X"]  # 6.6832
hkd_per_rmb = hkd_per_usd / cny_per_usd  # ~1.172806
rmb_per_hkd = cny_per_usd / hkd_per_usd  # ~0.852656

price_hkd = tq["close_price"]  # 6.72
price_rmb = round(price_hkd * rmb_per_hkd, 4)
a_price_rmb = 7.19
ah_premium_pct = round((a_price_rmb / price_rmb - 1.0) * 100.0, 2)

# Share count & book value (2026Q3, both in 億 / 1e8 units)
shares_yi = 113.57  # 113.57 億股 (A 88.44 + H 25.13)
p26q3 = periods["2026Q3"]
p26h1 = periods["2026H1"]
p25fy = periods["2025FY"]
p24fy = periods["2024FY"]

# Full-cycle dividend (2025 final 0.11755 + 2026 interim 0.21575)
dps_2025_final_rmb = 0.11755
dps_2026_interim_rmb = 0.21575
dps_full_cycle_rmb = round(dps_2025_final_rmb + dps_2026_interim_rmb, 5)  # 0.33330
dps_full_cycle_hkd = round(dps_full_cycle_rmb * hkd_per_rmb, 4)  # 0.3909
true_div_yield_pct = round(dps_full_cycle_hkd / price_hkd * 100.0, 2)  # 5.82%
rf_10y_pct = mv["benchmark_rf_10y"]["yield_pct"]  # 5.028%
true_div_spread_bps = round((true_div_yield_pct - rf_10y_pct) * 100.0, 1)  # +79.2 bps

# Book value & TBV per share (2026Q3, RMB)
raw_data = json.loads((ROOT / "raw_extracted.json").read_text(encoding="utf-8"))
raw_periods = {p["period_id"]: p for p in raw_data["periods"]}
eq_parent_26q3_yi = round(raw_periods["2026Q3"]["balance_sheet"]["equity_parent"] / 1e5, 2)  # RMB thousand / 1e5 = 億元 (1464.56)
at1_26q3_yi = 19.99  # 億元 (after Aug 2026 40億 redemption)
ord_equity_26q3_yi = round(eq_parent_26q3_yi - at1_26q3_yi, 2)  # 1444.57 億
goodwill_intangible_yi = 7.39  # 商譽 4.40 億 + 無形資產 ~2.99 億 (0.51% of TCE)
tce_26q3_yi = 1437.18  # from forensic_findings.md
bvps_rmb = round(ord_equity_26q3_yi / shares_yi, 2)  # 12.72 RMB
tbvps_rmb = round(tce_26q3_yi / shares_yi, 2)  # 12.65 RMB
bvps_hkd = round(bvps_rmb * hkd_per_rmb, 2)  # 14.92 HKD
tbvps_hkd = round(tbvps_rmb * hkd_per_rmb, 2)  # 14.84 HKD
pb_calc = round(price_hkd / bvps_hkd, 3)  # 0.450x
ptbv_calc = round(price_hkd / tbvps_hkd, 3)  # 0.453x

# Economic profit sanity anchor (Antill & Lee §8.1): Fair P/B ≈ ROAE / k (zero growth)
# Using k = 10.5% (bank cost of equity 10-11% midpoint)
roae_26q3_ann = 10.94  # %
roe_ttm_yahoo = 9.20   # %
k_bank_pct = 10.50
fair_pb_roae = round(roae_26q3_ann / k_bank_pct, 2)  # 1.04x
fair_pb_ttm = round(roe_ttm_yahoo / k_bank_pct, 2)   # 0.88x
implied_k_at_pb = round(roae_26q3_ann / 0.45, 2)     # 24.31% implied CoE or deep risk discount
market_growth_multiple = round(0.45 / fair_pb_roae, 2)  # 0.43x (discount, NOT growth premium)

# Scenario valuation (Bear / Base / Bull P/B multiples applied to BVPS HK$14.92)
scenarios = {
    "bear": {
        "pb": 0.35,
        "price_hkd": round(0.35 * bvps_hkd, 2),
        "upside_pct": round((0.35 * bvps_hkd / price_hkd - 1.0) * 100.0, 1),
        "implied_div_yield_pct": round(dps_full_cycle_hkd / (0.35 * bvps_hkd) * 100.0, 2),
        "assumption": "零售不良與關注遷徙率惡化、撥備覆蓋率跌破 330% 或證監會整改受阻，估值回撤至區域同業下沿（0.35 倍市賬率）"
    },
    "base": {
        "pb": 0.48,
        "price_hkd": round(0.48 * bvps_hkd, 2),
        "upside_pct": round((0.48 * bvps_hkd / price_hkd - 1.0) * 100.0, 1),
        "implied_div_yield_pct": round(dps_full_cycle_hkd / (0.48 * bvps_hkd) * 100.0, 2),
        "assumption": "董事會如期換屆整改驗收通過、NIM 穩守 1.60% 以上、關注遷徙率回落至 <25%，估值溫和修復至 0.48 倍市賬率"
    },
    "bull": {
        "pb": 0.56,
        "price_hkd": round(0.56 * bvps_hkd, 2),
        "upside_pct": round((0.56 * bvps_hkd / price_hkd - 1.0) * 100.0, 1),
        "implied_div_yield_pct": round(dps_full_cycle_hkd / (0.56 * bvps_hkd) * 100.0, 2),
        "assumption": "消費貸不良見頂、化債落地帶動區域風險溢價收窄，H 股向 A 股估值（0.565 倍）靠攏"
    }
}

# Buy trigger price at 0.38x P/B
buy_trigger_pb = 0.38
buy_trigger_hkd = round(buy_trigger_pb * bvps_hkd, 2)  # 5.67 HKD
buy_trigger_yield_pct = round(dps_full_cycle_hkd / buy_trigger_hkd * 100.0, 2)  # 6.89%

# Stress CET1 (+100bp OCI impact -123.21 億 -> -107.8 bps on H1 12.33% = 11.25%; on Q3 12.53% ~ 11.45%)
cet1_26q3 = 12.53
cet1_26h1 = 12.33
cet1_stress_h1 = round(cet1_26h1 - 1.078, 2)  # 11.25% (forensic notes 11.26% from unrounded)
cet1_stress_q3 = round(cet1_26q3 - 1.078, 2)  # 11.45%

report_metrics = {
    "meta": {
        "code": "03618",
        "company": "重慶農村商業銀行",
        "period": "2026Q3",
        "price_date": "2026-12-28",
        "hkd_per_rmb": round(hkd_per_rmb, 4),
        "rmb_per_hkd": round(rmb_per_hkd, 4)
    },
    "valuation_and_dividend": {
        "price_hkd": price_hkd,
        "price_rmb": price_rmb,
        "a_price_rmb": a_price_rmb,
        "ah_premium_pct": ah_premium_pct,
        "market_cap_hkd_billion": round(tq["market_cap"] / 1e8, 2),
        "shares_yi": shares_yi,
        "bvps_rmb": bvps_rmb,
        "tbvps_rmb": tbvps_rmb,
        "bvps_hkd": bvps_hkd,
        "tbvps_hkd": tbvps_hkd,
        "pb_yahoo": tq["pb"],
        "pb_calc": pb_calc,
        "ptbv_calc": ptbv_calc,
        "pe_trailing": tq["pe_ttm"],
        "pe_forward": tq["pe_forward"],
        "dps_2025_final_rmb": dps_2025_final_rmb,
        "dps_2026_interim_rmb": dps_2026_interim_rmb,
        "dps_full_cycle_rmb": dps_full_cycle_rmb,
        "dps_full_cycle_hkd": dps_full_cycle_hkd,
        "yahoo_ttm_div_yield_pct": mv["dividend_yield_spread"]["target_dividend_yield_pct"],
        "yahoo_div_spread_bps": mv["dividend_yield_spread"]["dividend_yield_spread_bps"],
        "true_div_yield_pct": true_div_yield_pct,
        "rf_10y_pct": rf_10y_pct,
        "true_div_spread_bps": true_div_spread_bps,
        "buy_trigger_pb": buy_trigger_pb,
        "buy_trigger_hkd": buy_trigger_hkd,
        "buy_trigger_yield_pct": buy_trigger_yield_pct
    },
    "economic_profit_anchor": {
        "roae_26q3_ann_pct": roae_26q3_ann,
        "roe_ttm_yahoo_pct": roe_ttm_yahoo,
        "cost_of_equity_pct": k_bank_pct,
        "fair_pb_roae_zero_growth": fair_pb_roae,
        "fair_pb_ttm_zero_growth": fair_pb_ttm,
        "market_pb_to_fair_pb_ratio": market_growth_multiple,
        "implied_cost_of_equity_pct": implied_k_at_pb
    },
    "stress_and_capital": {
        "cet1_26q3_pct": cet1_26q3,
        "cet1_26h1_pct": cet1_26h1,
        "oci_shock_100bp_rmb_billion": -123.21,
        "cet1_shock_100bp_bps": -107.8,
        "cet1_after_100bp_h1_pct": 11.26,
        "cet1_after_100bp_q3_pct": cet1_stress_q3
    },
    "scenarios": scenarios,
    "scorecard": {
        "total_score": 70,
        "blinded_band": "65–72（中樞 67）",
        "grade": "B+",
        "dimensions": [
            {"name": "生息資產與負債格局", "score": 16, "max": 20, "pct": 80},
            {"name": "信貸資產質量五維", "score": 16, "max": 25, "pct": 64},
            {"name": "撥備厚實度與排雷", "score": 14, "max": 20, "pct": 70},
            {"name": "盈利結構與 NIM 質量", "score": 11, "max": 15, "pct": 73},
            {"name": "資本質量、8A 與治理", "score": 13, "max": 20, "pct": 65}
        ]
    }
}

out_path = ROOT / "report_metrics.json"
out_path.write_text(json.dumps(report_metrics, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(report_metrics, ensure_ascii=False, indent=2))
