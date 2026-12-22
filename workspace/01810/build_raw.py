#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小米集團－Ｗ (01810.HK) 財報原始數據結構化建構腳本
所有數據嚴格源自三份港交所官方 PDF 之 Qwen3.5-OCR 輸出：
  1. workspace/01810/01810_2025年報_20260428.pdf -> workspace/01810/01810_FY2025_ocr.md
  2. workspace/01810/01810_2026中期報告_20260923.pdf -> workspace/01810/01810_2026H1_ocr.md
  3. workspace/01810/01810_2026Q3業績公告_20261124.pdf -> workspace/01810/01810_2026Q3_ocr.md
原表貨幣單位均為「人民幣千元」，故 unit_multiplier = 1000。
"""
import json
from pathlib import Path

RAW_DATA = {
    "meta": {
        "stock_code": "01810.HK",
        "company_name": "小米集團－Ｗ",
        "market": "HKEX",
        "accounting_standard": "IFRS",
        "industry": "消費電子與智能電動汽車",
        "currency": "RMB",
        "unit_multiplier": 1000,
        "sources": {
            "FY2025": "companies/01810_小米集團－Ｗ/reports/01810_2025年報_20260428.pdf",
            "2026H1": "companies/01810_小米集團－Ｗ/reports/01810_2026中期報告_20260923.pdf",
            "2026Q3": "companies/01810_小米集團－Ｗ/reports/01810_2026Q3業績公告_20261124.pdf",
        },
    },
    "periods": [
        # =====================================================================
        # 1. 2024FY (源自 2025 年報比較數，單位：人民幣千元)
        # =====================================================================
        {
            "period_id": "2024FY",
            "period_type": "FY",
            "unit_multiplier": 1000,
            "source_ref": "01810_2025年報_20260428.pdf (PDF p.270-279, 337-404)",
            "balance_sheet": {
                # 資產總額與主要資產項目 (p.272)
                "total_assets": 403155289,
                "monetary_funds": 33661442 + 5476417,  # 現金及現金等價物 33,661,442 + 受限制現金 5,476,417 (p.272)
                "restricted_cash": 5476417,             # 受限制現金 (p.272)
                "term_bank_deposits_current": 36350271,
                "term_bank_deposits_non_current": 58520305,
                "trading_financial_assets": 28123777 + 1681062,  # 短期FVTPL + 短期FVOCI (p.272)
                "debt_investments": 36350271 + 58520305 + 700163 + 3219462,  # 定存(流+非流) + 攤餘成本(流+非流)
                "other_non_current_financial_assets": 62112188,  # 長期FVTPL投資 (p.272)
                "long_term_equity_investments": 6151055,         # 按權益法入賬之投資 (p.272)
                "accounts_receivable": 14588579,                 # 貿易應收款項及應收票據 (p.272)
                "receivables_financing": 1255767,                # 按FVOCI應收票據 (p.272)
                "loan_receivables": 12261490,                    # 應收貸款 (p.272)
                "other_receivables": 29100116,                   # 預付款項及其他應收款項 (p.272)
                "inventory": 62509682,                           # 存貨 (p.272)
                "fixed_assets": 18087583 - 4121183,              # 物業廠房及設備扣除在建工程 (p.356)
                "cip": 4121183,                                  # 在建工程 (p.356)
                "ppe_total": 18087583,
                "intangible_assets_ex_goodwill": 8152721 - 1696639,
                "goodwill": 1696639,                             # 商譽 (p.359)
                "deferred_tax_assets": 2781982,
                "other_non_current_assets": 18421227,
                # 負債與權益 (p.272-273)
                "total_liabilities": 213950170,
                "total_equity": 189205119,
                "equity_parent": 188737777,
                "minority_equity": 467342,
                "short_term_borrowings": 13327297,               # 流動借款 (含2027可轉債5,360,358, p.392)
                "long_term_borrowings": 17275721,                # 非流動借款 (p.392)
                "bonds_payable": 0,                              # 2024年底可轉債因2025.12可回售日列於流動借款
                "non_current_liab_due_1y": 2238842,              # 流動租賃負債 (p.362)
                "lease_liabilities": 3169514,                    # 非流動租賃負債 (p.362)
                "accounts_payable": 98280585,                    # 貿易應付款項 (p.273)
                "contract_liabilities": 16581252,                # 客戶預付款 (p.273)
                "provisions_current": 7001687,
                "provisions_non_current": 1695063,
            },
            "income_statement": {
                # (p.270)
                "revenue": 365906350,
                "operating_cost": 289346156,
                "taxes_and_surcharges": 0,
                "selling_expenses": 25389628,
                "admin_expenses": 5601248,
                "rd_expenses": 24050484,
                "finance_expenses": 212447 - 3836204,            # 淨財務費用 = 財務成本 - 財務收入 = -3,623,757
                "interest_expenses": 1332145,                    # 借款、租賃及遞延代價利息開支 (p.345)
                "other_income": 1666779,                         # 其他收入 (p.270)
                "investment_income": 1050772 + 276845 - 10334,   # FVTPL公允價值變動 + 分佔聯營 + 其他收益淨額
                "operating_profit": 24502896,
                "profit_before_tax": 28126653,
                "income_tax": 4548204,
                "net_profit": 23578449,
                "net_profit_parent": 23658126,
                "minority_profit": -79677,
            },
            "cash_flow": {
                # (p.278-279)
                "ocf": 39295499,
                "icf": -35386391,
                "fcf": -3998976,
                "capex_cash_paid": 7297307,                      # 購買PPE、土地使用權及無形資產 (p.278)
                "beginning_cash_equivalents": 33631313,
                "ending_cash_equivalents": 33661442,
                "fx_effect_on_cash": 119997,
            },
            "parent_balance_sheet": {
                # 附註40 本公司財務狀況 (p.404)
                "total_assets": 67475405,
                "monetary_funds": 1520771,
                "prepayments_and_other_receivables": 22877669,
                "investments_in_subsidiaries": 42888797,
                "investments_equity_method": 188141,
                "fixed_assets": 27,
                "total_liabilities": 4010990,
                "total_equity": 63464415,
            },
            "parent_income_statement": {
                # 附註40(b) 本公司儲備變動之年度虧損 (p.406)
                "net_profit": -298913,
            },
            "notes": {
                "nc_liab_due_1y_non_interest": 0,
                "parent_ltei_subsidiaries": 42888797,
                "inventory_breakdown": {
                    "原材料": 14321504,
                    "製成品": 40837606,
                    "在製品": 5446620,
                    "備品備件": 3800223,
                    "其他": 579858,
                    "減值撥備": -2476129,
                },
                "non_ifrs_adjusted_net_profit_k": 27234531,      # p.30
                "sbc_expense_k": 3761843,                        # Note 28 p.389 (Non-IFRS表為3,719,482)
                "warranty_expense_k": 4447006,                   # Note 8 p.339
                "finance_income_k": 3836204,
                "finance_cost_total_k": 212447,
                "finance_cost_fund_investor_k": -1119698,
                "fv_change_fvtpl_k": 1050772,
                "share_of_associates_k": 276845,
                "other_gains_net_k": -10334,
                "investor_liabilities_k": 12445689,              # Note 18/35(c) p.367,399
                "ar_ageing_gross_k": {
                    "3m_within": 12652651,
                    "3_6m": 851454,
                    "6_12m": 526725,
                    "1_2y": 224018,
                    "over_2y": 875784,
                    "gross_total": 15130632,
                    "ecl_allowance": -542053,
                    "net_total": 14588579,
                },
                "ap_ageing_k": {
                    "3m_within": 68064824,
                    "3_6m": 18694125,
                    "6_12m": 9035928,
                    "1_2y": 1626560,
                    "over_2y": 859148,
                    "total": 98280585,
                },
                "related_party": {
                    "sales_to_associates_k": 353800,
                    "purchases_from_associates_k": 43724394,
                    "ar_associates_k": 95156,
                    "ap_associates_k": 10418355,
                    "prepay_other_ar_associates_k": 442112,
                    "other_ap_associates_k": 116504,
                },
                "india_restricted_cash_k": 4016462,
                "capex_mda_total_m": 10480.2,
                "capex_mda_phone_aiot_m": 6418.9,
                "capex_mda_ev_m": 4061.3,
                "ev_deliveries": 136854,
                "ev_asp_yuan": 234479,
                "smartphone_shipments_m": 168.5,
                "smartphone_asp_yuan": 1138.2,
            },
        },
        # =====================================================================
        # 2. 2025H1 (源自 2026 中期報告比較數，單位：人民幣千元，僅損益與現金流)
        # =====================================================================
        {
            "period_id": "2025H1",
            "period_type": "H1",
            "unit_multiplier": 1000,
            "source_ref": "01810_2026中期報告_20260923.pdf (PDF p.59, 65-66, 80-83)",
            "balance_sheet": {},
            "income_statement": {
                # (p.59)
                "revenue": 227249428,
                "operating_cost": 175742560,
                "taxes_and_surcharges": 0,
                "selling_expenses": 14977788,
                "admin_expenses": 3157238,
                "rd_expenses": 14475085,
                "finance_expenses": 1473866 - 2482491,           # -1,008,625
                "interest_expenses": 684161,                     # Note 9 p.83
                "other_income": 461212,
                "investment_income": 6190519 + 150395 + 863243,  # FVTPL + 聯營 + 其他收益淨額
                "operating_profit": 26562126,
                "profit_before_tax": 27570751,
                "income_tax": 4804842,
                "net_profit": 22765909,
                "net_profit_parent": 22828726,
                "minority_profit": -62817,
            },
            "cash_flow": {
                # (p.65-66)
                "ocf": 28054740,
                "icf": -60128639,
                "fcf": 34434304,
                "capex_cash_paid": 5085940,                      # 購買PPE、土地使用權及無形資產 (p.65)
                "beginning_cash_equivalents": 33661442,
                "ending_cash_equivalents": 36008030,
                "fx_effect_on_cash": -13817,
            },
            "notes": {
                "non_ifrs_adjusted_net_profit_k": 21506292,      # p.28
                "sbc_expense_k": 2363735,                        # Note 26 p.111
                "warranty_expense_k": 2656870,                   # Note 8 p.82
                "finance_income_k": 2482491,
                "finance_cost_total_k": 1473866,
                "finance_cost_fund_investor_k": 789705,
                "fv_change_fvtpl_k": 6190519,
                "share_of_associates_k": 150395,
                "other_gains_net_k": 863243,
                "capex_mda_total_m": 7597.5,
                "capex_mda_phone_aiot_m": 3287.4,
                "capex_mda_ev_m": 4310.1,
                "ev_deliveries": 157171,
                "ev_asp_yuan": 246247,
                "smartphone_shipments_m": 84.2,
                "smartphone_asp_yuan": 1141.4,
            },
        },
        # =====================================================================
        # 3. 2025Q3 (即 9M2025 累計口徑，源自 2026Q3 業績公告比較數，單位：人民幣千元)
        # =====================================================================
        {
            "period_id": "2025Q3",
            "period_type": "Q3",
            "unit_multiplier": 1000,
            "source_ref": "01810_2026Q3業績公告_20261124.pdf (PDF p.26, 32, 36, 39-40)",
            "balance_sheet": {},
            "income_statement": {
                # 截至2025年9月30日止九個月 (p.32)
                "revenue": 340370162,
                "operating_cost": 262927128,
                "taxes_and_surcharges": 0,
                "selling_expenses": 23287441,
                "admin_expenses": 5005435,
                "rd_expenses": 23534458,
                "finance_expenses": 3118126 - 3972267,           # -854,141
                # interest_expenses 本期未單獨披露（Q3公告無財務成本明細附註）
                "other_income": 2147854,
                "investment_income": 11673676 + 175539 + 2059486,
                "operating_profit": 41672255,
                "profit_before_tax": 42526396,
                "income_tax": 7503746,
                "net_profit": 35022650,
                "net_profit_parent": 35099600,
                "minority_profit": -76950,
            },
            "cash_flow": {
                # 截至2025年9月30日止九個月簡明現金流量表 (p.36)
                "ocf": 33528360,
                "icf": -62221104,
                "fcf": 30518153,
                # capex_cash_paid 9M簡明現金流量表未單獨披露
                "beginning_cash_equivalents": 33661442,
                "ending_cash_equivalents": 35547957,
                "fx_effect_on_cash": 61106,
            },
            "notes": {
                "non_ifrs_adjusted_net_profit_k": 32817233,      # p.26
                "sbc_expense_k": 3935320,                        # p.26 Non-IFRS調節表
                "warranty_expense_k": 4241431,                   # Note 3 p.40
                "finance_income_k": 3972267,
                "finance_cost_total_k": 3118126,
                "fv_change_fvtpl_k": 11673676,
                "share_of_associates_k": 175539,
                "other_gains_net_k": 2059486,
            },
        },
        # =====================================================================
        # 4. 2025FY (源自 2025 年報，單位：人民幣千元)
        # =====================================================================
        {
            "period_id": "2025FY",
            "period_type": "FY",
            "unit_multiplier": 1000,
            "source_ref": "01810_2025年報_20260428.pdf (PDF p.270-279, 337-405)",
            "balance_sheet": {
                # 資產總額與主要資產項目 (p.272)
                "total_assets": 508095967,
                "monetary_funds": 26914377 + 4578635,  # 現金及現金等價物 26,914,377 + 受限制現金 4,578,635 (p.272)
                "restricted_cash": 4578635,
                "term_bank_deposits_current": 51308666,
                "term_bank_deposits_non_current": 92045627,
                "trading_financial_assets": 29273546,            # 短期FVTPL投資 (p.272)
                "debt_investments": 51308666 + 92045627 + 200000 + 13405600,  # 定存(流+非流) + 攤餘成本(流+非流)
                "other_non_current_financial_assets": 80881337,  # 長期FVTPL投資 (p.272)
                "long_term_equity_investments": 6268209,         # 按權益法入賬之投資 (p.272)
                "accounts_receivable": 15239877,                 # 貿易應收款項及應收票據 (p.272)
                "loan_receivables": 12580269,
                "other_receivables": 33725967,                   # 預付款項及其他應收款項 (p.272)
                "inventory": 80989452,
                "fixed_assets": 27950293 - 6911904,              # 物業廠房及設備扣除在建工程 (p.355)
                "cip": 6911904,                                  # 在建工程 (p.355)
                "ppe_total": 27950293,
                "intangible_assets_ex_goodwill": 8319373 - 1696639,
                "goodwill": 1696639,                             # 商譽 (p.358)
                "deferred_tax_assets": 3636008,
                "other_non_current_assets": 20778731,
                # 負債與權益 (p.272-273)
                "total_liabilities": 241772698,
                "total_equity": 266323269,
                "equity_parent": 266218661,
                "minority_equity": 104608,
                "short_term_borrowings": 13202226,               # 流動借款 (p.392)
                "long_term_borrowings": 22921433 - 5120855,      # 非流動銀行借款 (不含可轉債) = 17,800,578 (p.392)
                "bonds_payable": 5120855,                        # 2027可換股債券 (p.392)
                "non_current_liab_due_1y": 2079368,              # 流動租賃負債 (p.362)
                "lease_liabilities": 3634869,                    # 非流動租賃負債 (p.362)
                "accounts_payable": 110699472,
                "contract_liabilities": 19272778,                # 客戶預付款 (p.273)
                "provisions_current": 7229961,
                "provisions_non_current": 3652246,
            },
            "income_statement": {
                # (p.270)
                "revenue": 457286687,
                "operating_cost": 355480840,
                "taxes_and_surcharges": 0,
                "selling_expenses": 33214338,
                "admin_expenses": 6653026,
                "rd_expenses": 33132201,
                "finance_expenses": 3634735 - 5380680,           # -1,745,945
                "interest_expenses": 1265754,                    # Note 10 p.345
                "other_income": 2736940,
                "investment_income": 13311733 + 326127 + 2719838,
                "operating_profit": 47900920,
                "profit_before_tax": 49646865,
                "income_tax": 8080426,
                "net_profit": 41566439,
                "net_profit_parent": 41643389,
                "minority_profit": -76950,
            },
            "cash_flow": {
                # (p.278-279)
                "ocf": 34142377,
                "icf": -71678727,
                "fcf": 30765864,
                "capex_cash_paid": 12769155,                     # 購買PPE、土地使用權及無形資產 (p.278)
                "beginning_cash_equivalents": 33661442,
                "ending_cash_equivalents": 26914377,
                "fx_effect_on_cash": 23421,
            },
            "parent_balance_sheet": {
                # 附註40 本公司財務狀況 (p.404)
                "total_assets": 105970743,
                "monetary_funds": 1549454,
                "prepayments_and_other_receivables": 55583791,
                "investments_in_subsidiaries": 48273282,
                "investments_equity_method": 564180,
                "fixed_assets": 36,
                "total_liabilities": 5225528,
                "total_equity": 100745215,
            },
            "parent_income_statement": {
                # 附註40(b) 本公司儲備變動之年度利潤 (p.405)
                "net_profit": 340432,
            },
            "notes": {
                "nc_liab_due_1y_non_interest": 0,
                "parent_ltei_subsidiaries": 48273282,
                "inventory_breakdown": {
                    "原材料": 23974417,
                    "製成品": 50094764,
                    "在製品": 4658465,
                    "備品備件": 3999973,
                    "其他": 1264219,
                    "減值撥備": -3002386,
                },
                "inventory_by_segment_k": {
                    "手機×AIoT": 74758465,
                    "智能電動汽車及AI等創新業務": 6230987,
                },
                "non_ifrs_adjusted_net_profit_k": 39166303,      # p.30
                "sbc_expense_k": 5365075,                        # Note 28 p.389
                "warranty_expense_k": 5774924,                   # Note 8 p.339
                "finance_income_k": 5380680,
                "finance_cost_total_k": 3634735,
                "finance_cost_fund_investor_k": 2368981,
                "fv_change_fvtpl_k": 13311733,
                "share_of_associates_k": 326127,
                "other_gains_net_k": 2719838,
                "investor_liabilities_k": 13906689,              # Note 18/35(c) p.367,399 (非流動12,773,216 + 流動1,133,473)
                "fvtpl_lt_breakdown_k": {
                    "ordinary_shares": 19944672,
                    "preferred_shares": 35198710,
                    "wealth_management": 21562313,
                    "other_investments": 4175642,
                },
                "cash_reserve_reported_yi": 2326.0,              # MD&A p.32
                "ar_ageing_gross_k": {
                    "3m_within": 11963353,
                    "3_6m": 1806243,
                    "6_12m": 1117839,
                    "1_2y": 427200,
                    "over_2y": 234403,
                    "gross_total": 15549038,
                    "ecl_allowance": -309161,
                    "net_total": 15239877,
                },
                "ap_ageing_k": {
                    "3m_within": 93538383,
                    "3_6m": 11379071,
                    "6_12m": 3169615,
                    "1_2y": 978245,
                    "over_2y": 1634158,
                    "total": 110699472,
                },
                "related_party": {
                    "sales_to_associates_k": 150964,
                    "purchases_from_associates_k": 35977646,
                    "ar_associates_k": 721419,
                    "ap_associates_k": 2405240,
                    "prepay_other_ar_associates_k": 2571096,
                    "other_ap_associates_k": 152458,
                },
                "india_restricted_cash_k": 3784968,
                "mainland_china_cash_controlled_k": 112661878,   # Note 11(a)(c) p.349
                "capex_mda_total_m": 18157.0,
                "capex_mda_phone_aiot_m": 6133.2,
                "capex_mda_ev_m": 12023.8,
                "ev_deliveries": 411082,
                "ev_asp_yuan": 251171,
                "smartphone_shipments_m": 165.2,
                "smartphone_asp_yuan": 1128.7,
                "shares_issued_end_k": 26047235,                 # Note 25 p.378 (A類4,511,553,144 + B類21,535,682,134)
                "shares_class_a": 4511553144,
                "shares_class_b": 21535682134,
                "treasury_shares_k": 133607,
                "weighted_avg_shares_basic_k": 25656635,
                "weighted_avg_shares_diluted_k": 26695326,
            },
        },
        # =====================================================================
        # 5. 2026H1 (源自 2026 中期報告，單位：人民幣千元)
        # =====================================================================
        {
            "period_id": "2026H1",
            "period_type": "H1",
            "unit_multiplier": 1000,
            "source_ref": "01810_2026中期報告_20260923.pdf (PDF p.59-66, 80-119)",
            "balance_sheet": {
                # (p.61-62)
                "total_assets": 516040794,
                "monetary_funds": 37252369 + 4138063,  # 現金及現金等價物 37,252,369 + 受限制現金 4,138,063
                "restricted_cash": 4138063,
                "term_bank_deposits_current": 62465572,
                "term_bank_deposits_non_current": 65710773,
                "trading_financial_assets": 21505612,            # 短期FVTPL投資 (p.61)
                "debt_investments": 62465572 + 65710773 + 500000 + 16008606,  # 定存(流+非流) + 攤餘成本(流+非流)
                "other_non_current_financial_assets": 85343013,  # 長期FVTPL投資 (p.61)
                "long_term_equity_investments": 6614910,         # 按權益法入賬之投資 (p.61)
                "accounts_receivable": 19773065,                 # 貿易應收款項及應收票據 (p.61)
                "loan_receivables": 13089949,
                "other_receivables": 34167707,
                "inventory": 84882115,
                "fixed_assets": 29077133 - 8364473,              # 物業廠房及設備扣除在建工程 (p.89)
                "cip": 8364473,                                  # 在建工程 (p.89)
                "ppe_total": 29077133,
                "intangible_assets_ex_goodwill": 10863229 - 1696639,
                "goodwill": 1696639,                             # 商譽 (p.90)
                "deferred_tax_assets": 4016785,
                "other_non_current_assets": 20631893,
                # 負債與權益 (p.62)
                "total_liabilities": 246221392,
                "total_equity": 269819402,
                "equity_parent": 269699912,
                "minority_equity": 119490,
                "short_term_borrowings": 9706402,                # 流動借款 (p.102)
                "long_term_borrowings": 29570360 - 5078157,      # 非流動銀行借款 (不含可轉債) = 24,492,203 (p.102)
                "bonds_payable": 5078157,                        # 2027可換股債券 (p.102)
                "non_current_liab_due_1y": 1600920,              # 流動租賃負債 (p.97)
                "lease_liabilities": 3439842,                    # 非流動租賃負債 (p.97)
                "accounts_payable": 118328052,
                "contract_liabilities": 18563761,
                "provisions_current": 8242106,
                "provisions_non_current": 3443191,
            },
            "income_statement": {
                # 截至2026年6月30日止六個月 (p.59)
                "revenue": 208063227,
                "operating_cost": 164644189,
                "taxes_and_surcharges": 0,
                "selling_expenses": 16924978,
                "admin_expenses": 3112071,
                "rd_expenses": 18185665,
                "finance_expenses": 1454927 - 2566152,           # -1,111,225
                "interest_expenses": 638678,                     # Note 9 p.83
                "other_income": 3245020,
                "investment_income": 7306176 + 86198 + 349095,
                "operating_profit": 16182813,
                "profit_before_tax": 17294038,
                "income_tax": 3096085,
                "net_profit": 14197953,
                "net_profit_parent": 14185525,
                "minority_profit": 12428,
            },
            "cash_flow": {
                # (p.65-66)
                "ocf": 2050234,
                "icf": 18222664,
                "fcf": -9704493,
                "capex_cash_paid": 3773539,                      # 購買PPE、土地使用權及無形資產 (p.65)
                "beginning_cash_equivalents": 26914377,
                "ending_cash_equivalents": 37252369,
                "fx_effect_on_cash": -230413,
            },
            "notes": {
                "nc_liab_due_1y_non_interest": 0,
                "inventory_breakdown": {
                    "原材料": 45260017,
                    "製成品": 33165578,
                    "在製品": 4126939,
                    "備品備件": 3725716,
                    "其他": 1436581,
                    "減值撥備": -2832716,
                },
                "inventory_by_segment_k": {
                    "手機×AIoT": 77997639,
                    "智能電動汽車及AI等創新業務": 6884476,
                },
                "non_ifrs_adjusted_net_profit_k": 12291208,      # p.27
                "sbc_expense_k": 2321102,                        # Note 26 p.111
                "warranty_expense_k": 2291469,                   # Note 8 p.82
                "finance_income_k": 2566152,
                "finance_cost_total_k": 1454927,
                "finance_cost_fund_investor_k": 816249,
                "fv_change_fvtpl_k": 7306176,
                "share_of_associates_k": 86198,
                "other_gains_net_k": 349095,
                "investor_liabilities_non_current_k": 14232160,  # Note 27 p.112
                "fvtpl_lt_breakdown_k": {
                    "ordinary_shares": 18582791,
                    "preferred_shares": 38243530,
                    "wealth_management": 19890149,
                    "other_investments": 8626543,
                },
                "cash_reserve_reported_yi": 2193.0,              # MD&A p.29
                "ar_ageing_gross_k": {
                    "3m_within": 15742405,
                    "3_6m": 2778286,
                    "6_12m": 854785,
                    "1_2y": 516574,
                    "over_2y": 213985,
                    "gross_total": 20106035,
                    "ecl_allowance": -332970,
                    "net_total": 19773065,
                },
                "ap_ageing_k": {
                    "3m_within": 105094221,
                    "3_6m": 8520133,
                    "6_12m": 2273746,
                    "1_2y": 738018,
                    "over_2y": 1701934,
                    "total": 118328052,
                },
                "related_party": {
                    "sales_to_associates_k": 198751,
                    "purchases_from_associates_k": 7092093,
                    "ar_associates_k": 1254751,
                    "ap_associates_k": 6244556,
                    "prepay_other_ar_associates_k": 4595392,
                    "other_ap_associates_k": 161531,
                },
                "india_restricted_cash_k": 3535831,
                "capex_mda_total_m": 6894.6,
                "capex_mda_phone_aiot_m": 3017.9,
                "capex_mda_ev_m": 3876.7,
                "ev_deliveries": 185055,
                "ev_asp_yuan": 231848,
                "smartphone_shipments_m": 65.0,
                "smartphone_asp_yuan": 1329.7,
                "shares_issued_end_k": 25785369,                 # Note 23 p.99-100 (A類4,443,616,133 + B類21,341,753,161)
                "shares_class_a": 4443616133,
                "shares_class_b": 21341753161,
                "treasury_shares_k": 81124,
                "weighted_avg_shares_basic_k": 25748943,
                "weighted_avg_shares_diluted_k": 26451879,
            },
        },
        # =====================================================================
        # 6. 2026Q3 (即 9M2026 累計口徑，源自 2026Q3 業績公告，單位：人民幣千元)
        # =====================================================================
        {
            "period_id": "2026Q3",
            "period_type": "Q3",
            "unit_multiplier": 1000,
            "source_ref": "01810_2026Q3業績公告_20261124.pdf (PDF p.26-44)",
            "balance_sheet": {
                # (p.34-35)
                "total_assets": 534011292,
                "monetary_funds": 38442969 + 4234142,  # 現金及現金等價物 38,442,969 + 受限制現金 4,234,142
                "restricted_cash": 4234142,
                "term_bank_deposits_current": 56537448,
                "term_bank_deposits_non_current": 56324577,
                "trading_financial_assets": 12321762,            # 短期FVTPL投資 (p.34)
                "debt_investments": 56537448 + 56324577 + 2247158 + 15269608,  # 定存(流+非流) + 攤餘成本(流+非流)
                "other_non_current_financial_assets": 90595675,  # 長期FVTPL投資 (p.34)
                "long_term_equity_investments": 6661096,         # 按權益法入賬之投資 (p.34)
                "accounts_receivable": 19088825,                 # 貿易應收款項及應收票據 (p.34)
                "loan_receivables": 11830765,
                "other_receivables": 46686295,                   # 預付款項及其他應收款項 (p.34)
                "inventory": 108304061,
                "ppe_total": 29490004,                           # Q3公告無在建工程明細，暫全部歸入 fixed_assets
                "fixed_assets": 29490004,
                # cip 本期未單獨披露
                "intangible_assets_total": 10830526,
                "goodwill": 1696639,                             # 商譽歷史無減值亦無新增併購，沿用2026H1經審閱值1,696,639；純粹未單獨拆列於notes說明
                "deferred_tax_assets": 4181074,
                "other_non_current_assets": 20965307,
                # 負債與權益 (p.35)
                "total_liabilities": 261616811,
                "total_equity": 272394481,
                "equity_parent": 272274215,
                "minority_equity": 120266,
                "short_term_borrowings": 17547096,               # 流動借款 (p.43 Note 9)
                "long_term_borrowings": 27906615 - 5080025,      # 非流動銀行借款 (不含可轉債) = 22,826,590 (p.43 Note 9)
                "bonds_payable": 5080025,                        # 2027可換股債券 (p.43 Note 9)
                # non_current_liab_due_1y / lease_liabilities 在Q3公告未單獨披露
                "accounts_payable": 113588776,
                "contract_liabilities": 18107779,
                "provisions_current": 8387448,
                "provisions_non_current": 3582896,
            },
            "income_statement": {
                # 截至2026年9月30日止九個月 (p.32)
                "revenue": 315302752,
                "operating_cost": 250269207,
                "taxes_and_surcharges": 0,
                "selling_expenses": 25507288,
                "admin_expenses": 4765347,
                "rd_expenses": 27428236,
                "finance_expenses": 4626125 - 3764753,           # +861,372 (淨財務成本)
                # interest_expenses 本期未單獨披露（Q3公告無財務成本明細附註）
                "other_income": 3834567,
                "investment_income": 10981414 + 167555 + 438553,
                "operating_profit": 22754763,
                "profit_before_tax": 21893391,
                "income_tax": 3819182,
                "net_profit": 18074209,
                "net_profit_parent": 18061106,
                "minority_profit": 13103,
            },
            "cash_flow": {
                # 截至2026年9月30日止九個月簡明現金流量表 (p.36)
                "ocf": -20984274,
                "icf": 39275688,
                "fcf": -6444157,
                # capex_cash_paid 9M簡明現金流量表未單獨披露
                "beginning_cash_equivalents": 26914377,
                "ending_cash_equivalents": 38442969,
                "fx_effect_on_cash": -318665,
            },
            "notes": {
                "nc_liab_due_1y_non_interest": 0,
                "inventory_breakdown": {
                    "原材料": 58903465,
                    "製成品": 41883435,
                    "在製品": 4923965,
                    "備品備件": 4107302,
                    "其他": 1027509,
                    "減值撥備": -2541615,
                },
                "inventory_by_segment_k": {
                    "手機×AIoT": 98035974,
                    "新能源汽車及AI等創新業務": 10268087,
                },
                "non_ifrs_adjusted_net_profit_k": 17175059,      # p.26 (9M)
                "sbc_expense_k": 3239158,                        # p.26 Non-IFRS調節表 (9M)
                "warranty_expense_k": 3631131,                   # Note 3 p.40 (9M)
                "finance_income_k": 3764753,
                "finance_cost_total_k": 4626125,
                "fund_investor_fv_change_non_ifrs_9m_k": 4233269,  # p.26 Non-IFRS調節表
                "fv_change_fvtpl_k": 10981414,
                "share_of_associates_k": 167555,
                "other_gains_net_k": 438553,
                "fvtpl_lt_breakdown_k": {
                    "ordinary_shares": 25020266,
                    "preferred_shares": 39229097,
                    "wealth_management": 19787068,
                    "other_investments": 6559244,
                },
                "cash_reserve_reported_yi": 1969.0,              # MD&A p.27
                "ar_ageing_gross_k": {
                    "3m_within": 15852000,
                    "3_6m": 1451339,
                    "6_12m": 1334993,
                    "1_2y": 622915,
                    "over_2y": 198176,
                    "gross_total": 19459423,
                    "ecl_allowance": -370598,
                    "net_total": 19088825,
                },
                "ap_ageing_k": {
                    "3m_within": 103526790,
                    "3_6m": 6640101,
                    "6_12m": 1251292,
                    "1_2y": 589756,
                    "over_2y": 1580837,
                    "total": 113588776,
                },
                "india_restricted_cash_k": 3460725,              # Note 12 p.44
                "weighted_avg_shares_basic_9m_k": 25696040,      # Note 5 p.40
                "weighted_avg_shares_diluted_9m_k": 26354511,    # Note 5 p.41
                "weighted_avg_shares_basic_q3_k": 25637408,      # Note 5 p.40
                "weighted_avg_shares_diluted_q3_k": 26178124,    # Note 5 p.41
                "undisclosed_in_q3_announcement": [
                    "在建工程(CIP)及物業廠房及設備明細",
                    "商譽單獨拆分(Q3無形資產合並列報，未披露商譽附註，沿用2026H1經審閱金額16.97億元)",
                    "租賃負債(流動與非流動)及使用權資產明細",
                    "投資者負債(湖北基金及北京基金)餘額明細",
                    "財務成本利息開支 vs 基金投資者公允價值變動明細(僅Non-IFRS表披露投資者金融負債價值變動)",
                    "9M2026現金流量表細項(含購買PPE/無形資產資本開支現金流出、營運資金變動明細)",
                    "關聯方交易及期末應收應付聯營公司餘額",
                    "期末分類別已發行股本(A類/B類)及庫存股份變動表(僅披露購回與A轉B註銷數)",
                    "母公司財務狀況表(僅於年報附註40披露)",
                ],
            },
        },
    ],
}


def main() -> None:
    out_path = Path("workspace/01810/raw_extracted.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(RAW_DATA, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] 已生成 {out_path}（{len(RAW_DATA['periods'])} 個會計期間）")


if __name__ == "__main__":
    main()
