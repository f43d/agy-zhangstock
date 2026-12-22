#!/usr/bin/env python3
"""Build workspace/00005/raw_extracted.json from figures read out of:
- 00005_2025年報_20260327.pdf (FY2025 Annual Report, 2021-2025 5-yr summary & FY2023-2025 full statements/notes)
- 00005_2026中期報告_20260821.pdf (2026 Interim Report, H1 2026 & Q2 2026 / H1 2025 / Q2 2025)
- 00005_2026Q3盈利公布_20261027.pdf (2026 Q3 Earnings Release, 9M 2026 & Q3 2026 / 9M 2025 / Q3 2025)
All monetary amounts in USD millions (unit_multiplier = 1_000_000) unless explicitly noted.
Q1 periods are derived in Python by subtraction of the reported Q2 column from H1.
"""
import json

K = lambda **kw: kw

# ---------- Balance Sheets (USD millions) ----------
bs_2021 = K(
    monetary_funds=403018, restricted_cash=None,
    trading_financial_assets=248842, other_non_current_financial_assets=49804,
    derivative_financial_assets=196882, interbank_loans=83136, customer_loans=1045814,
    reverse_repos=241648, debt_investments=446274, held_for_sale_assets=3411,
    other_assets=239110, total_assets=2957939,
    interbank_deposits=101152, customer_deposits=1710574, repos=126670,
    trading_liabilities=84904, designated_fv_liabilities=145502, derivative_liabilities=191064,
    bonds_payable=78557, insurance_contract_liabilities=112745, held_for_sale_liabilities=9005,
    other_payables=190989, total_liabilities=2751162,
    share_capital=10316, other_equity_instruments=22414,
    equity_parent=198250, minority_equity=8527, total_equity=206777,
)

bs_2022 = K(
    monetary_funds=327002, restricted_cash=None,
    trading_financial_assets=218093, other_non_current_financial_assets=100101,
    derivative_financial_assets=284159, interbank_loans=104475, customer_loans=923561,
    reverse_repos=253754, debt_investments=364726, held_for_sale_assets=115919,
    other_assets=257496, total_assets=2949286,
    interbank_deposits=66722, customer_deposits=1570303, repos=127747,
    trading_liabilities=72353, designated_fv_liabilities=127321, derivative_liabilities=285762,
    bonds_payable=78149, insurance_contract_liabilities=108816, held_for_sale_liabilities=114597,
    other_payables=212319, total_liabilities=2764089,
    share_capital=10147, other_equity_instruments=19746,
    equity_parent=177833, minority_equity=7364, total_equity=185197,
)

bs_2023 = K(
    monetary_funds=285868, restricted_cash=None,
    trading_financial_assets=289159, other_non_current_financial_assets=110643,
    derivative_financial_assets=229714, interbank_loans=112902, customer_loans=938535,
    reverse_repos=252217, debt_investments=442763, held_for_sale_assets=114134,
    other_assets=262742, total_assets=3038677,
    interbank_deposits=73163, customer_deposits=1611647, repos=172100,
    trading_liabilities=73150, designated_fv_liabilities=141426, derivative_liabilities=234772,
    bonds_payable=93917, insurance_contract_liabilities=120851, held_for_sale_liabilities=108406,
    other_payables=216635, total_liabilities=2846067,
    share_capital=9631, other_equity_instruments=17719,
    equity_parent=185329, minority_equity=7281, total_equity=192610,
)

bs_2024 = K(
    monetary_funds=267674, restricted_cash=None,
    hk_gov_certs=42293, trading_financial_assets=314842,
    other_non_current_financial_assets=115769, derivative_financial_assets=268637,
    interbank_loans=102039, customer_loans=930658, reverse_repos=252549,
    debt_investments=493166, held_for_sale_assets=27234, other_payables_assets=152740,
    current_tax_assets=1313, long_term_equity_investments=28909,
    goodwill=4118, intangible_assets=8266, deferred_tax_assets=6841,
    total_assets=3017048,
    hk_banknotes=42293, interbank_deposits=73997, customer_deposits=1654955,
    repos=180880, trading_liabilities=65982, designated_fv_liabilities=138727,
    derivative_liabilities=264448, bonds_payable=105785, held_for_sale_liabilities=29011,
    other_payables=130340, current_tax_liabilities=1729,
    insurance_contract_liabilities=107629, provisions=1724,
    deferred_tax_liabilities=1317, subordinated_liabilities_amortized=25958,
    total_liabilities=2824775,
    share_capital=8973, capital_reserve=14810, other_equity_instruments=19070,
    other_reserves=-10282, retained_earnings=152402,
    equity_parent=184973, minority_equity=7300, total_equity=192273,
)

bs_2025 = K(
    monetary_funds=242859, restricted_cash=None,
    hk_gov_certs=44063, trading_financial_assets=366153,
    other_non_current_financial_assets=133063, derivative_financial_assets=237740,
    interbank_loans=108462, customer_loans=988399, reverse_repos=298392,
    debt_investments=567211, held_for_sale_assets=11115, other_payables_assets=184794,
    current_tax_assets=864, long_term_equity_investments=29577,
    goodwill=4419, intangible_assets=8688, deferred_tax_assets=7235,
    total_assets=3233034,
    hk_banknotes=44063, interbank_deposits=97952, customer_deposits=1786828,
    repos=204974, trading_liabilities=72122, designated_fv_liabilities=158456,
    derivative_liabilities=237854, bonds_payable=99675, held_for_sale_liabilities=23382,
    other_payables=142123, current_tax_liabilities=3037,
    insurance_contract_liabilities=122955, provisions=3441,
    deferred_tax_liabilities=2100, subordinated_liabilities_amortized=28406,
    total_liabilities=3027368,
    share_capital=8588, capital_reserve=111, other_equity_instruments=20716,
    other_reserves=-795, retained_earnings=169605,
    equity_parent=198225, minority_equity=7441, total_equity=205666,
)

bs_2026h1 = K(
    monetary_funds=227800, restricted_cash=None,
    hk_gov_certs=45021, trading_financial_assets=423987,
    other_non_current_financial_assets=138942, derivative_financial_assets=255995,
    interbank_loans=110529, customer_loans=1022105, reverse_repos=311871,
    debt_investments=604759, held_for_sale_assets=22732, other_payables_assets=221473,
    current_tax_assets=1199, long_term_equity_investments=31333,
    goodwill_and_intangibles=12728, deferred_tax_assets=7687,
    total_assets=3438161,
    hk_banknotes=45021, interbank_deposits=91401, customer_deposits=1827703,
    repos=276266, trading_liabilities=86363, designated_fv_liabilities=173751,
    derivative_liabilities=254662, bonds_payable=105027, held_for_sale_liabilities=30097,
    other_payables=184121, current_tax_liabilities=3561,
    insurance_contract_liabilities=130053, provisions=2942,
    deferred_tax_liabilities=2240, subordinated_liabilities_amortized=27872,
    total_liabilities=3241080,
    share_capital=8592, capital_reserve=245, other_equity_instruments=23708,
    other_reserves=-3449, retained_earnings=167586,
    equity_parent=196682, minority_equity=399, total_equity=197081,
)

bs_2026q3 = K(
    monetary_funds=222463, restricted_cash=None,
    trading_financial_assets=390121, other_non_current_financial_assets=139500,
    derivative_financial_assets=279169, interbank_loans=104329, customer_loans=1029858,
    reverse_repos=296446, debt_investments=615134, held_for_sale_assets=45476,
    other_assets=322325, total_assets=3444821,
    interbank_deposits=94559, customer_deposits=1836801, repos=268733,
    trading_liabilities=78406, designated_fv_liabilities=176564, derivative_liabilities=276194,
    bonds_payable=103933, insurance_contract_liabilities=130324, held_for_sale_liabilities=23837,
    other_payables=259195, total_liabilities=3248546,
    equity_parent=195875, minority_equity=400, total_equity=196275,
)

# ---------- Income Statements (USD millions) ----------
# Note: operating_cost=None so verify_financials.py does not emit industrial gross_margin / core_profit
inc_2021 = K(
    net_interest_income=26489, net_fee_income=13097,
    revenue=49552, ecl_charge=928,
    operating_expenses=-34620, operating_profit=15860,
    investment_income=3046, associate_impairment=0,
    profit_before_tax=18906, tax_expense=-4213,
    net_profit=14693, net_profit_parent=12607, other_equity_holders_profit=1310, minority_profit=776,
)

inc_2022 = K(
    net_interest_income=30377, net_fee_income=11770,
    revenue=50620, ecl_charge=-3584,
    operating_expenses=-32701, operating_profit=14335,
    investment_income=2723, associate_impairment=0,
    profit_before_tax=17058, tax_expense=-809,
    net_profit=16249, net_profit_parent=14346, other_equity_holders_profit=1213, minority_profit=690,
)

inc_2023 = K(
    net_interest_income=35796, interest_income=100868, interest_expense=-65072,
    net_fee_income=11845, trading_fv_income=16661,
    revenue=66058, ecl_charge=-3447,
    operating_expenses=-32070, operating_profit=30541,
    investment_income=2807, associate_impairment=-3000,
    profit_before_tax=30348, tax_expense=-5789,
    net_profit=24559, net_profit_parent=22432, other_equity_holders_profit=1101, minority_profit=1026,
)

inc_2024 = K(
    net_interest_income=32733, interest_income=108631, interest_expense=-75898,
    net_fee_income=12301, trading_fv_income=21116,
    revenue=65854, ecl_charge=-3414,
    operating_expenses=-33043, operating_profit=29397,
    investment_income=2912, associate_impairment=0,
    profit_before_tax=32309, tax_expense=-7310,
    net_profit=24999, net_profit_parent=22917, other_equity_holders_profit=1062, minority_profit=1020,
)

inc_2025 = K(
    net_interest_income=34794, interest_income=97872, interest_expense=-63078,
    net_fee_income=13343, trading_fv_income=19682,
    revenue=68274, ecl_charge=-3850,
    operating_expenses=-36428, operating_profit=27996,
    investment_income=2911, associate_impairment=-1000,
    profit_before_tax=29907, tax_expense=-6776,
    net_profit=23131, net_profit_parent=21102, other_equity_holders_profit=1183, minority_profit=846,
)

# 2025H1 & 2025Q2 (from 2026 Interim Report p.8, p.11, p.82)
inc_2025h1 = K(
    net_interest_income=16821, interest_income=49008, interest_expense=-32187,
    net_fee_income=6643, trading_fv_income=10547,
    revenue=34122, ecl_charge=-1941,
    operating_expenses=-17022, operating_profit=15159,
    investment_income=1651, associate_impairment=-1000,
    profit_before_tax=15810, tax_expense=-3369,
    net_profit=12441, net_profit_parent=11510, other_equity_holders_profit=547, minority_profit=384,
)

inc_2025_q2 = K(
    net_interest_income=8519, interest_income=24595, interest_expense=-16076,
    revenue=16473, ecl_charge=-1065,
    operating_expenses=-8920, operating_profit=6488,
    profit_before_tax=6326, tax_expense=-1455,
    net_profit=4871,
)

# 2025Q3 (9M cumulative, from 2026Q3 release p.8)
inc_2025q3_cum = K(
    net_interest_income=25598, interest_income=73369, interest_expense=-47771,
    net_fee_income=10149, trading_fv_income=15061,
    revenue=51910, ecl_charge=-2949,
    operating_expenses=-27098, operating_profit=21863,
    investment_income=2242, associate_impairment=-1000,
    profit_before_tax=23105, tax_expense=-5161,
    net_profit=17944, net_profit_parent=16383, other_equity_holders_profit=958, minority_profit=603,
)

# 2026Q1 (directly reported on 2026 Interim Report p.11)
inc_2026q1 = K(
    net_interest_income=8945, interest_income=23658, interest_expense=-14713,
    revenue=18624, ecl_charge=-1301,
    operating_expenses=-8721, operating_profit=8602,
    investment_income=774, associate_impairment=0,
    profit_before_tax=9376, tax_expense=-1982,
    net_profit=7394,
)

# 2026H1 & 2026Q2 (from 2026 Interim Report p.11, p.82)
inc_2026h1 = K(
    net_interest_income=18233, interest_income=48062, interest_expense=-29829,
    net_fee_income=7277, trading_fv_income=10520,
    revenue=37742, ecl_charge=-2353,
    operating_expenses=-17426, operating_profit=17963,
    investment_income=1559, associate_impairment=0,
    profit_before_tax=19522, tax_expense=-4201,
    net_profit=15321, net_profit_parent=14626, other_equity_holders_profit=633, minority_profit=62,
)

inc_2026_q2_rep = K(
    net_interest_income=9288, interest_income=24404, interest_expense=-15116,
    revenue=19118, ecl_charge=-1052,
    operating_expenses=-8705, operating_profit=9361,
    investment_income=785, associate_impairment=0,
    profit_before_tax=10146, tax_expense=-2219,
    net_profit=7927, net_profit_parent=7688, other_equity_holders_profit=226, minority_profit=13,
)

# Derive 2025Q1 and fill 2026Q1 parent/minority split in Python (H1 - Q2)
def diff(a, b):
    return {k: a[k] - b[k] for k in a if k in b and a[k] is not None and b[k] is not None}

inc_2025q1 = diff(inc_2025h1, inc_2025_q2)
inc_2025q1["investment_income"] = 813  # 651 - (-162) from Interim p.9 & p.11 (including BoCom impairment)
inc_2026q1["net_profit_parent"] = inc_2026h1["net_profit_parent"] - inc_2026_q2_rep["net_profit_parent"]
inc_2026q1["other_equity_holders_profit"] = inc_2026h1["other_equity_holders_profit"] - inc_2026_q2_rep["other_equity_holders_profit"]
inc_2026q1["minority_profit"] = inc_2026h1["minority_profit"] - inc_2026_q2_rep["minority_profit"]

# 2026Q3 (9M cumulative, from 2026Q3 release p.8)
inc_2026q3_cum = K(
    net_interest_income=27540, interest_income=73932, interest_expense=-46392,
    net_fee_income=10844, trading_fv_income=15459,
    revenue=56362, ecl_charge=-3185,
    operating_expenses=-26248, operating_profit=26929,
    investment_income=2225, associate_impairment=0,
    profit_before_tax=29154, tax_expense=-6262,
    net_profit=22892, net_profit_parent=21716, other_equity_holders_profit=1095, minority_profit=81,
)

# ---------- Cash Flows (USD millions) ----------
cf_2023 = K(
    ocf=39111, icf=-62912, fcf=-17558, capex_cash_paid=1145 + 2550,
    fx_effect_on_cash=10621, beginning_cash_equivalents=521671, ending_cash_equivalents=490933,
)
cf_2024 = K(
    ocf=65305, icf=-76564, fcf=-26459, capex_cash_paid=1344 + 2542,
    fx_effect_on_cash=-18275, beginning_cash_equivalents=490933, ending_cash_equivalents=434940,
)
cf_2025 = K(
    ocf=29766, icf=-37068, fcf=-21961, capex_cash_paid=1447 + 3214,
    fx_effect_on_cash=27210, beginning_cash_equivalents=434940, ending_cash_equivalents=432887,
)
cf_2025h1 = K(
    ocf=13182, icf=-36430, fcf=-13657, capex_cash_paid=504 + 1316,
    fx_effect_on_cash=30872, beginning_cash_equivalents=434940, ending_cash_equivalents=428907,
)
cf_2026h1 = K(
    ocf=81762, icf=-63402, fcf=-21519, capex_cash_paid=1002 + 1366,
    fx_effect_on_cash=-5456, beginning_cash_equivalents=432887, ending_cash_equivalents=424272,
)

# ---------- Parent Company (HSBC Holdings plc, USD millions, 2025 AR p.272-275) ----------
parent_bs_2024 = {
    "total_assets": 274257, "monetary_funds": 2548, "loans_to_subsidiaries": 37677,
    "designated_fv_assets_subsidiaries": 61286, "debt_investments": 10328,
    "investments_in_subsidiaries": 152337, "total_liabilities": 138118,
    "debt_securities_issued": 64320, "designated_fv_liabilities": 41582,
    "subordinated_liabilities": 23548, "total_equity": 136139,
    "retained_earnings": 59668, "distributable_reserves": 28300,
}
parent_inc_2024 = {
    "net_interest_expense": -5758, "dividend_income_from_subsidiaries": 33846,
    "operating_income_total": 33216, "subsidiary_impairment": -11490,
    "profit_before_tax": 20549, "net_profit": 21048,
}

parent_bs_2025 = {
    "total_assets": 293020, "monetary_funds": 5079, "loans_to_subsidiaries": 40500,
    "designated_fv_assets_subsidiaries": 67217, "debt_investments": 15470,
    "investments_in_subsidiaries": 157728, "total_liabilities": 153871,
    "debt_securities_issued": 69024, "designated_fv_liabilities": 52907,
    "subordinated_liabilities": 26114, "total_equity": 139149,
    "retained_earnings": 77516, "distributable_reserves": 46200,
}
parent_inc_2025 = {
    "net_interest_expense": -5455, "dividend_income_from_subsidiaries": 23816,
    "operating_income_total": 20560, "subsidiary_impairment": 2720,
    "profit_before_tax": 21972, "net_profit": 22611,
}

# ---------- Notes & Banking Metrics (USD millions / ratios) ----------
notes_2024 = K(
    parent_ltei_subsidiaries=152337,
    unavailable_cce=50400,
    cet1_capital=124911, at1_capital=19216, tier1_capital=144127,
    tier2_capital=28259, total_capital=172386, rwa=838254,
    cet1_ratio_pct=14.9, total_capital_pct=20.6, leverage_ratio_pct=5.6,
    lcr_pct=138, nsfr_pct=143, hqla_avg=649210,
    nim_pct=1.56, banking_nii_const_fx=43550, cost_efficiency_pct=50.2,
    rote_pct=14.6, rote_ex_notable_pct=15.6,
    gross_loans_amortized=940373, stage1_loans=824420, stage2_loans=93248, stage3_loans=22615, poci_loans=90,
    ecl_allowance_loans=9715, write_offs_loans=4459,
    bocom_carrying=22367, bocom_fair_value=11631, bocom_share_pct=19.03,
    hk_cre_ex_ml=33201, hk_cre_ex_ml_ecl=405, ml_cre_total=7259, ml_cre_ecl=1158,
)

notes_2025 = K(
    parent_ltei_subsidiaries=157728,
    unavailable_cce=66600,
    ring_fenced_hang_seng_cce=9600,
    ring_fenced_hang_seng_hqla=16600,
    cet1_capital=132593, at1_capital=20804, tier1_capital=153397,
    tier2_capital=28974, total_capital=182371, rwa=888647,
    cet1_ratio_pct=14.9, tier1_ratio_pct=17.3, total_capital_pct=20.5, leverage_ratio_pct=5.3,
    lcr_pct=137, nsfr_pct=143, hqla_avg=702123,
    nim_pct=1.59, banking_nii=44084, cost_efficiency_pct=53.4,
    rote_pct=13.3, rote_ex_notable_pct=17.2,
    gross_loans_amortized=999091, stage1_loans=893433, stage2_loans=80936, stage3_loans=24389, poci_loans=333,
    ecl_allowance_loans=10692, write_offs_loans=3569,
    bocom_carrying=22456, bocom_fair_value=11713, bocom_share_pct=16.00,
    hk_cre_ex_ml=30624, hk_cre_ex_ml_ecl=1077, ml_cre_total=5802, ml_cre_ecl=1018,
    hang_seng_nci_carrying=7001, hang_seng_assets=231786, hang_seng_liab=211124,
)

notes_2026h1 = K(
    cet1_capital=127692, at1_capital=23652, tier1_capital=151344,
    tier2_capital=27432, total_capital=178776, rwa=906417,
    cet1_ratio_pct=14.1, tier1_ratio_pct=16.7, total_capital_pct=19.7, leverage_ratio_pct=4.9,
    lcr_pct=134, hqla_avg=713669,
    nim_pct=1.61, banking_nii=22896, cost_efficiency_pct=46.2,
    rote_pct=18.2, rote_ex_notable_pct=19.1,
    gross_loans_amortized=1033846, stage1_loans=923849, stage2_loans=85657, stage3_loans=24004, poci_loans=336,
    ecl_allowance_loans=11741, write_offs_loans=1462,
    bocom_carrying=24141, bocom_fair_value=12149, bocom_share_pct=16.00,
    hk_cre_ex_ml=29298, hk_cre_ex_ml_ecl=1331, ml_cre_total=5091, ml_cre_ecl=946,
)

notes_2026q3 = K(
    cet1_capital=128100, tier1_capital=150500, total_capital=176800, rwa=922394,
    cet1_ratio_pct=13.9, tier1_ratio_pct=16.3, total_capital_pct=19.2, leverage_ratio_pct=4.9,
    lcr_pct=132, hqla_avg=719376,
    nim_pct=1.60, banking_nii=34552, cost_efficiency_pct=46.6,
    rote_pct=18.0, rote_ex_notable_pct=18.8,
    gross_loans_amortized=1041209, stage1_loans=938636, stage2_loans=79884, stage3_loans=22339, poci_loans=350,
    ecl_allowance_loans=11351, write_offs_loans_approx=2800,
    hk_cre_ex_ml=28924, hk_cre_ex_ml_ecl=1405,
)

periods = [
    {"period_id": "2021FY", "period_type": "FY", "unit_multiplier": 1000000,
     "balance_sheet": bs_2021, "income_statement": inc_2021, "cash_flow": K(), "notes": K()},
    {"period_id": "2022FY", "period_type": "FY", "unit_multiplier": 1000000,
     "balance_sheet": bs_2022, "income_statement": inc_2022, "cash_flow": K(), "notes": K()},
    {"period_id": "2023FY", "period_type": "FY", "unit_multiplier": 1000000,
     "balance_sheet": bs_2023, "income_statement": inc_2023, "cash_flow": cf_2023, "notes": K()},
    {"period_id": "2024FY", "period_type": "FY", "unit_multiplier": 1000000,
     "balance_sheet": bs_2024, "income_statement": inc_2024, "cash_flow": cf_2024, "notes": notes_2024,
     "parent_balance_sheet": parent_bs_2024, "parent_income_statement": parent_inc_2024},
    {"period_id": "2025FY", "period_type": "FY", "unit_multiplier": 1000000,
     "balance_sheet": bs_2025, "income_statement": inc_2025, "cash_flow": cf_2025, "notes": notes_2025,
     "parent_balance_sheet": parent_bs_2025, "parent_income_statement": parent_inc_2025},
    {"period_id": "2025Q1", "period_type": "Q1", "unit_multiplier": 1000000,
     "balance_sheet": K(), "income_statement": inc_2025q1, "cash_flow": K(), "notes": K()},
    {"period_id": "2025H1", "period_type": "H1", "unit_multiplier": 1000000,
     "balance_sheet": K(), "income_statement": inc_2025h1, "cash_flow": cf_2025h1, "notes": K()},
    {"period_id": "2025Q3", "period_type": "Q3", "unit_multiplier": 1000000,
     "balance_sheet": K(), "income_statement": inc_2025q3_cum, "cash_flow": K(), "notes": K()},
    {"period_id": "2026Q1", "period_type": "Q1", "unit_multiplier": 1000000,
     "balance_sheet": K(), "income_statement": inc_2026q1, "cash_flow": K(), "notes": K()},
    {"period_id": "2026H1", "period_type": "H1", "unit_multiplier": 1000000,
     "balance_sheet": bs_2026h1, "income_statement": inc_2026h1, "cash_flow": cf_2026h1, "notes": notes_2026h1},
    {"period_id": "2026Q3", "period_type": "Q3", "unit_multiplier": 1000000,
     "balance_sheet": bs_2026q3, "income_statement": inc_2026q3_cum, "cash_flow": K(), "notes": notes_2026q3},
]

meta = {
    "stock_code": "00005.HK",
    "company_name": "滙豐控股有限公司 HSBC Holdings plc",
    "market": "HKEX / LSE / NYSE",
    "accounting_standard": "UK-adopted IFRS / IFRS (≡HKFRS)",
    "industry": "銀行業（全球系統重要性銀行 G-SIB）",
    "unit_multiplier": 1000000,
    "currency": "USD",
    "fiscal_year_end": "12月31日",
    "source_docs": [
        "00005_2025年報_20260327.pdf（2025年報及賬目，五年摘要 p.70/74、分部 p.18-26/306-307、信貸與資本風險 p.111-116/144-146/161-165、綜合三表與母公司三表 p.264-275、附註 8,9,10,16-23,26,28,29,32,35,36,37）",
        "00005_2026中期報告_20260821.pdf（2026年中期業績報告，主要指標 p.8、三表 p.82-88、LCR/NSFR/槓桿 p.72-75、香港/內地CRE p.68-69、附註 2,3,4,9,10,11,15,16）",
        "00005_2026Q3盈利公布_20261027.pdf（2026年第三季盈利公布，主要指標 p.5、損益與資產負債表 p.8-15、分部 p.27-30、信貸與資本風險 p.43-55）",
    ],
    "definition_notes": {
        "monetary_funds": "資產負債表口徑「現金及於中央銀行之結餘」（2025年底 242,859、2026H1 227,800、2026Q3 222,463 百萬美元）；現金流量表期末「現金及等同現金項目」（CCE，2025年底 432,887、2026H1 424,272 百萬美元）另含1個月內同業拆借/逆回購及3個月內國庫票據，其中2025年底不可動用CCE為66,600百萬美元（含恒生銀行私有化專戶9,600百萬美元）。",
        "net_profit_parent": "採「母公司普通股股東應佔利潤」（扣除AT1其他權益持有人票息及非控股股東權益後之口徑），與每股盈利及RoTE分子完全一致；2025FY 21,102、2026H1 14,626、9M2026 21,716百萬美元。",
        "operating_cost": "銀行業依張氏行業矩陣禁用「毛利率」與傳統工業「核心利潤」，故 operating_cost 留空，損益以「淨利息收益」「銀行業務淨利息收益」「手續費淨收入」「ECL」「營業支出」「列賬與剔除須予注意項目除稅前利潤」雙軌剖析。",
        "bocom_associate": "2025年6月交通銀行增發稀釋滙豐持股由19.03%降至16.00%，錄得11.04億美元稀釋虧損及10.00億美元使用價值（VIU）減值；截至2026年6月30日賬面值241.41億美元 vs 市場公允值121.49億美元，差額達119.92億美元（維持IAS 28權益法）。",
    },
}

out = {"meta": meta, "periods": periods}
with open("workspace/00005/raw_extracted.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("wrote workspace/00005/raw_extracted.json")
print("2025Q1 derived from H1-Q2:", inc_2025q1)
print("2026Q1 with H1-Q2 parent split:", inc_2026q1)
