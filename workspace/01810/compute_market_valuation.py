#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
compute_market_valuation.py — 小米集團－Ｗ (01810.HK) 市場估值、歷史分位、同業對標與 SOTP 情景計算腳本
嚴格讀取 workspace/01810/market_quotes.json、verified_metrics.json、report_metrics.json，
並整合 HKEX 最新披露股本（2026-12-11）與 yfinance 同業/歷史數據，輸出 market_valuation.json。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
quotes = json.loads((ROOT / "market_quotes.json").read_text(encoding="utf-8"))
verified = json.loads((ROOT / "verified_metrics.json").read_text(encoding="utf-8"))
report = json.loads((ROOT / "report_metrics.json").read_text(encoding="utf-8"))

# 1. FX & Price Snapshot (2026-12-22 from market_quotes.json)
hkd_per_usd = quotes["fx_rates"]["HKD=X"]   # 7.8334
cny_per_usd = quotes["fx_rates"]["CNY=X"]   # 6.7070
cny_per_hkd = cny_per_usd / hkd_per_usd     # 0.856205
hkd_per_cny = hkd_per_usd / cny_per_usd     # 1.167944

q_1810 = next(x for x in quotes["quotes"] if x["yahoo_symbol"] == "1810.HK")
price_hkd = q_1810["close_price"]          # 24.70
as_of_date = q_1810["as_of_date"]          # 2026-12-22

# 2. Share Count Calibration (WVR trap fix)
# HKEX Official Quote as of 2026-12-11 (excl. treasury shares)
shares_class_a = 4_419_197_866
shares_class_b = 21_321_963_691
shares_basic_hkex = shares_class_a + shares_class_b  # 25,741,161,557

# Dilution items:
# - 2026Q3 weighted diluted RSU & options adjustment: 540,716,000 shares (2026Q3 PDF p.41)
# - 2026H1 total unvested RSU/options pool (Note 26): Pre-IPO 129.50M + 2018 Opt 115.70M + 2018 RSU 131.91M + 2023 RSU 422.76M = 799.88M
# - Convertible Bonds (2027 zero-coupon, USD 797.6M outstanding @ HKD 36.74 conversion price -> 170.06M shares, currently deep OTM)
rsu_opt_dilutive_q3 = 540_716_000
shares_diluted_core = shares_basic_hkex + rsu_opt_dilutive_q3  # 26,281,877,557
cb_usd = 797_600_000
cb_conv_price_hkd = 36.74
cb_potential_shares = round(cb_usd * hkd_per_usd / cb_conv_price_hkd)  # 170,058,284
shares_fully_diluted_incl_otm_cb = shares_diluted_core + cb_potential_shares

# Market Cap
mcap_basic_hkd = shares_basic_hkex * price_hkd
mcap_basic_rmb = mcap_basic_hkd * cny_per_hkd
mcap_basic_usd = mcap_basic_hkd / hkd_per_usd

mcap_diluted_hkd = shares_diluted_core * price_hkd
mcap_diluted_rmb = mcap_diluted_hkd * cny_per_hkd

# 3. Financial Numerators / Denominators (from report_metrics.json & verified_metrics.json, in RMB yuan)
inc_ttm = report["income_quality"]["2026Q3_TTM"]
bs_26q3 = report["balance_sheet_restructure"]["2026Q3"]
cd_26q3 = report["cash_and_debt"]["2026Q3"]
cd_26h1 = report["cash_and_debt"]["2026H1"]

rev_ttm_rmb = inc_ttm["revenue_k"] * 1000.0
gp_ttm_rmb = inc_ttm["gross_profit_k"] * 1000.0
pure_core_profit_pretax_rmb = inc_ttm["pure_operating_core_profit_k"] * 1000.0
eff_tax_rate = inc_ttm["effective_tax_rate_pct"] / 100.0
pure_core_profit_aftertax_rmb = pure_core_profit_pretax_rmb * (1.0 - eff_tax_rate)
core_profit_incl_fin_rmb = inc_ttm["core_profit_incl_net_fin_k"] * 1000.0
op_ttm_rmb = inc_ttm["operating_profit_k"] * 1000.0
npp_ttm_rmb = inc_ttm["net_profit_parent_k"] * 1000.0
non_ifrs_ttm_rmb = inc_ttm["non_ifrs_adjusted_net_profit_k"] * 1000.0
sbc_ttm_rmb = inc_ttm["sbc_expense_k"] * 1000.0

eq_parent_26q3_rmb = bs_26q3["equity_parent_k"] * 1000.0
goodwill_26q3_rmb = bs_26q3["goodwill_k"] * 1000.0
tbv_26q3_rmb = eq_parent_26q3_rmb - goodwill_26q3_rmb
nci_26q3_rmb = 120_266 * 1000.0  # 2026Q3 BS p.35

# EV Bridge (RMB)
borrowings_26q3_rmb = cd_26q3["borrowings_total_k"] * 1000.0  # 45,453,711k
lease_26h1_rmb = cd_26h1["lease_liabilities_total_k"] * 1000.0  # 5,040,762k (latest disclosed)
investor_liab_26h1_rmb = 14_232_160 * 1000.0  # 2026H1 Note 27

broad_cash_wm_26q3_rmb = cd_26q3["bs_broad_cash_and_wm_k"] * 1000.0  # 205,164,732k
restricted_cash_26q3_rmb = cd_26q3["restricted_cash_k"] * 1000.0        # 4,234,142k
unrestricted_broad_cash_rmb = broad_cash_wm_26q3_rmb - restricted_cash_26q3_rmb  # 200,930,590k
unrestricted_narrow_cash_rmb = cd_26q3["cash_and_equivalents_k"] * 1000.0       # 38,442,969k

# EV (Broad Unrestricted Cash & WM basis, standard)
ev_broad_rmb = mcap_basic_rmb + borrowings_26q3_rmb + lease_26h1_rmb + nci_26q3_rmb - unrestricted_broad_cash_rmb
# EV (Broad + Investor Liabilities as debt-like)
ev_broad_incl_inv_liab_rmb = ev_broad_rmb + investor_liab_26h1_rmb
# EV (Narrow Unrestricted Cash only)
ev_narrow_rmb = mcap_basic_rmb + borrowings_26q3_rmb + lease_26h1_rmb + nci_26q3_rmb - unrestricted_narrow_cash_rmb

# Multiples
pe_ttm_gaap_basic = mcap_basic_rmb / npp_ttm_rmb
pe_ttm_gaap_diluted = mcap_diluted_rmb / npp_ttm_rmb
pe_ttm_non_ifrs_basic = mcap_basic_rmb / non_ifrs_ttm_rmb
pe_ttm_non_ifrs_diluted = mcap_diluted_rmb / non_ifrs_ttm_rmb
pe_core_pretax_basic = mcap_basic_rmb / pure_core_profit_pretax_rmb
pe_core_aftertax_basic = mcap_basic_rmb / pure_core_profit_aftertax_rmb

pb_basic = mcap_basic_rmb / eq_parent_26q3_rmb
pb_diluted = mcap_diluted_rmb / eq_parent_26q3_rmb
ptbv_basic = mcap_basic_rmb / tbv_26q3_rmb
ps_ttm_basic = mcap_basic_rmb / rev_ttm_rmb

ev_sales_broad = ev_broad_rmb / rev_ttm_rmb
ev_core_profit_broad = ev_broad_rmb / pure_core_profit_pretax_rmb
ev_op_broad = ev_broad_rmb / op_ttm_rmb
ev_sales_narrow = ev_narrow_rmb / rev_ttm_rmb
ev_core_profit_narrow = ev_narrow_rmb / pure_core_profit_pretax_rmb

# Antill & Lee §8.1 Economic Profit Anchor (P/TBV vs ROTE/k)
eq_25fy_rmb = report["five_year"]["2025"]["eq_parent_k"] * 1000.0
tbv_25fy_rmb = eq_25fy_rmb - goodwill_26q3_rmb
avg_eq_rmb = (eq_25fy_rmb + eq_parent_26q3_rmb) / 2.0
avg_tbv_rmb = (tbv_25fy_rmb + tbv_26q3_rmb) / 2.0
roe_ttm_avg = npp_ttm_rmb / avg_eq_rmb
rote_ttm_avg = npp_ttm_rmb / avg_tbv_rmb
rote_ttm_end = npp_ttm_rmb / tbv_26q3_rmb
rote_non_ifrs_avg = non_ifrs_ttm_rmb / avg_tbv_rmb

eq_24fy_rmb = report["five_year"]["2024"]["eq_parent_k"] * 1000.0
tbv_24fy_rmb = eq_24fy_rmb - goodwill_26q3_rmb
npp_25fy_rmb = report["five_year"]["2025"]["npp_k"] * 1000.0
rote_25fy_avg = npp_25fy_rmb / ((tbv_24fy_rmb + tbv_25fy_rmb) / 2.0)

antill_lee = {
    "roe_ttm_avg_pct": round(roe_ttm_avg * 100, 2),
    "rote_ttm_avg_pct": round(rote_ttm_avg * 100, 2),
    "rote_ttm_end_pct": round(rote_ttm_end * 100, 2),
    "rote_non_ifrs_avg_pct": round(rote_non_ifrs_avg * 100, 2),
    "rote_25fy_peak_pct": round(rote_25fy_avg * 100, 2),
    "ptbv_actual_x": round(ptbv_basic, 3),
    "theoretical_ptbv_k10_ttm": round(rote_ttm_avg / 0.10, 3),
    "theoretical_ptbv_k11_ttm": round(rote_ttm_avg / 0.11, 3),
    "theoretical_ptbv_k10_25fy": round(rote_25fy_avg / 0.10, 3),
    "theoretical_ptbv_k11_25fy": round(rote_25fy_avg / 0.11, 3),
}

# 4. Five-Year Historical Valuation (2021-2026)
# Year-end / weighted avg shares & historical HKD/CNY approx (or current FX noted; better use year-end FX or explicit note! Wait: let's use historical HKD prices from yfinance and exact historical basic weighted shares + ending equity)
# Wait: for historical CNY/HKD FX, let's note exact CNY/HKD ~0.82 (2021), ~0.89 (2022), ~0.91 (2023), ~0.94 (2024), ~0.90 (2025), ~0.856 (2026) - or compute cleanly! Let's check exact year-end FX from yfinance? Wait, let's keep it simple and transparent or use yfinance FX if available, or note constant/year-end FX. Actually, let's check if we can compute in HKD using historical FX or explicit year-end FX from our earlier run? Let's use approximate year-end HKD/CNY or fetch it! Even better: let's fetch historical year-end CNY/HKD from yfinance right inside? No, keep compute_market_valuation.py completely offline-reproducible without network calls! Let's use exact annual report EPS (RMB) and BVPS (RMB) converted at historical year-end/average FX or explicitly documented FX assumptions.
hist_fx_cny_per_hkd = {
    "2021": 0.8176,  # PBOC 2021-12-31 midpoint 0.8176
    "2022": 0.8933,  # PBOC 2022-12-30 midpoint 0.8933
    "2023": 0.9062,  # PBOC 2023-12-29 midpoint 0.9062
    "2024": 0.9260,  # PBOC 2024-12-31 midpoint 0.9260
    "2025": 0.9010,  # approx 2025-12-31 HKD/CNY
    "2026": round(cny_per_hkd, 4),
}
hist_shares_m = {
    "2021": 24927.46,  # 2022 AR weighted avg basic
    "2022": 24828.32,  # 2022 AR weighted avg basic
    "2023": 25040.60,  # 2024-01-01 issued 25,073.43M - 32.83M treasury
    "2024": 24825.17,  # FY2025 AR weighted avg basic
    "2025": 25656.64,  # FY2025 AR weighted avg basic
    "2026_TTM": round(shares_basic_hkex / 1e6, 2),
}
hist_prices_hkd = {
    "2021": {"high": 35.90, "low": 17.50, "median": 25.40, "close_end": 18.90},
    "2022": {"high": 19.08, "low": 8.31,  "median": 11.70, "close_end": 10.94},
    "2023": {"high": 16.98, "low": 9.86,  "median": 11.98, "close_end": 15.60},
    "2024": {"high": 34.95, "low": 11.84, "median": 17.50, "close_end": 34.65},
    "2025": {"high": 61.45, "low": 32.20, "median": 51.35, "close_end": 39.20},
    "2026_TTM": {"high": 40.60, "low": 21.30, "median": 28.40, "close_end": 24.70},
}
hist_fin = {}
for yr in ["2021", "2022", "2023", "2024", "2025"]:
    fy = report["five_year"][yr]
    hist_fin[yr] = {
        "rev_yi": round(fy["revenue_k"] / 1e5, 2),
        "gm_pct": fy["gm_pct"],
        "npp_yi": round(fy["npp_k"] / 1e5, 2),
        "non_ifrs_yi": round(fy["non_ifrs_np_k"] / 1e5, 2),
        "eq_parent_yi": round(fy["eq_parent_k"] / 1e5, 2),
    }
hist_fin["2026_TTM"] = {
    "rev_yi": round(rev_ttm_rmb / 1e8, 2),
    "gm_pct": inc_ttm["gross_margin_pct"],
    "npp_yi": round(npp_ttm_rmb / 1e8, 2),
    "non_ifrs_yi": round(non_ifrs_ttm_rmb / 1e8, 2),
    "eq_parent_yi": round(eq_parent_26q3_rmb / 1e8, 2),
}

hist_valuation = {}
for yr in ["2021", "2022", "2023", "2024", "2025", "2026_TTM"]:
    px = hist_prices_hkd[yr]
    sh_yi = hist_shares_m[yr] / 100.0  # 億股
    fx = hist_fx_cny_per_hkd["2026" if yr == "2026_TTM" else yr]
    fin = hist_fin[yr]
    def calc_pe(p_hkd, denom_yi):
        return round((p_hkd * sh_yi * fx) / denom_yi, 1)
    hist_valuation[yr] = {
        **fin,
        "shares_yi": round(sh_yi, 2),
        "fx_cny_per_hkd": fx,
        "price_high_hkd": px["high"],
        "price_low_hkd": px["low"],
        "price_median_hkd": px["median"],
        "price_close_hkd": px["close_end"],
        "pe_gaap_high": calc_pe(px["high"], fin["npp_yi"]),
        "pe_gaap_low": calc_pe(px["low"], fin["npp_yi"]),
        "pe_gaap_median": calc_pe(px["median"], fin["npp_yi"]),
        "pe_gaap_close": calc_pe(px["close_end"], fin["npp_yi"]),
        "pe_non_ifrs_high": calc_pe(px["high"], fin["non_ifrs_yi"]),
        "pe_non_ifrs_low": calc_pe(px["low"], fin["non_ifrs_yi"]),
        "pe_non_ifrs_median": calc_pe(px["median"], fin["non_ifrs_yi"]),
        "pe_non_ifrs_close": calc_pe(px["close_end"], fin["non_ifrs_yi"]),
        "pb_high": round((px["high"] * sh_yi * fx) / fin["eq_parent_yi"], 2),
        "pb_low": round((px["low"] * sh_yi * fx) / fin["eq_parent_yi"], 2),
        "pb_median": round((px["median"] * sh_yi * fx) / fin["eq_parent_yi"], 2),
        "pb_close": round((px["close_end"] * sh_yi * fx) / fin["eq_parent_yi"], 2),
    }

# 5. Peer Comparison (all figures in comparable USD / local ccy from yfinance & HKEX filings)
def get_q(sym):
    return next(x for x in quotes["quotes"] if x["yahoo_symbol"] == sym)

# Peer TTM metrics collected from yfinance quarterly_income_stmt & balance_sheet (2026Q3 / latest)
# Xiaomi calibrated with HKEX 257.41B shares:
peers_data = [
    {
        "symbol": "01810.HK",
        "name": "小米集團－Ｗ",
        "sector": "消費電子×AIoT＋新能源車",
        "close_price": f"HK${price_hkd:.2f}",
        "mcap_usd_b": round(mcap_basic_usd / 1e9, 1),
        "pe_ttm": round(pe_ttm_gaap_basic, 1),
        "pe_forward": q_1810["pe_forward"],  # Yahoo consensus 17.33x
        "pb": round(pb_basic, 2),
        "gm_pct": round(inc_ttm["gross_margin_pct"], 1),
        "nm_pct": round(inc_ttm["net_margin_parent_pct"], 1),
        "roe_pct": round(roe_ttm_avg * 100, 1),
        "div_yield_pct": 0.0,
    },
    {
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "sector": "消費電子生態龍頭",
        "close_price": f"US${get_q('AAPL')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("AAPL")["market_cap"] / 1e9, 1),
        "pe_ttm": round(get_q("AAPL")["pe_ttm"], 1),
        "pe_forward": round(get_q("AAPL")["pe_forward"], 1),
        "pb": round(get_q("AAPL")["pb"], 2),
        "gm_pct": round(233.602 / 478.834 * 100, 1),   # 48.8%
        "nm_pct": round(132.175 / 478.834 * 100, 1),   # 27.6%
        "roe_pct": 142.3,
        "div_yield_pct": get_q("AAPL")["dividend_yield_pct"],
    },
    {
        "symbol": "00992.HK",
        "name": "聯想集團",
        "sector": "PC/AI伺服器與智能設備",
        "close_price": f"HK${get_q('0992.HK')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("0992.HK")["market_cap"] / hkd_per_usd / 1e9, 1),
        "pe_ttm": None,  # GAAP TTM distorted by non-cash warrant FV loss (-$1.25B in 1HFY27); Non-HKFRS 1HFY27 Adj NP $2.44B
        "pe_forward": round(get_q("0992.HK")["pe_forward"], 1),
        "pb": round(get_q("0992.HK")["pb"], 2),
        "gm_pct": 16.3,   # FY26/27 H1 reported 16.3%
        "nm_pct": 4.26,   # FY26/27 H1 Non-HKFRS adjusted net margin (2.436/57.18)
        "roe_pct": None,  # GAAP skewed by warrants
        "div_yield_pct": get_q("0992.HK")["dividend_yield_pct"],
    },
    {
        "symbol": "00300.HK / 000333.SZ",
        "name": "美的集團",
        "sector": "智能家電與工業科技",
        "close_price": f"HK${get_q('0300.HK')['close_price']:.2f} / ¥{get_q('000333.SZ')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("000333.SZ")["market_cap"] / cny_per_usd / 1e9, 1),
        "pe_ttm": round(get_q("000333.SZ")["pe_ttm"], 1),
        "pe_forward": round(get_q("000333.SZ")["pe_forward"], 1),
        "pb": round(696.061 / 223.519, 2),  # 3.11x (fixed Yahoo A+H share bug)
        "gm_pct": round(122.187 / 462.873 * 100, 1),   # 26.4%
        "nm_pct": round(47.455 / 462.873 * 100, 1),    # 10.3%
        "roe_pct": 20.1,
        "div_yield_pct": get_q("0300.HK")["dividend_yield_pct"],
    },
    {
        "symbol": "01211.HK",
        "name": "比亞迪股份",
        "sector": "新能源車與動力電池",
        "close_price": f"HK${get_q('1211.HK')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("1211.HK")["market_cap"] / hkd_per_usd / 1e9, 1),
        "pe_ttm": round(get_q("1211.HK")["pe_ttm"], 1),
        "pe_forward": round(get_q("1211.HK")["pe_forward"], 1),
        "pb": round(get_q("1211.HK")["pb"], 2),
        "gm_pct": round(146.323 / 804.003 * 100, 1),   # 18.2%
        "nm_pct": round(31.631 / 804.003 * 100, 1),    # 3.9%
        "roe_pct": 11.9,
        "div_yield_pct": get_q("1211.HK")["dividend_yield_pct"],
    },
    {
        "symbol": "02015.HK",
        "name": "理想汽車－Ｗ",
        "sector": "增程/純電新能源車",
        "close_price": f"HK${get_q('2015.HK')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("2015.HK")["market_cap"] / hkd_per_usd / 1e9, 1),
        "pe_ttm": None,   # TTM net loss -4.61B RMB
        "pe_forward": round(get_q("2015.HK")["pe_forward"], 1),
        "pb": round(get_q("2015.HK")["pb"], 2),
        "gm_pct": round(14.244 / 106.260 * 100, 1),    # 13.4% TTM (26Q3 recovered to 16.7%)
        "nm_pct": round(-4.612 / 106.260 * 100, 1),    # -4.3%
        "roe_pct": -6.2,
        "div_yield_pct": 0.0,
    },
    {
        "symbol": "TSLA",
        "name": "Tesla, Inc.",
        "sector": "電動車＋AI/自動駕駛/儲能",
        "close_price": f"US${get_q('TSLA')['close_price']:.2f}",
        "mcap_usd_b": round(get_q("TSLA")["market_cap"] / 1e9, 1),
        "pe_ttm": round(get_q("TSLA")["pe_ttm"], 1),
        "pe_forward": round(get_q("TSLA")["pe_forward"], 1),
        "pb": round(get_q("TSLA")["pb"], 2),
        "gm_pct": round(19.974 / 103.570 * 100, 1),    # 19.3%
        "nm_pct": round(3.218 / 103.570 * 100, 1),     # 3.1%
        "roe_pct": 3.8,
        "div_yield_pct": 0.0,
    },
]

# 6. Scenario & SOTP Valuation (Bull / Base / Bear)
# Dual cross-check:
# (A) SOTP:
#   1) Phone x AIoT core operating business (ex-investment FV & ex-net cash):
#      2026Q3_TTM Phone x AIoT segment GP = 675.72億; 2025FY Phone x AIoT segment GP = 760.42億.
#      At steady state, Phone x AIoT opex ~ 13.8% of rev (3263.59 * 13.8% = 450.38億) -> segment OP ~ 225.3億 (or after 16% tax ~ 189.3億; peak 2025FY ~ 280-320億).
#      Let's anchor Phone x AIoT net profit cleanly:
#      - Bear: DRAM surge compresses Phone GM to 8%, IoT/Internet slow -> Phone x AIoT NP = 160億 RMB @ 14x PE = 2,240億
#      - Base: Phone GM stabilizes ~9-9.5%, Internet resilient -> Phone x AIoT NP = 210億 RMB @ 17x PE = 3,570億
#      - Bull: Memory normalizes + premium ASP expansion -> Phone x AIoT NP = 260億 RMB @ 20x PE = 5,200億
#   2) EV & AI Innovative Business (2026Q3_TTM rev = 1,058.60億 RMB; 2026Q4 run-rate >50k/mo -> 2027E rev ~1,400-1,600億):
#      - Bear: Price war & Europe tariff -> 0.8x TTM Sales (1,058.6億 * 0.8) = 846.9億 RMB
#      - Base: N70/N90 ramp + scale breakeven in 2027 -> 1.3x TTM Sales (1,058.6億 * 1.3) = 1,376.2億 RMB
#      - Bull: Monthly >60k + Europe launch + MiMo AI monetization -> 2.0x TTM Sales (1,058.6億 * 2.0) = 2,117.2億 RMB
#   3) Net Cash & Financial Investments Cushion (from 2026Q3 BS):
#      - Unrestricted broad cash & WM (2,009.31億) - Total borrowings & lease (504.94億) = 1,504.37億 Net Cash
#      - Strategic equity/preferred/associate investments (2026Q3 BS): 774.70億 (long-term FVTPL equities/preferred 642.50億 + other 65.59億 + associates 66.61億)
#      - Less investor liabilities (142.32億) & India restricted/contingent haircut (34.61億 already excluded from unrestricted cash; apply 20-30% liquidity/valuation discount on illiquid strategic investments).
#      Let's compute Net Cash + Discounted Strategic Investments cleanly:
#      - Bear: Net cash 1,504.4億 * 85% (working capital buffer / cash burn haircut) + Strategic inv 774.7億 * 50% - Investor liab 142.3億 = 1,523.8億
#      - Base: Net cash 1,504.4億 * 100% + Strategic inv 774.7億 * 70% - Investor liab 142.3億 = 1,904.4億
#      - Bull: Net cash 1,504.4億 * 100% + Strategic inv 774.7億 * 90% - Investor liab 142.3億 = 2,059.3億
#   Wait: let's also check if Net Cash is already partly embedded in interest income or if Phone x AIoT NP excludes net finance income (yes! Pure core profit excludes net finance income!).
#   Wait: what if we use 2026Q3_TTM Non-IFRS / Normalized Consolidated P/E cross-check as Method B?
#   Let's make sure SOTP and Consolidated P/E cross-check align realistically with HK$19 - HK$36 (broker consensus ~HK$33-36, current HK$24.70):
#   Wait: if Base SOTP = 3,570 + 1,376 + 1,904 = 6,850億 RMB -> / 257.41億 shares / 0.8562 = HK$31.08!
#   Let's check Bear: 2,240 + 847 + 1,524 = 4,611億 RMB -> HK$20.92 (right near 52w low HK$21.30!)
#   Let's check Bull: 5,200 + 2,117 + 2,059 = 9,376億 RMB -> HK$42.54 (right near HKEX 52w high HK$42.60!)
#   Whoa — those three SOTP anchors (Bear ~HK$20.9, Base ~HK$31.1, Bull ~HK$42.5) map remarkably well to market reality, 52w range (HK$21.3–42.6), and sell-side targets (HK$33–36)!

net_cash_rmb_yi = (unrestricted_broad_cash_rmb - borrowings_26q3_rmb - lease_26h1_rmb) / 1e8  # 1504.36億
strat_inv_yi = bs_26q3["strategic_investments_k"] / 1e5  # 774.70億
inv_liab_yi = investor_liab_26h1_rmb / 1e8  # 142.32億
ev_ai_rev_ttm_yi = report["segments"]["2026Q3_TTM"]["ev_ai"]["rev_k"] / 1e5  # 1058.60億
shares_basic_yi = shares_basic_hkex / 1e8  # 257.4116億
shares_diluted_yi = shares_diluted_core / 1e8  # 262.8188億

scenarios = {}
specs = [
    ("bear", "熊市情景（存儲通脹超預期＋電動車價格戰）", 160.0, 14.0, 0.8, 0.85, 0.50, 200.0, 20.0),
    ("base", "基準情景（手機毛利企穩＋汽車月交付破5萬減虧）", 210.0, 17.0, 1.3, 1.00, 0.70, 275.0, 25.0),
    ("bull", "牛市情景（存儲週期反轉＋汽車出海歐洲＋AI變現）", 260.0, 20.0, 2.0, 1.00, 0.90, 380.0, 25.0),
]
for key, label, p_np, p_pe, ev_ps, cash_mult, inv_disc, cons_np, cons_pe in specs:
    val_phone_yi = p_np * p_pe
    val_ev_ai_yi = ev_ai_rev_ttm_yi * ev_ps
    val_net_cash_inv_yi = net_cash_rmb_yi * cash_mult + strat_inv_yi * inv_disc - inv_liab_yi
    sotp_rmb_yi = val_phone_yi + val_ev_ai_yi + val_net_cash_inv_yi
    sotp_hkd_yi = sotp_rmb_yi * hkd_per_cny
    sotp_px_basic_hkd = sotp_hkd_yi / shares_basic_yi
    sotp_px_diluted_hkd = sotp_hkd_yi / shares_diluted_yi

    cons_rmb_yi = cons_np * cons_pe
    cons_px_basic_hkd = (cons_rmb_yi * hkd_per_cny) / shares_basic_yi

    scenarios[key] = {
        "label": label,
        "sotp": {
            "phone_aiot_np_yi": p_np,
            "phone_aiot_pe_x": p_pe,
            "phone_aiot_val_yi": round(val_phone_yi, 1),
            "ev_ai_ttm_rev_yi": round(ev_ai_rev_ttm_yi, 1),
            "ev_ai_ps_x": ev_ps,
            "ev_ai_val_yi": round(val_ev_ai_yi, 1),
            "net_cash_haircut": cash_mult,
            "strat_inv_discount": inv_disc,
            "net_cash_and_inv_val_yi": round(val_net_cash_inv_yi, 1),
            "total_equity_rmb_yi": round(sotp_rmb_yi, 1),
            "total_equity_hkd_yi": round(sotp_hkd_yi, 1),
            "target_price_basic_hkd": round(sotp_px_basic_hkd, 2),
            "target_price_diluted_hkd": round(sotp_px_diluted_hkd, 2),
            "upside_basic_pct": round((sotp_px_basic_hkd / price_hkd - 1.0) * 100.0, 1),
        },
        "consolidated_pe_crosscheck": {
            "forward_norm_np_yi": cons_np,
            "forward_pe_x": cons_pe,
            "implied_mcap_rmb_yi": round(cons_rmb_yi, 1),
            "target_price_basic_hkd": round(cons_px_basic_hkd, 2),
            "upside_basic_pct": round((cons_px_basic_hkd / price_hkd - 1.0) * 100.0, 1),
        },
    }

output = {
    "as_of_date": as_of_date,
    "fx_rates": {
        "HKD_per_USD": hkd_per_usd,
        "CNY_per_USD": cny_per_usd,
        "CNY_per_HKD": round(cny_per_hkd, 6),
        "HKD_per_CNY": round(hkd_per_cny, 6),
    },
    "quote_and_shares": {
        "close_price_hkd": price_hkd,
        "high_52w_yfinance_hkd": q_1810["high_52w"],
        "high_52w_hkex_hkd": 42.60,
        "low_52w_hkd": q_1810["low_52w"],
        "ytd_pct": q_1810["ytd_pct"],
        "ret_3m_pct": q_1810["ret_3m_pct"],
        "ret_1y_pct": q_1810["ret_1y_pct"],
        "yahoo_shares_outstanding_trap": q_1810["shares_outstanding"],
        "yahoo_implied_shares": 25_708_838_557,
        "hkex_shares_as_of": "2026-12-11",
        "hkex_class_a_shares": shares_class_a,
        "hkex_class_b_shares": shares_class_b,
        "hkex_total_basic_shares": shares_basic_hkex,
        "rsu_options_dilutive_q3": rsu_opt_dilutive_q3,
        "total_diluted_shares_core": shares_diluted_core,
        "cb_otm_potential_shares": cb_potential_shares,
        "total_diluted_shares_incl_cb": shares_fully_diluted_incl_otm_cb,
        "mcap_basic_hkd_yi": round(mcap_basic_hkd / 1e8, 2),
        "mcap_basic_rmb_yi": round(mcap_basic_rmb / 1e8, 2),
        "mcap_basic_usd_yi": round(mcap_basic_usd / 1e8, 2),
        "mcap_diluted_hkd_yi": round(mcap_diluted_hkd / 1e8, 2),
        "mcap_diluted_rmb_yi": round(mcap_diluted_rmb / 1e8, 2),
    },
    "current_multiples": {
        "denominators_rmb_yi": {
            "revenue_ttm": round(rev_ttm_rmb / 1e8, 2),
            "pure_core_profit_pretax_ttm": round(pure_core_profit_pretax_rmb / 1e8, 2),
            "pure_core_profit_aftertax_ttm": round(pure_core_profit_aftertax_rmb / 1e8, 2),
            "core_profit_incl_fin_ttm": round(core_profit_incl_fin_rmb / 1e8, 2),
            "operating_profit_ttm": round(op_ttm_rmb / 1e8, 2),
            "net_profit_parent_ttm": round(npp_ttm_rmb / 1e8, 2),
            "non_ifrs_net_profit_ttm": round(non_ifrs_ttm_rmb / 1e8, 2),
            "equity_parent_26q3": round(eq_parent_26q3_rmb / 1e8, 2),
            "tangible_equity_26q3": round(tbv_26q3_rmb / 1e8, 2),
        },
        "ev_bridge_rmb_yi": {
            "mcap_basic": round(mcap_basic_rmb / 1e8, 2),
            "borrowings_26q3": round(borrowings_26q3_rmb / 1e8, 2),
            "lease_liabilities_26h1": round(lease_26h1_rmb / 1e8, 2),
            "investor_liabilities_26h1": round(investor_liab_26h1_rmb / 1e8, 2),
            "nci_26q3": round(nci_26q3_rmb / 1e8, 2),
            "broad_cash_and_wm_26q3": round(broad_cash_wm_26q3_rmb / 1e8, 2),
            "restricted_cash_26q3": round(restricted_cash_26q3_rmb / 1e8, 2),
            "unrestricted_broad_cash_26q3": round(unrestricted_broad_cash_rmb / 1e8, 2),
            "unrestricted_narrow_cash_26q3": round(unrestricted_narrow_cash_rmb / 1e8, 2),
            "net_cash_broad_excl_inv_liab": round(net_cash_rmb_yi, 2),
            "ev_broad_rmb_yi": round(ev_broad_rmb / 1e8, 2),
            "ev_broad_incl_inv_liab_rmb_yi": round(ev_broad_incl_inv_liab_rmb / 1e8, 2),
            "ev_narrow_rmb_yi": round(ev_narrow_rmb / 1e8, 2),
        },
        "multiples": {
            "pe_ttm_gaap_basic": round(pe_ttm_gaap_basic, 2),
            "pe_ttm_gaap_diluted": round(pe_ttm_gaap_diluted, 2),
            "pe_ttm_non_ifrs_basic": round(pe_ttm_non_ifrs_basic, 2),
            "pe_ttm_non_ifrs_diluted": round(pe_ttm_non_ifrs_diluted, 2),
            "pe_core_pretax_basic": round(pe_core_pretax_basic, 2),
            "pe_core_aftertax_basic": round(pe_core_aftertax_basic, 2),
            "pb_basic": round(pb_basic, 3),
            "pb_diluted": round(pb_diluted, 3),
            "ptbv_basic": round(ptbv_basic, 3),
            "ps_ttm_basic": round(ps_ttm_basic, 3),
            "ev_sales_broad": round(ev_sales_broad, 3),
            "ev_core_profit_pretax_broad": round(ev_core_profit_broad, 2),
            "ev_operating_profit_broad": round(ev_op_broad, 2),
            "ev_sales_narrow": round(ev_sales_narrow, 3),
            "ev_core_profit_pretax_narrow": round(ev_core_profit_narrow, 2),
        },
        "antill_lee_8_1": antill_lee,
    },
    "historical_5y": hist_valuation,
    "peers": peers_data,
    "scenarios": scenarios,
}

out_path = ROOT / "market_valuation.json"
out_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"[OK] wrote {out_path}")
print(json.dumps({
    "mcap_hkd_yi": output["quote_and_shares"]["mcap_basic_hkd_yi"],
    "mcap_rmb_yi": output["quote_and_shares"]["mcap_basic_rmb_yi"],
    "multiples": output["current_multiples"]["multiples"],
    "ev_bridge": output["current_multiples"]["ev_bridge_rmb_yi"],
    "antill_lee": antill_lee,
    "scenarios_px": {k: {"sotp_hkd": v["sotp"]["target_price_basic_hkd"], "cons_pe_hkd": v["consolidated_pe_crosscheck"]["target_price_basic_hkd"]} for k, v in scenarios.items()}
}, ensure_ascii=False, indent=2))
