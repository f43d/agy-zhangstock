#!/usr/bin/env python3
"""Build workspace/raw_extracted.json from figures read out of the FY2025/26 annual
report (HKEX 2026-06-26) and the FY2026/27 interim report (HKEX 2026-12-07).
All amounts in USD thousands as printed in the statements (unit_multiplier = 1000).
Q1 periods are derived by subtraction of the reported 3-month column from the
6-month column, in Python, so that no figure is produced by mental arithmetic."""
import json, copy

K = lambda **kw: kw

# ---------- balance sheets (as printed, USD'000) ----------
bs_2025 = K(
    fixed_assets=2026280, rou_assets=592340, cip=282309, intangible_assets=8232977,
    goodwill=4933000,
    associates=315704, deferred_tax_assets=3055905, trading_financial_assets=1464384,
    other_equity_investments=45382, other_non_current_assets=311448,
    inventory=7923804, accounts_receivable=10257738, notes_receivable=60542,
    derivative_financial_assets=53690, other_receivables=4223658,
    tax_recoverable=379590, bank_deposits=88607, monetary_funds=4728124,
    restricted_cash=0, total_assets=44230812,
    share_capital=3500987, equity_parent=6068987, minority_equity=1138283,
    put_option_equity=-547353, total_equity=6659917,
    long_term_borrowings=0, bonds_payable=4337806, lease_liabilities=269828,
    trade_payable=11978933, derivative_financial_liabilities_current=197196,
    other_payables=13904384, provisions=852593, deferred_income_current=1565459,
    tax_payable=465216, short_term_borrowings=1030352, total_liabilities=37570895,
)
bs_2026 = K(
    fixed_assets=2323913, rou_assets=648835, cip=546072, intangible_assets=7920745,
    goodwill=4933000, associates=266950, deferred_tax_assets=3761785,
    trading_financial_assets=2030501, other_equity_investments=49648,
    other_non_current_assets=378349,
    inventory=11720885, accounts_receivable=14134149, notes_receivable=59926,
    derivative_financial_assets=174916, other_receivables=7429782,
    tax_recoverable=390444, bank_deposits=96369, monetary_funds=4887162,
    restricted_cash=0, total_assets=57129094,
    share_capital=3500987, equity_parent=7635049, minority_equity=1355917,
    put_option_equity=-547353, total_equity=8443613,
    long_term_borrowings=0, bonds_payable=3862595, lease_liabilities=305397,
    trade_payable=19236706, derivative_financial_liabilities_current=99239,
    other_payables=17279079, provisions=945068, deferred_income_current=1987839,
    tax_payable=931202, short_term_borrowings=878443, total_liabilities=48685481,
)
bs_2026h1 = K(
    fixed_assets=2493243, rou_assets=617364, cip=485028, intangible_assets=8883205,
    goodwill=5287000, associates=152929, deferred_tax_assets=4309968,
    trading_financial_assets=2275534, other_equity_investments=102498,
    other_non_current_assets=386470,
    inventory=20591289, accounts_receivable=19411993, notes_receivable=121507,
    derivative_financial_assets=149585, other_receivables=9460145,
    tax_recoverable=418768, bank_deposits=161665, monetary_funds=6130926,
    restricted_cash=None, total_assets=76480312,
    share_capital=3905465, equity_parent=6391821, minority_equity=1422026,
    put_option_equity=-547353, total_equity=7266494,
    long_term_borrowings=0, bonds_payable=5417780, lease_liabilities=271636,
    trade_payable=28670898, derivative_financial_liabilities_current=2036273,
    other_payables=21953690, provisions=979545, deferred_income_current=2573840,
    tax_payable=1608829, short_term_borrowings=344636, total_liabilities=69213818,
)
bs_2024 = K(total_assets=38750954, total_liabilities=32669767, total_equity=6081187,
           equity_parent=None, minority_equity=None)

# ---------- income statements (USD'000) ----------
inc_2025 = K(revenue=69076968, operating_cost=57979358, selling_expenses=3584534,
             admin_expenses=2822604, rd_expenses=2288204, other_income=-178617,
             finance_expenses=773269, interest_expenses=768466,
             operating_profit=2164153, profit_before_tax=1480870,
             net_profit=1461952, net_profit_parent=1384445, minority_profit=77507)
inc_2026 = K(revenue=83074555, operating_cost=70265133, selling_expenses=4049100,
             admin_expenses=3092286, rd_expenses=2490403, other_income=-472958,
             finance_expenses=688102, interest_expenses=681390,
             operating_profit=3261743, profit_before_tax=2669908,
             net_profit=2159913, net_profit_parent=1911951, minority_profit=247962)
inc_2024 = K(revenue=56863784, profit_before_tax=1365454, net_profit=1102312,
             net_profit_parent=1010506, minority_profit=91806)

# H1 FY2026/27 : six months  (3-month Q2 column also recorded for the cross-check)
inc_2027h1 = K(revenue=57180323, operating_cost=47887481, selling_expenses=2401112,
               admin_expenses=1497030, rd_expenses=1476012, other_income=-545131,
               finance_expenses=440346, interest_expenses=427268,
               operating_profit=-97877, profit_before_tax=-572732,
               net_profit=-1190343, net_profit_parent=-1248458, minority_profit=58115)
inc_2027_q2 = K(revenue=30237557, operating_cost=25396684, selling_expenses=1134294,
                admin_expenses=861223, rd_expenses=793993, other_income=-108812,
                finance_expenses=222396, interest_expenses=215427,
                operating_profit=-117079, profit_before_tax=-392811,
                net_profit=-712751, net_profit_parent=-639858, minority_profit=-72893)
inc_2026h1 = K(revenue=39281891, operating_cost=33360783, selling_expenses=1918530,
               admin_expenses=1478556, rd_expenses=1104786, other_income=-81888,
               finance_expenses=357148, interest_expenses=354989,
               operating_profit=1427730, profit_before_tax=1116389,
               net_profit=917842, net_profit_parent=845609, minority_profit=72233)
inc_2026_q2 = K(revenue=20452022, operating_cost=17305391, selling_expenses=963237,
                admin_expenses=801435, rd_expenses=580585, other_income=-169915,
                finance_expenses=170585, interest_expenses=169151,
                operating_profit=642921, profit_before_tax=494285,
                net_profit=380292, net_profit_parent=340276, minority_profit=40016)

def diff(a, b):
    """a - b for every key present in both"""
    return {k: a[k] - b[k] for k in a if k in b and a[k] is not None and b[k] is not None}

q1_2027 = diff(inc_2027h1, inc_2027_q2)
q1_2026 = diff(inc_2026h1, inc_2026_q2)

# ---------- cash flow (USD'000) ----------
cf_2025 = K(ocf=1099822, icf=-1056275, fcf=1189887, capex_cash_paid=1151152,
            fx_effect_on_cash=-65141, beginning_cash_equivalents=3559831,
            ending_cash_equivalents=4728124)
cf_2026 = K(ocf=4023705, icf=-1909137, fcf=-1997412, capex_cash_paid=1858974,
            fx_effect_on_cash=41882, beginning_cash_equivalents=4728124,
            ending_cash_equivalents=4887162)
cf_2027h1 = K(ocf=1990068, icf=-1244425, fcf=463625, capex_cash_paid=783511,
              fx_effect_on_cash=34496, beginning_cash_equivalents=4887162,
              ending_cash_equivalents=6130926)
cf_2026h1 = K(ocf=2762085, icf=-778878, fcf=-1649514, capex_cash_paid=865194,
              fx_effect_on_cash=50313, beginning_cash_equivalents=4728124,
              ending_cash_equivalents=5112130)

notes_2025 = K(inventory_breakdown={"原材料及在製品": 3995173, "製成品": 3320441, "保修部件": 608190},
               restricted_deposits=57146, cash_and_deposits_total=4816731,
               parent_ltei_subsidiaries=14881038, cash_flow_portrait_note="FY2025")
notes_2026 = K(inventory_breakdown={"原材料及在製品": 7042166, "製成品": 4151949, "保修部件": 526770},
               restricted_deposits=79971, cash_and_deposits_total=4983531,
               parent_ltei_subsidiaries=16265211, cash_flow_portrait_note="FY2026")
notes_2027h1 = K(inventory_breakdown={"原材料及在製品": 12834781, "製成品": 7196033, "保修部件": 560475},
                 restricted_deposits=None, cash_and_deposits_total=6292591,
                 parent_ltei_subsidiaries=None, cash_flow_portrait_note="H1 FY2026/27")
notes_2024 = K()

parent_2026 = {"total_assets": 27751125, "monetary_funds": 45126, "inventory": 0,
               "fixed_assets": 138, "equity_parent": 5100109}
parent_inc_2026 = {"revenue": 0, "operating_cost": 0}

periods = [
    {"period_id": "2024FY", "period_type": "FY", "unit_multiplier": 1000,
     "balance_sheet": bs_2024, "income_statement": inc_2024, "cash_flow": K(), "notes": notes_2024},
    {"period_id": "2025FY", "period_type": "FY", "unit_multiplier": 1000,
     "balance_sheet": bs_2025, "income_statement": inc_2025, "cash_flow": cf_2025, "notes": notes_2025},
    {"period_id": "2026FY", "period_type": "FY", "unit_multiplier": 1000,
     "balance_sheet": bs_2026, "income_statement": inc_2026, "cash_flow": cf_2026, "notes": notes_2026,
     "parent_balance_sheet": parent_2026, "parent_income_statement": parent_inc_2026},
    {"period_id": "2026Q1", "period_type": "Q1", "unit_multiplier": 1000,
     "balance_sheet": K(), "income_statement": q1_2026, "cash_flow": K(), "notes": K()},
    # 2025-09-30 資產負債表未在本次取得之文件中披露（未下載 FY2025/26 中期報告原檔），故只入損益與現金流
    {"period_id": "2026H1", "period_type": "H1", "unit_multiplier": 1000,
     "balance_sheet": K(), "income_statement": inc_2026h1, "cash_flow": cf_2026h1, "notes": K()},
    {"period_id": "2027Q1", "period_type": "Q1", "unit_multiplier": 1000,
     "balance_sheet": K(), "income_statement": q1_2027, "cash_flow": K(), "notes": K()},
    {"period_id": "2027H1", "period_type": "H1", "unit_multiplier": 1000,
     "balance_sheet": bs_2026h1, "income_statement": inc_2027h1, "cash_flow": cf_2027h1, "notes": notes_2027h1},
]

meta = {
    "stock_code": "00992.HK",
    "company_name": "聯想集團有限公司 Lenovo Group Limited",
    "market": "HKEX",
    "accounting_standard": "HKFRS (≡IFRS)",
    "industry": "通用製造與硬科技（PC／AI 伺服器）",
    "unit_multiplier": 1000,
    "currency": "USD",
    "fiscal_year_end": "3月31日",
    "source_docs": [
        "00992_2025年報_20260626.pdf（FY2025/26 年報，頁173-181 三表；第4頁財務摘要；第267頁五年財務摘要；附註3,18,19,20,24,25,36）",
        "00992_2026中期報告_20261207.pdf（FY2026/27 中期報告，綜合損益表／資產負債表／現金流量表；附註2,3,9,10,14,15,18）",
        "Q1 FY2025/26 與 Q1 FY2026/27 = 中報「六個月」欄 − 「三個月」欄（Python 倒推）",
    ],
    "definition_notes": {
        "monetary_funds": "採 HKFRS 現金流量表口徑「現金及現金等價物」；3–12 個月到期銀行存款另列 notes.cash_and_deposits_total/bank_deposits，其中受限存款 FY2025 57,146、FY2026 79,971（中期報告未拆分披露）。",
        "other_income": "已剔除認股權證衍生負債公允值變動及 FVTPL 金融資產公允值變動，只保留經常性其他經營收入／（費用）。",
        "interest_expenses": "銀行貸款及透支利息＋可換股債券利息＋票據利息＋租賃負債利息＋保理成本（不含認沽期權利息及其他）。",
        "goodwill": "FY2026 商譽 4,933（IDG 3,298＋ISG 1,026＋SSG 609），另可使用年期不確定商標 1,270；FY2027H1 商譽 4,873＋商標 1,326＝6,199（待分配 345）。",
    },
}

out = {"meta": meta, "periods": periods}
with open("workspace/raw_extracted.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("wrote workspace/raw_extracted.json")
print("Q1 FY2026/27 (= H1 - Q2):", {k: round(v, 0) for k, v in q1_2027.items()})
print("Q1 FY2025/26 (= H1 - Q2):", {k: round(v, 0) for k, v in q1_2026.items()})