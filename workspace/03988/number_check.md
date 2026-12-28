# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/03988/report_v1.md` |
| 對照底稿 | `workspace/03988/verified_metrics.json`, `workspace/03988/report_metrics.json`, `workspace/03988/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 680 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 366 |
| `ROUNDED_MATCH`（報告取整吻合） | 63 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 99 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 152 |
| JSON 自動命中率 | 63.1% (429/680) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L19 | `1.00%` | pct | 1 | 1.0600 | 0.0600 | `report_metrics::valuation_and_scenarios.gw_intang_pct_of_ord_eq_q3` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1. |
| L19 | `0.52 倍` | multiple | 0.52 | 0.5000 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1. |
| L19 | `HK$5.08` | amount_unit | 5.08 | 5.0000 | 0.0800 | `report_metrics::peer_comparison_snapshot.metrics.pe_ttm.peer_count` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1. |
| L26 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| 紅 \| 借出的錢收得回多少（9 月底） \| 不良 1.22% \| 四大行最低，惟撥備覆蓋率跌破 200% 至 |
| L28 | `+8.78%` | pct | 8.78 | 8.8200 | 0.0400 | `report_metrics::capital_quality_8a.2026H1.at1_share_of_total_cap_pct` | \| 綠 \| 派息與回報（2026 中期／近 12 月） \| 息率 4.57% \| 中期息提至 ¥0.1190/股 |
| L52 | `1.57%` | pct | 1.57 | 1.5500 | 0.0200 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | \| **中銀香港集團（持股 66.06%）** \| 456.9 \| 15.16% \| 251.9 \| **15 |
| L52 | `0.99%` | pct | 0.99 | 1.0600 | 0.0700 | `report_metrics::valuation_and_scenarios.gw_intang_pct_of_ord_eq_q3` | \| **中銀香港集團（持股 66.06%）** \| 456.9 \| 15.16% \| 251.9 \| **15 |
| L55 | `-0.10%` | pct | -0.1 | 0.0000 | 0.1000 | `verified_metrics::periods_verified[2024FY].ratios.other_income_share_of_op_pct` | \| **分部間抵銷** \| -5.9 \| -0.20% \| -1.6 \| -0.10% \| 內部資金轉移定價 |
| L78 | `28.77%` | pct | 28.77 | 28.6700 | 0.1000 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.net_gains_financial_investments.yoy_pct` | \| **營業費用**（成本收入比） \| -2,357.7（28.77%） \| -2,566.2（27.84%） \ |
| L78 | `27.84%` | pct | 27.84 | 27.7700 | 0.0700 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | \| **營業費用**（成本收入比） \| -2,357.7（28.77%） \| -2,566.2（27.84%） \ |
| L89 | `8.70%` | pct | 8.7 | 8.6600 | 0.0400 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.fee_expense.mag_yoy_pct` | **一個好消息：淨息差止跌回穩，核心利差收入重拾雙位數增長。** 2026 年境內貸款市場報價利率（LPR）連續 19  |
| L95 | `0.12%` | pct | 0.12 | 0.0700 | 0.0500 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_fee_income.yoy_pct` | - **正反兩解**：審慎視角認為，此類處置收益屬於不可持續的「一次性補血」；積極視角指出，上半年 AC 債券處置收益僅 |
| L97 | `4.3 億元` | amount_yi | 4.3 | 4.2100 | 0.0900 | `raw_extracted::periods[2025FY].notes.loan_allowance_fvoci` | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達  |
| L97 | `0.182%` | pct | 0.182 | 0.2200 | 0.0380 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_vs_median_pct` | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達  |
| L101 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | > [!TLDR] 本章一句話：表觀 1.22% 的不良率雖是國有四大行最低，但穿透附註後亮起兩盞紅燈——境內個人住房貸 |
| L103 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | **先看五維信貸體檢：對公與海外略緩，但境內零售按揭暗雷爆發。** 很多投資者看到中國銀行不良貸款率由 2024 年末  |
| L107 | `1.23%` | pct | 1.23 | 1.2600 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **不良貸款餘額／不良率** \| 2,687.8 / 1.25% \| 2,880.4 / 1.23% \| 3 |
| L107 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **不良貸款餘額／不良率** \| 2,687.8 / 1.25% \| 2,880.4 / 1.23% \| 3 |
| L107 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **不良貸款餘額／不良率** \| 2,687.8 / 1.25% \| 2,880.4 / 1.23% \| 3 |
| L107 | `13.1%` | pct | 13.1 | 13.0200 | 0.0800 | `report_metrics::effective_tax_rate_and_wedge.Q3_2025.etr_pct` | \| **不良貸款餘額／不良率** \| 2,687.8 / 1.25% \| 2,880.4 / 1.23% \| 3 |
| L110 | `1.19%` | pct | 1.19 | 1.2600 | 0.0700 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **總逾期貸款／逾期率** \| 2,561.0 / 1.19% \| 2,959.4 / 1.26% \| ** |
| L110 | `1.36%` | pct | 1.36 | 1.4000 | 0.0400 | `report_metrics::balance_sheet_and_funding.2026H1.oci_parent_pct_of_cet1_or_eq` | \| **總逾期貸款／逾期率** \| 2,561.0 / 1.19% \| 2,959.4 / 1.26% \| ** |
| L112 | `66.34%` | pct | 66.34 | 66.2900 | 0.0500 | `report_metrics::revenue_quality.2026H1.nii_share_pct` | \| **逾期 >90 天／不良偏離度** \| 66.34% \| 71.78% \| **72.16%** \| * |
| L112 | `71.78%` | pct | 71.78 | 71.8700 | 0.0900 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage3_cov_2025FY_pct` | \| **逾期 >90 天／不良偏離度** \| 66.34% \| 71.78% \| **72.16%** \| * |
| L113 | `6.10%` | pct | 6.1 | 6.1200 | 0.0200 | `report_metrics::balance_sheet_and_funding.2026H1.bonds_payable_pct_of_liab` | \| **境內對公房地產不良／不良率** \| 478.0 / 4.94% \| 605.2 / 6.26% \| 57 |
| L114 | `0.96%` | pct | 0.96 | 0.8900 | 0.0700 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.net_fee_income.yoy_pct` | \| **境內個人住房貸款（按揭）不良／率** \| 251.4 / 0.61% \| 238.8 / 0.60% \| |
| L123 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `1.14%` | pct | 1.14 | 1.1100 | 0.0300 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage1_cov_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `6.10%` | pct | 6.1 | 6.1200 | 0.0200 | `report_metrics::balance_sheet_and_funding.2026H1.bonds_payable_pct_of_liab` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `1.36%` | pct | 1.36 | -1.3300 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.target_vs_median_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `0.96%` | pct | 0.96 | -0.9000 | 0.0600 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.monetary_funds` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `2.11%` | pct | 2.11 | 2.1300 | 0.0200 | `report_metrics::asset_quality_5d.npl_and_buffers.2024FY.stage2_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `2.37%` | pct | 2.37 | 2.2900 | 0.0800 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `1.36%` | pct | 1.36 | -1.3300 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.target_vs_median_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L123 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由  |
| L126 | `1.00%` | pct | 1 | 1.0600 | 0.0600 | `report_metrics::valuation_and_scenarios.gw_intang_pct_of_ord_eq_q3` | - **下期驗證指標**：追蹤 2026 年報境內個人住房貸款不良率是否突破 **1.00%–1.10%**，以及逾期  |
| L128 | `16.0 億元` | amount_yi | 16 | 15.9400 | 0.0600 | `raw_extracted::periods[2024FY].balance_sheet.retirement_benefit_liabilities` | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元** |
| L130 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，19 |
| L137 | `10.90%` | pct | 10.9 | 10.8600 | 0.0400 | `report_metrics::revenue_quality.Q3_2026.net_fee_share_pct` | **先看資本純度與三道防線：家底乾淨，但消耗偏快。** 按銀行業資本質量記分卡（模組 8A）檢視，中國銀行的核心一級資本 |
| L141 | `-0.49pp` | pct | -0.49 | -0.4500 | 0.0400 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.ecl_charge.mag_yoy_pct` | \| **核心一級資本充足率（CET1）** \| 12.20% \| **12.53%** \| 12.04% \|  |
| L153 | `8.70%` | pct | 8.7 | 8.6600 | 0.0400 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.fee_expense.mag_yoy_pct` | 1. **分母膨脹超過內生上限**：按 2026 首九個月年化普通股股本回報率（8.70%）與中期派息率（31%）測算， |
| L154 | `1.65%` | pct | 1.65 | 1.5500 | 0.1000 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | 2. **分子遭到 OCI 儲備劇烈蒸發拖累**：2026 首九個月其他綜合收益淨額為 **-535.7 億元**，其中 |
| L158 | `8.78%` | pct | 8.78 | 8.8200 | 0.0400 | `report_metrics::capital_quality_8a.2026H1.at1_share_of_total_cap_pct` | > [!TLDR] 本章一句話：2026 年中期每股股息逆勢上調 8.78% 至 0.1190 元人民幣（派息率提至 3 |
| L170 | `+8.78%` | pct | 8.78 | 8.8200 | 0.0400 | `report_metrics::capital_quality_8a.2026H1.at1_share_of_total_cap_pct` | **再看分紅能力：派息比例小幅升級，母行儲備厚實但受資本約束。** 2025 年 6 月財政部定增使總股本擴大 **+9 |
| L170 | `HK$1.3945792` | amount_unit | 1.39458 | 1.3700 | 0.0246 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.personal_total.2026H1_ratio` | **再看分紅能力：派息比例小幅升級，母行儲備厚實但受資本約束。** 2025 年 6 月財政部定增使總股本擴大 **+9 |
| L178 | `0.45 倍` | multiple | 0.45 | 0.5000 | 0.0500 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | **先看同業橫向對標（2026 年 12 月 28 日收市，銀行業依規停用企業價值倍數）：** 經歷過去一年 **+36 |
| L183 | `4.72%` | pct | 4.72 | 4.7700 | 0.0500 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.total_assets` | \| 工商銀行（01398.HK） \| 7.960 \| 0.603 倍 \| 6.69 倍 \| 6.23 倍 \| |
| L184 | `4.54%` | pct | 4.54 | 4.5600 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \ |
| L184 | `9.36%` | pct | 9.36 | 9.3800 | 0.0200 | `report_metrics::revenue_quality.2024FY.other_op_share_pct` | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \ |
| L184 | `+37.01%` | pct | 37.01 | 36.9200 | 0.0900 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.net_margin_parent_pct` | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \ |
| L184 | `0.632 倍` | multiple | 0.632 | 0.6030 | 0.0290 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \ |
| L184 | `6.27 倍` | multiple | 6.27 | 6.3400 | 0.0700 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.peer_median` | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \ |
| L185 | `9.35%` | pct | 9.35 | 9.3800 | 0.0300 | `report_metrics::revenue_quality.2024FY.other_op_share_pct` | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| |
| L185 | `6.75 倍` | multiple | 6.75 | 6.6825 | 0.0675 | `verified_metrics::market_valuation.fx_rates.CNY=X` | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| |
| L186 | `7.68%` | pct | 7.68 | 7.7000 | 0.0200 | `report_metrics::revenue_quality.Q3_2025.trading_share_pct` | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| |
| L186 | `0.547 倍` | multiple | 0.547 | 0.5000 | 0.0470 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| |
| L186 | `7.14 倍` | multiple | 7.14 | 7.2100 | 0.0700 | `verified_metrics::market_valuation.target_quote.pe_ttm` | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| |
| L186 | `6.62 倍` | multiple | 6.62 | 6.6825 | 0.0625 | `verified_metrics::market_valuation.fx_rates.CNY=X` | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| |
| L187 | `4.87%` | pct | 4.87 | 4.8900 | 0.0200 | `report_metrics::revenue_quality.precious_metals_passthrough.2025H1.sales_pct_of_rev` | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| |
| L187 | `7.61%` | pct | 7.61 | 7.5700 | 0.0400 | `report_metrics::revenue_quality.2024FY.trading_plus_transfer_share_pct` | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| |
| L187 | `+3.68%` | pct | 3.68 | 3.7400 | 0.0600 | `report_metrics::ytd_9m2026_bs_changes.total_equity.ytd_pct` | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| |
| L187 | `0.523 倍` | multiple | 0.523 | 0.5000 | 0.0230 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| |
| L187 | `6.78 倍` | multiple | 6.78 | 6.6825 | 0.0975 | `verified_metrics::market_valuation.fx_rates.CNY=X` | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| |
| L196 | `3.41%` | pct | 3.41 | 3.3700 | 0.0400 | `report_metrics::ytd_9m2026_bs_changes.customer_deposits.ytd_pct` | 2. **A/H 折價與中銀香港折讓（結構性安全墊）**：同日 A 股（601988.SS）收報 **RMB 6.94* |
| L197 | `8.70%` | pct | 8.7 | 8.6600 | 0.0400 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.fee_expense.mag_yoy_pct` | 3. **經濟利潤錨與隱含要求回報**：按 2026 年 9 月底普通股每股淨資產 **HK$10.1602**（RMB |
| L197 | `7.55%` | pct | 7.55 | 7.5700 | 0.0200 | `report_metrics::revenue_quality.2024FY.trading_plus_transfer_share_pct` | 3. **經濟利潤錨與隱含要求回報**：按 2026 年 9 月底普通股每股淨資產 **HK$10.1602**（RMB |
| L197 | `10.5%` | pct | 10.5 | 10.5600 | 0.0600 | `report_metrics::revenue_quality.2025H1.other_op_share_pct` | 3. **經濟利潤錨與隱含要求回報**：按 2026 年 9 月底普通股每股淨資產 **HK$10.1602**（RMB |
| L199 | `0.45 倍` | multiple | 0.45 | 0.5000 | 0.0500 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | - **悲觀情景（0.45 倍市賬率）**：假設 2027 年重啟降息且零售撥備補提令股本回報率降至 7.5%，目標價  |
| L200 | `0.58 倍` | multiple | 0.58 | 0.5950 | 0.0150 | `verified_metrics::market_valuation.target_quote.pb` | - **基準情景（0.58 倍市賬率）**：假設淨息差穩於 1.25%–1.27%、股本回報率 8.3% 並逐步消化按揭 |
| L201 | `0.70 倍` | multiple | 0.7 | 0.6030 | 0.0970 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | - **樂觀情景（0.70 倍市賬率）**：假設撥備重返 200% 以上、股本回報率修復至 9.0% 並向農業銀行估值靠 |
| L211 | `1.65%` | pct | 1.65 | 1.5500 | 0.1000 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | \| 綠 \| 2. 2026 年末低息債券置換降本 \| 11–12 月贖回舊二級債與 200 億永續債，同時以 1. |
| L214 | `6.64%` | pct | 6.64 | 6.6800 | 0.0400 | `report_metrics::ytd_9m2026_bs_changes.gross_loans_incl_accrued.ytd_pct` | 1. **財政部 1,650 億元 A 股定向增發（核心資本一次性補血與短期攤薄）**：2025 年 6 月 17 日， |
| L215 | `1.65%` | pct | 1.65 | 1.5500 | 0.1000 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | 2. **2026 年 10–12 月評級上調與低成本資本債置換**：2026 年 10 月 27 日，惠譽（Fitch |
| L215 | `1.75%` | pct | 1.75 | 1.8000 | 0.0500 | `report_metrics::revenue_quality.2024FY.transfer_share_pct` | 2. **2026 年 10–12 月評級上調與低成本資本債置換**：2026 年 10 月 27 日，惠譽（Fitch |
| L216 | `1,524.3 億元` | amount_yi | 1524.3 | 1524.2000 | 0.1000 | `verified_metrics::periods_verified[2025H1].scale_yi.operating_profit` | 3. **中國東方資產管理公司 1,524.3 億元歷史遺留債券三度展期至 2035 年**：2025 年報附註五、18 |
| L216 | `1,524.3 億元` | amount_yi | 1524.3 | 1524.2000 | 0.1000 | `verified_metrics::periods_verified[2025H1].scale_yi.operating_profit` | 3. **中國東方資產管理公司 1,524.3 億元歷史遺留債券三度展期至 2035 年**：2025 年報附註五、18 |
| L234 | `0.96%` | pct | 0.96 | 0.8900 | 0.0700 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.net_fee_income.yoy_pct` | \| **居民房貸與先導風險池（按揭不良率與逾期 1–90 天）** \| 0.96%／1,171.7 億元 \| 境內 |
| L236 | `1.00%` | pct | 1 | 1.0600 | 0.0600 | `report_metrics::valuation_and_scenarios.gw_intang_pct_of_ord_eq_q3` | \| **撥備回補＋資本止跌＋股價回調（升級組合條件）** \| 198.30%／12.04%／HK$6.055 \|  |
| L236 | `0.52 倍` | multiple | 0.52 | 0.5000 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | \| **撥備回補＋資本止跌＋股價回調（升級組合條件）** \| 198.30%／12.04%／HK$6.055 \|  |
| L236 | `HK$5.08` | amount_unit | 5.08 | 5.0000 | 0.0800 | `report_metrics::peer_comparison_snapshot.metrics.pe_ttm.peer_count` | \| **撥備回補＋資本止跌＋股價回調（升級組合條件）** \| 198.30%／12.04%／HK$6.055 \|  |
| L237 | `1.24%` | pct | 1.24 | 1.2600 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **淨息差與盈利含金量（NIM 與實際稅率）** \| 1.27%／19.07% \| 淨息差**跌破 1.24% |
| L248 | `1.22%` | pct | 1.22 | 1.2600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | \| **2. 底子與信貸品質（五維不良穿透）** \| 25 \| **16** \| 加分：表觀不良率 1.22%  |
| L248 | `1.36%` | pct | 1.36 | 1.4000 | 0.0400 | `report_metrics::balance_sheet_and_funding.2026H1.oci_parent_pct_of_cet1_or_eq` | \| **2. 底子與信貸品質（五維不良穿透）** \| 25 \| **16** \| 加分：表觀不良率 1.22%  |
| L249 | `16.0 億元` | amount_yi | 16 | 15.9400 | 0.0600 | `raw_extracted::periods[2024FY].balance_sheet.retirement_benefit_liabilities` | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.3 |
| L281 | `0.45 倍` | multiple | 0.45 | 0.5000 | 0.0500 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.net_profit_cash_content_x` | - 悲觀情景（0.45 倍 P/B，ROE 7.5% / COE 13.5% / g 2.5%）：**HK$4.57（- |
| L282 | `0.58 倍` | multiple | 0.58 | 0.5950 | 0.0150 | `verified_metrics::market_valuation.target_quote.pb` | - 基準情景（0.58 倍 P/B，ROE 8.3% / COE 12.1% / g 3.0%）：**HK$5.89（- |
| L283 | `10.5%` | pct | 10.5 | 10.5600 | 0.0600 | `report_metrics::revenue_quality.2025H1.other_op_share_pct` | - 樂觀情景（0.70 倍 P/B，ROE 9.0% / COE 10.5% / g 3.0% 折讓撥備偏薄因素）：** |
| L283 | `0.70 倍` | multiple | 0.7 | 0.6030 | 0.0970 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | - 樂觀情景（0.70 倍 P/B，ROE 9.0% / COE 10.5% / g 3.0% 折讓撥備偏薄因素）：** |
| L0 | `fig3:2024 年末（%）[2]=1.78` | pct | 1.78 | 1.8000 | 0.0200 | `report_metrics::revenue_quality.2024FY.transfer_share_pct` | charts_v1.json fig3 (2024 年末（%）) |
| L0 | `fig3:2024 年末（%）[3]=1.73` | pct | 1.73 | 1.8000 | 0.0700 | `report_metrics::revenue_quality.2024FY.transfer_share_pct` | charts_v1.json fig3 (2024 年末（%）) |
| L0 | `fig3:2025 年末（%）[2]=1.95` | pct | 1.95 | 2.0000 | 0.0500 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.operating_profit` | charts_v1.json fig3 (2025 年末（%）) |
| L0 | `fig3:2026 年 6 月底（%）[0]=0.96` | pct | 0.96 | 0.8900 | 0.0700 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.net_fee_income.yoy_pct` | charts_v1.json fig3 (2026 年 6 月底（%）) |
| L0 | `fig3:2026 年 6 月底（%）[1]=2.11` | pct | 2.11 | 2.1300 | 0.0200 | `report_metrics::asset_quality_5d.npl_and_buffers.2024FY.stage2_pct` | charts_v1.json fig3 (2026 年 6 月底（%）) |
| L0 | `fig3:2026 年 6 月底（%）[2]=2.04` | pct | 2.04 | 2.0600 | 0.0200 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.net_profit.yoy_pct` | charts_v1.json fig3 (2026 年 6 月底（%）) |
| L0 | `fig3:2026 年 6 月底（%）[3]=2.37` | pct | 2.37 | 2.2900 | 0.0800 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | charts_v1.json fig3 (2026 年 6 月底（%）) |
| L0 | `fig6:H 股市賬率 P/B（倍）[0]=0.705` | pct | 0.705 | 0.6620 | 0.0430 | `report_metrics::dupont_roe.2025FY.roa_parent_pct` | charts_v1.json fig6 (H 股市賬率 P/B（倍）) |
| L0 | `fig6:H 股市賬率 P/B（倍）[4]=0.547` | pct | 0.547 | 0.5200 | 0.0270 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.non_interest_income.yoy_pct` | charts_v1.json fig6 (H 股市賬率 P/B（倍）) |
| L0 | `fig6:目標價／現價（港元）[2]=6.055` | pct | 6.055 | 6.0100 | 0.0450 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.operating_expenses.mag_yoy_pct` | charts_v1.json fig6 (目標價／現價（港元）) |
| L0 | `fig6:目標價／現價（港元）[3]=7.11` | pct | 7.11 | 7.1700 | 0.0600 | `report_metrics::ytd_9m2026_bs_changes.total_assets.ytd_pct` | charts_v1.json fig6 (目標價／現價（港元）) |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L6 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L7 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L7 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L7 | `10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L7 | `56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L7 | `36.37%` | pct | 36.37 | 36.3700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L7 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L7 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L12 | `56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L12 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L13 | `0.595 倍` | multiple | 0.595 | 0.5950 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L13 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L19 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L19 | `10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L19 | `56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L19 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L19 | `36.37%` | pct | 36.37 | 36.3700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L19 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L19 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L19 | `-2.68%` | pct | -2.68 | -2.6800 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.upside_downside_pct` | EXACT_MATCH |
| L19 | `12.20%` | pct | 12.2 | 12.2000 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.cet1_ratio_pct` | EXACT_MATCH |
| L19 | `1.10%` | pct | 1.1 | 1.1100 | 0.0100 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage1_cov_pct` | EXACT_MATCH |
| L19 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L19 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L24 | `+7.05%` | pct | 7.05 | 7.0500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L24 | `+10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L24 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L25 | `+5.53%` | pct | 5.53 | 5.5300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L25 | `+6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L25 | `27.23%` | pct | 27.23 | 27.2300 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.total_overseas_pbt_share_pct` | EXACT_MATCH |
| L26 | `+56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L27 | `1,650 億` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L27 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L27 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.cet1_ratio_pct` | EXACT_MATCH |
| L27 | `0.49pp` | pct | 0.49 | 0.4800 | 0.0100 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L28 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L29 | `80%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L29 | `8.15%` | pct | 8.15 | 8.1500 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L29 | `40%` | pct | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_percentile` | EXACT_MATCH |
| L29 | `0.595 倍` | multiple | 0.595 | 0.5950 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L31 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L45 | `411,084.5 億元` | amount_yi | 411084 | 411084.4900 | 0.0100 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | EXACT_MATCH |
| L45 | `+7.17%` | pct | 7.17 | 7.1700 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.total_assets.ytd_pct` | EXACT_MATCH |
| L45 | `26.51%` | pct | 26.51 | 26.5100 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026Q3.fin_inv_pct_of_assets` | EXACT_MATCH |
| L51 | `72.15%` | pct | 72.15 | 72.1500 | 0.0000 | `report_metrics::segments_and_parent_sub.2025FY.domestic_pbt_share_pct` | EXACT_MATCH |
| L51 | `72.86%` | pct | 72.86 | 72.8600 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.domestic_pbt_share_pct` | EXACT_MATCH |
| L51 | `94.03%` | pct | 94.03 | 94.0300 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.domestic_share_of_impairment_pct` | EXACT_MATCH |
| L51 | `93.08%` | pct | 93.08 | 93.0800 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.domestic_share_of_transfer_gains_pct` | EXACT_MATCH |
| L52 | `15.16%` | pct | 15.16 | 15.1600 | 0.0000 | `report_metrics::segments_and_parent_sub.2025FY.bochk_pbt_share_pct` | EXACT_MATCH |
| L52 | `15.46%` | pct | 15.46 | 15.4600 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.bochk_pbt_share_pct` | EXACT_MATCH |
| L52 | `61.43%` | pct | 61.43 | 61.4300 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.bochk_share_of_group_trading_pct` | EXACT_MATCH |
| L53 | `6.01%` | pct | 6.01 | 6.0100 | 0.0000 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.operating_expenses.mag_yoy_pct` | EXACT_MATCH |
| L53 | `5.32%` | pct | 5.32 | 5.3300 | 0.0100 | `report_metrics::effective_tax_rate_and_wedge.Q3_2025.minority_share_of_np_pct` | EXACT_MATCH |
| L54 | `6.87%` | pct | 6.87 | 6.8700 | 0.0000 | `report_metrics::segments_and_parent_sub.2025FY.other_overseas_pbt_share_pct` | EXACT_MATCH |
| L54 | `6.44%` | pct | 6.44 | 6.4400 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.other_overseas_pbt_share_pct` | EXACT_MATCH |
| L56 | `27.23%` | pct | 27.23 | 27.2300 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.total_overseas_pbt_share_pct` | EXACT_MATCH |
| L56 | `28.05%` | pct | 28.05 | 28.0500 | 0.0000 | `report_metrics::segments_and_parent_sub.2025FY.total_overseas_pbt_share_pct` | EXACT_MATCH |
| L62 | `40,913.4 億元` | amount_yi | 40913.4 | 40913.4000 | 0.0000 | `raw_extracted::periods[2026Q3].balance_sheet.interbank_deposits`（原表×1000000→億） | EXACT_MATCH |
| L62 | `+6.68%` | pct | 6.68 | 6.6800 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.gross_loans_incl_accrued.ytd_pct` | EXACT_MATCH |
| L62 | `+9.65%` | pct | 9.65 | 9.6500 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.at1_share_of_total_cap_pct` | EXACT_MATCH |
| L62 | `+12.82%` | pct | 12.82 | 12.8200 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.financial_investments_total.ytd_pct` | EXACT_MATCH |
| L62 | `+20.18%` | pct | 20.18 | 20.1800 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.debt_investments.ytd_pct` | EXACT_MATCH |
| L62 | `+3.37%` | pct | 3.37 | 3.3700 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.customer_deposits.ytd_pct` | EXACT_MATCH |
| L62 | `+28.36%` | pct | 28.36 | 28.3600 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.interbank_deposits.ytd_pct` | EXACT_MATCH |
| L62 | `+27.10%` | pct | 27.1 | 27.1000 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.due_to_central_banks.ytd_pct` | EXACT_MATCH |
| L62 | `+42.72%` | pct | 42.72 | 42.7200 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.interbank_borrowings.ytd_pct` | EXACT_MATCH |
| L62 | `92.45%` | pct | 92.45 | 92.4500 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.loan_to_deposit_change_check.2026Q3_gross_ldr_pct` | EXACT_MATCH |
| L62 | `20.90%` | pct | 20.9 | 20.9000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2024FY.wholesale_liab_pct_of_liab` | EXACT_MATCH |
| L62 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L66 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L66 | `10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L66 | `6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L68 | `+14.05%` | pct | 14.05 | 14.0500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.operating_profit` | EXACT_MATCH |
| L68 | `+6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L68 | `+66.77%` | pct | 66.77 | 66.7700 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.tax_expense.mag_yoy_pct` | EXACT_MATCH |
| L68 | `13.02%` | pct | 13.02 | 13.0200 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2025.etr_pct` | EXACT_MATCH |
| L68 | `19.07%` | pct | 19.07 | 19.0700 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.etr_pct` | EXACT_MATCH |
| L68 | `-19.15%` | pct | -19.15 | -19.1500 | 0.0000 | `report_metrics::tax_reconciliation_exempt.2026H1_vs_2025H1_exempt_yoy_pct` | EXACT_MATCH |
| L72 | `+7.05%` | pct | 7.05 | 7.0500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L72 | `+4.30%` | pct | 4.3 | 4.3000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L73 | `+10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L73 | `+10.72%` | pct | 10.72 | 10.7200 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L74 | `+0.07%` | pct | 0.07 | 0.0700 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_fee_income.yoy_pct` | EXACT_MATCH |
| L74 | `-1.97%` | pct | -1.97 | -1.9700 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.net_fee_income.yoy_pct` | EXACT_MATCH |
| L75 | `-45.34%` | pct | -45.34 | -45.3400 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_trading_gains.yoy_pct` | EXACT_MATCH |
| L75 | `-54.41%` | pct | -54.41 | -54.4100 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.net_trading_gains.yoy_pct` | EXACT_MATCH |
| L76 | `+94.27%` | pct | 94.27 | 94.2700 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_gains_financial_investments.yoy_pct` | EXACT_MATCH |
| L76 | `+21.80%` | pct | 21.8 | 21.8000 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.net_gains_financial_investments.yoy_pct` | EXACT_MATCH |
| L77 | `+18.86%` | pct | 18.86 | 18.8600 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.other_operating_income.yoy_pct` | EXACT_MATCH |
| L77 | `+7.03%` | pct | 7.03 | 7.0300 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.other_operating_income.yoy_pct` | EXACT_MATCH |
| L78 | `-0.42%` | pct | -0.42 | -0.4200 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.operating_expenses.mag_yoy_pct` | EXACT_MATCH |
| L78 | `-11.86%` | pct | -11.86 | -11.8600 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.operating_expenses.mag_yoy_pct` | EXACT_MATCH |
| L79 | `+20.53%` | pct | 20.53 | 20.5300 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.ecl_charge.mag_yoy_pct` | EXACT_MATCH |
| L79 | `+20.59%` | pct | 20.59 | 20.5900 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.ecl_charge.mag_yoy_pct` | EXACT_MATCH |
| L80 | `+8.85%` | pct | 8.85 | 8.8500 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.profit_before_tax.yoy_pct` | EXACT_MATCH |
| L80 | `+13.83%` | pct | 13.83 | 13.8300 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.profit_before_tax.yoy_pct` | EXACT_MATCH |
| L81 | `14.32%` | pct | 14.32 | 14.3200 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.2024FY.etr_pct` | EXACT_MATCH |
| L81 | `14.39%` | pct | 14.39 | 14.3900 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.2025FY.etr_pct` | EXACT_MATCH |
| L81 | `16.10%` | pct | 16.1 | 16.1000 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.9M2025.etr_pct` | EXACT_MATCH |
| L81 | `19.00%` | pct | 19 | 19.0000 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.9M2026.etr_pct` | EXACT_MATCH |
| L81 | `+28.45%` | pct | 28.45 | 28.4500 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.tax_expense.mag_yoy_pct` | EXACT_MATCH |
| L81 | `19.07%` | pct | 19.07 | 19.0700 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.etr_pct` | EXACT_MATCH |
| L81 | `+66.77%` | pct | 66.77 | 66.7700 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.tax_expense.mag_yoy_pct` | EXACT_MATCH |
| L82 | `+5.53%` | pct | 5.53 | 5.5300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L82 | `+6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L83 | `1.40%` | pct | 1.4 | 1.4000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026H1.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L83 | `1.26%` | pct | 1.26 | 1.2600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L83 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L89 | `14.90%` | pct | 14.9 | 14.9100 | 0.0100 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.tax_expense.mag_yoy_pct` | EXACT_MATCH |
| L89 | `1.86%` | pct | 1.86 | 1.8700 | 0.0100 | `report_metrics::revenue_quality.precious_metals_passthrough.2024FY.margin_pct` | EXACT_MATCH |
| L89 | `1.51%` | pct | 1.51 | -1.5000 | 0.0100 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.minority_profit.yoy_pct` | EXACT_MATCH |
| L89 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L89 | `1.26%` | pct | 1.26 | 1.2600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L89 | `66.20%` | pct | 66.2 | 66.2000 | 0.0000 | `report_metrics::revenue_quality.9M2025.nii_share_pct` | EXACT_MATCH |
| L89 | `68.26%` | pct | 68.26 | 68.2600 | 0.0000 | `report_metrics::revenue_quality.9M2026.nii_share_pct` | EXACT_MATCH |
| L89 | `72.41%` | pct | 72.41 | 72.4100 | 0.0000 | `report_metrics::revenue_quality.Q3_2026.nii_share_pct` | EXACT_MATCH |
| L89 | `11.86%` | pct | 11.86 | -11.8600 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.operating_expenses.mag_yoy_pct` | EXACT_MATCH |
| L89 | `8.94%` | pct | 8.94 | 8.9500 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | EXACT_MATCH |
| L89 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L93 | `-45.34%` | pct | -45.34 | -45.3400 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_trading_gains.yoy_pct` | EXACT_MATCH |
| L93 | `-86.07%` | pct | -86.07 | -86.0700 | 0.0000 | `report_metrics::revenue_quality.trading_breakdown_2026H1_vs_2025H1.fx_products.yoy_pct` | EXACT_MATCH |
| L93 | `+94.27%` | pct | 94.27 | 94.2700 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_gains_financial_investments.yoy_pct` | EXACT_MATCH |
| L93 | `+397.17%` | pct | 397.17 | 397.1700 | 0.0000 | `report_metrics::revenue_quality.transfer_gains_breakdown.2026H1.ac_yoy_pct` | EXACT_MATCH |
| L95 | `22.69%` | pct | 22.69 | 22.6900 | 0.0000 | `report_metrics::revenue_quality.9M2025.trading_plus_transfer_pct_of_pbt` | EXACT_MATCH |
| L95 | `17.39%` | pct | 17.39 | 17.3900 | 0.0000 | `report_metrics::revenue_quality.9M2026.trading_plus_transfer_pct_of_pbt` | EXACT_MATCH |
| L97 | `1.87%` | pct | 1.87 | 1.8700 | 0.0000 | `report_metrics::revenue_quality.precious_metals_passthrough.2024FY.margin_pct` | EXACT_MATCH |
| L97 | `6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L97 | `4.64%` | pct | 4.64 | 4.6400 | 0.0000 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.sales_pct_of_rev` | EXACT_MATCH |
| L101 | `56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L103 | `1.25%` | pct | 1.25 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L107 | `1.25%` | pct | 1.25 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L108 | `1.47%` | pct | 1.47 | 1.4700 | 0.0000 | `report_metrics::revenue_quality.2025H1.transfer_share_pct` | EXACT_MATCH |
| L108 | `1.47%` | pct | 1.47 | 1.4700 | 0.0000 | `report_metrics::revenue_quality.2025H1.transfer_share_pct` | EXACT_MATCH |
| L108 | `1.44%` | pct | 1.44 | 1.4400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.oci_in_cet1_pct` | EXACT_MATCH |
| L109 | `2.13%` | pct | 2.13 | 2.1300 | 0.0000 | `report_metrics::asset_quality_5d.npl_and_buffers.2024FY.stage2_pct` | EXACT_MATCH |
| L109 | `2.19%` | pct | 2.19 | 2.1900 | 0.0000 | `report_metrics::asset_quality_5d.npl_and_buffers.2025FY.stage2_pct` | EXACT_MATCH |
| L109 | `2.24%` | pct | 2.24 | 2.2400 | 0.0000 | `report_metrics::asset_quality_5d.npl_and_buffers.2026H1.stage2_pct` | EXACT_MATCH |
| L110 | `1.26%` | pct | 1.26 | 1.2600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L111 | `+31.38%` | pct | 31.38 | 31.3800 | 0.0000 | `report_metrics::asset_quality_5d.overdue_1_to_90d.2026H1_vs_2025FY_6m_pct` | EXACT_MATCH |
| L112 | `72.16%` | pct | 72.16 | 72.1500 | 0.0100 | `report_metrics::segments_and_parent_sub.2025FY.domestic_pbt_share_pct` | EXACT_MATCH |
| L112 | `+5.82pp` | pct | 5.82 | 5.8300 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.due_to_cb_pct_of_liab` | EXACT_MATCH |
| L113 | `4.94%` | pct | 4.94 | 4.9300 | 0.0100 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.minority_share_of_np_pct` | EXACT_MATCH |
| L113 | `6.26%` | pct | 6.26 | 6.2600 | 0.0000 | `report_metrics::capital_quality_8a.sustainable_rwa_growth_2025_est_pct` | EXACT_MATCH |
| L113 | `3.84%` | pct | 3.84 | 3.8400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_corp_re_npl.re_share_of_total_loans_2026H1_pct` | EXACT_MATCH |
| L113 | `19.17%` | pct | 19.17 | 19.1700 | 0.0000 | `report_metrics::asset_quality_5d.domestic_corp_re_npl.re_share_of_group_npl_2026H1_pct` | EXACT_MATCH |
| L114 | `0.61%` | pct | 0.61 | 0.6100 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L114 | `0.60%` | pct | 0.6 | 0.6100 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L114 | `+56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L122 | `56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L122 | `31.38%` | pct | 31.38 | 31.3800 | 0.0000 | `report_metrics::asset_quality_5d.overdue_1_to_90d.2026H1_vs_2025FY_6m_pct` | EXACT_MATCH |
| L123 | `6.26%` | pct | 6.26 | 6.2600 | 0.0000 | `report_metrics::capital_quality_8a.sustainable_rwa_growth_2025_est_pct` | EXACT_MATCH |
| L123 | `1.56%` | pct | 1.56 | 1.5500 | 0.0100 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | EXACT_MATCH |
| L123 | `+24.74%` | pct | 24.74 | 24.7400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.personal_total.6m_pct` | EXACT_MATCH |
| L123 | `22.89%` | pct | 22.89 | 22.8900 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.personal_total.share_of_group_npl_2025FY_pct` | EXACT_MATCH |
| L123 | `27.26%` | pct | 27.26 | 27.2600 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.personal_total.share_of_group_npl_2026H1_pct` | EXACT_MATCH |
| L123 | `+56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L123 | `0.60%` | pct | 0.6 | 0.6100 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L123 | `+90.79%` | pct | 90.79 | 90.7900 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.consumer.18m_pct` | EXACT_MATCH |
| L123 | `+31.38%` | pct | 31.38 | 31.3800 | 0.0000 | `report_metrics::asset_quality_5d.overdue_1_to_90d.2026H1_vs_2025FY_6m_pct` | EXACT_MATCH |
| L125 | `72.16%` | pct | 72.16 | 72.1500 | 0.0100 | `report_metrics::segments_and_parent_sub.2025FY.domestic_pbt_share_pct` | EXACT_MATCH |
| L125 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025H1_vs_2024FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L126 | `1.10%` | pct | 1.1 | 1.1100 | 0.0100 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage1_cov_pct` | EXACT_MATCH |
| L127 | `20.53%` | pct | 20.53 | 20.5300 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.ecl_charge.mag_yoy_pct` | EXACT_MATCH |
| L128 | `958.3 億元` | amount_yi | 958.3 | -958.3100 | 0.0100 | `raw_extracted::periods[2026Q3].income_statement.ecl_charge`（原表×1000000→億） | EXACT_MATCH |
| L128 | `+20.53%` | pct | 20.53 | 20.5300 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.ecl_charge.mag_yoy_pct` | EXACT_MATCH |
| L128 | `+20.59%` | pct | 20.59 | 20.5900 | 0.0000 | `report_metrics::yoy_income_statement.Q3_2026_vs_Q3_2025.ecl_charge.mag_yoy_pct` | EXACT_MATCH |
| L129 | `52.28%` | pct | 52.28 | 52.2800 | 0.0000 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.pcr_sensitivity_to_250pct.gap_pct_of_2025fy_pbt` | EXACT_MATCH |
| L130 | `5.53%` | pct | 5.53 | 5.5300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L131 | `70%` | pct | 70 | 70.0100 | 0.0100 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.2024FY.writeoff_to_loan_impairment_pct` | EXACT_MATCH |
| L131 | `71.20%` | pct | 71.2 | 71.2000 | 0.0000 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage3_cov_pct` | EXACT_MATCH |
| L135 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L135 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.cet1_ratio_pct` | EXACT_MATCH |
| L135 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L135 | `12.84%` | pct | 12.84 | 12.8400 | 0.0000 | `report_metrics::capital_quality_8a.rwa_growth_2026H1_annualized_pct` | EXACT_MATCH |
| L135 | `6.00%` | pct | 6 | 6.0000 | 0.0000 | `report_metrics::capital_quality_8a.sustainable_rwa_growth_9m26_est_pct` | EXACT_MATCH |
| L137 | `1.07%` | pct | 1.07 | 1.0700 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.goodwill_intang_pct_of_ord_eq` | EXACT_MATCH |
| L137 | `2.77%` | pct | 2.77 | 2.7700 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.dta_pct_of_cet1_net` | EXACT_MATCH |
| L137 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L137 | `13.86%` | pct | 13.86 | 13.8600 | 0.0000 | `report_metrics::capital_quality_8a.tier1_2026Q3_pct` | EXACT_MATCH |
| L137 | `18.45%` | pct | 18.45 | 18.4500 | 0.0000 | `report_metrics::capital_quality_8a.total_car_2026Q3_pct` | EXACT_MATCH |
| L137 | `10.21%` | pct | 10.21 | 10.2000 | 0.0100 | `report_metrics::yoy_income_statement.2026H1_vs_2025H1.net_interest_income.yoy_pct` | EXACT_MATCH |
| L141 | `12.20%` | pct | 12.2 | 12.2000 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.cet1_ratio_pct` | EXACT_MATCH |
| L141 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.cet1_ratio_pct` | EXACT_MATCH |
| L141 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L141 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L142 | `14.38%` | pct | 14.38 | 14.3800 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.tier1_ratio_pct` | EXACT_MATCH |
| L142 | `14.34%` | pct | 14.34 | 14.3400 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.tier1_ratio_pct` | EXACT_MATCH |
| L142 | `13.65%` | pct | 13.65 | 13.6500 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.tier1_ratio_pct` | EXACT_MATCH |
| L142 | `13.86%` | pct | 13.86 | 13.8600 | 0.0000 | `report_metrics::capital_quality_8a.tier1_2026Q3_pct` | EXACT_MATCH |
| L143 | `18.76%` | pct | 18.76 | 18.7600 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.total_car_pct` | EXACT_MATCH |
| L143 | `18.85%` | pct | 18.85 | 18.8500 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.total_car_pct` | EXACT_MATCH |
| L143 | `18.31%` | pct | 18.31 | 18.3100 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.total_car_pct` | EXACT_MATCH |
| L143 | `18.45%` | pct | 18.45 | 18.4500 | 0.0000 | `report_metrics::capital_quality_8a.total_car_2026Q3_pct` | EXACT_MATCH |
| L143 | `34.27%` | pct | 34.27 | 34.2700 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.at1_plus_t2_share_of_total_cap_pct` | EXACT_MATCH |
| L144 | `+8.93%` | pct | 8.93 | 8.9300 | 0.0000 | `report_metrics::capital_quality_8a.rwa_growth_2025_vs_2024_pct` | EXACT_MATCH |
| L144 | `+12.84%` | pct | 12.84 | 12.8400 | 0.0000 | `report_metrics::capital_quality_8a.rwa_growth_2026H1_annualized_pct` | EXACT_MATCH |
| L144 | `55.43%` | pct | 55.43 | 55.4300 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.rwa_density_pct` | EXACT_MATCH |
| L146 | `6.69%` | pct | 6.69 | 6.6900 | 0.0000 | `report_metrics::dupont_roe.2026H1_at1_div_drag_pct_of_parent_np` | EXACT_MATCH |
| L152 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L153 | `6.00%` | pct | 6 | 6.0000 | 0.0000 | `report_metrics::capital_quality_8a.sustainable_rwa_growth_9m26_est_pct` | EXACT_MATCH |
| L153 | `12.84%` | pct | 12.84 | 12.8400 | 0.0000 | `report_metrics::capital_quality_8a.rwa_growth_2026H1_annualized_pct` | EXACT_MATCH |
| L153 | `54.57%` | pct | 54.57 | 54.5700 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.rwa_density_pct` | EXACT_MATCH |
| L153 | `55.43%` | pct | 55.43 | 55.4300 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.rwa_density_pct` | EXACT_MATCH |
| L154 | `0.61%` | pct | 0.61 | 0.6100 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L154 | `1.84%` | pct | 1.84 | -1.8300 | 0.0100 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.net_interest_income.yoy_pct` | EXACT_MATCH |
| L158 | `969.45%` | pct | 969.45 | 969.4500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.ocf` | EXACT_MATCH |
| L158 | `13.38 倍` | multiple | 13.38 | 13.3800 | 0.0000 | `report_metrics::segments_and_parent_sub.parent_vs_group_2025FY.parent_re_to_ord_div_x` | EXACT_MATCH |
| L160 | `+969.45%` | pct | 969.45 | 969.4500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.ocf` | EXACT_MATCH |
| L160 | `+28.36%` | pct | 28.36 | 28.3600 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.interbank_deposits.ytd_pct` | EXACT_MATCH |
| L165 | `95,116.3 億元` | amount_yi | 95116.3 | 95116.2900 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.wholesale_liab_rmb_m`（百萬→億） | EXACT_MATCH |
| L165 | `20.90%` | pct | 20.9 | 20.9000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2024FY.wholesale_liab_pct_of_liab` | EXACT_MATCH |
| L165 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L165 | `92.45%` | pct | 92.45 | 92.4500 | 0.0000 | `report_metrics::ytd_9m2026_bs_changes.loan_to_deposit_change_check.2026Q3_gross_ldr_pct` | EXACT_MATCH |
| L167 | `1.51%` | pct | 1.51 | -1.5000 | 0.0100 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.minority_profit.yoy_pct` | EXACT_MATCH |
| L170 | `3,222.12 億股` | shares_yi | 3222.12 | 3222.1241 | 0.0041 | `report_metrics::capital_quality_8a.mof_dilution.end_shares_m`（百萬股→億股） | EXACT_MATCH |
| L170 | `+9.45%` | pct | 9.45 | 9.4500 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.share_count_increase_pct` | EXACT_MATCH |
| L170 | `+2.18%` | pct | 2.18 | 2.1800 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L170 | `-6.64%` | pct | -6.64 | -6.6400 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.dps_yoy_pct` | EXACT_MATCH |
| L172 | `13.38 倍` | multiple | 13.38 | 13.3800 | 0.0000 | `report_metrics::segments_and_parent_sub.parent_vs_group_2025FY.parent_re_to_ord_div_x` | EXACT_MATCH |
| L176 | `-2.68%` | pct | -2.68 | -2.6800 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.upside_downside_pct` | EXACT_MATCH |
| L176 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L176 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L176 | `0.595 倍` | multiple | 0.595 | 0.5950 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L176 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L176 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L178 | `+36.37%` | pct | 36.37 | 36.3700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L178 | `80.0%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L182 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L182 | `8.15%` | pct | 8.15 | 8.1500 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L182 | `+36.37%` | pct | 36.37 | 36.3700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L182 | `0.595 倍` | multiple | 0.595 | 0.5950 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L182 | `7.21 倍` | multiple | 7.21 | 7.2100 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L182 | `6.42 倍` | multiple | 6.42 | 6.4200 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L183 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L183 | `+27.77%` | pct | 27.77 | 27.7700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L183 | `0.603 倍` | multiple | 0.603 | 0.6030 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L183 | `6.69 倍` | multiple | 6.69 | 6.6825 | 0.0075 | `verified_metrics::market_valuation.fx_rates.CNY=X` | EXACT_MATCH |
| L184 | `6.91 倍` | multiple | 6.91 | 6.9100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.peer_median` | EXACT_MATCH |
| L185 | `7.22 倍` | multiple | 7.22 | 7.2100 | 0.0100 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L186 | `4.56%` | pct | 4.56 | 4.5600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L187 | `6.34 倍` | multiple | 6.34 | 6.3400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.peer_median` | EXACT_MATCH |
| L188 | `40.0%` | pct | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_percentile` | EXACT_MATCH |
| L188 | `80.0%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L188 | `60.0%` | pct | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_percentile` | EXACT_MATCH |
| L188 | `4.56%` | pct | 4.56 | 4.5600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L188 | `60.0%` | pct | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_percentile` | EXACT_MATCH |
| L188 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L188 | `40.0%` | pct | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_percentile` | EXACT_MATCH |
| L188 | `+27.77%` | pct | 27.77 | 27.7700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L188 | `80.0%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L195 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L195 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L197 | `3.0%` | pct | 3 | 2.9900 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.dta_pct_of_ordinary_equity` | EXACT_MATCH |
| L197 | `12.58%` | pct | 12.58 | 12.5800 | 0.0000 | `report_metrics::valuation_and_scenarios.implied_coe_at_pb_0595_roe_870_g_30_pct` | EXACT_MATCH |
| L197 | `0.595 倍` | multiple | 0.595 | 0.5950 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L197 | `0.602 倍` | multiple | 0.602 | 0.6030 | 0.0010 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L197 | `HK$10.1602` | amount_unit | 10.1602 | 10.1602 | 0.0000 | `report_metrics::valuation_and_scenarios.bvps_2026Q3_hkd`（每股/單價） | EXACT_MATCH |
| L197 | `HK$10.0526` | amount_unit | 10.0526 | 10.0526 | 0.0000 | `report_metrics::valuation_and_scenarios.tbvps_2026Q3_est_hkd`（每股/單價） | EXACT_MATCH |
| L198 | `HK$10.1602` | amount_unit | 10.1602 | 10.1602 | 0.0000 | `report_metrics::valuation_and_scenarios.bvps_2026Q3_hkd`（每股/單價） | EXACT_MATCH |
| L199 | `-24.49%` | pct | -24.49 | -24.4900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bear.upside_downside_pct` | EXACT_MATCH |
| L199 | `HK$4.57` | amount_unit | 4.57 | 4.5700 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bear.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L200 | `1.25%` | pct | 1.25 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L200 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L200 | `-2.68%` | pct | -2.68 | -2.6800 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.upside_downside_pct` | EXACT_MATCH |
| L200 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L201 | `9.0%` | pct | 9 | 9.0100 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L201 | `+17.46%` | pct | 17.46 | 17.4600 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bull.upside_downside_pct` | EXACT_MATCH |
| L201 | `HK$7.11` | amount_unit | 7.11 | 7.1100 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bull.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L205 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L210 | `278.25 億股` | shares_yi | 278.25 | 278.2462 | 0.0038 | `report_metrics::capital_quality_8a.mof_dilution.new_shares_m`（百萬股→億股） | EXACT_MATCH |
| L210 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L211 | `1.84%` | pct | 1.84 | -1.8300 | 0.0100 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.net_interest_income.yoy_pct` | EXACT_MATCH |
| L212 | `3.57%` | pct | 3.57 | 3.5700 | 0.0000 | `report_metrics::ac_bond_fair_value_buffer_2025FY.oriental_amc_bond_pct_of_ac` | EXACT_MATCH |
| L214 | `278.25 億股` | shares_yi | 278.25 | 278.2462 | 0.0038 | `report_metrics::capital_quality_8a.mof_dilution.new_shares_m`（百萬股→億股） | EXACT_MATCH |
| L214 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L214 | `8.64%` | pct | 8.64 | 8.6400 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.mof_ownership_pct_post` | EXACT_MATCH |
| L214 | `9.45%` | pct | 9.45 | 9.4500 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.share_count_increase_pct` | EXACT_MATCH |
| L215 | `1.84%` | pct | 1.84 | -1.8300 | 0.0100 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.net_interest_income.yoy_pct` | EXACT_MATCH |
| L217 | `8.64%` | pct | 8.64 | 8.6400 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.mof_ownership_pct_post` | EXACT_MATCH |
| L217 | `4.93%` | pct | 4.93 | 4.9300 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.minority_share_of_np_pct` | EXACT_MATCH |
| L217 | `4.13%` | pct | 4.13 | 4.1400 | 0.0100 | `report_metrics::ytd_9m2026_bs_changes.equity_parent.ytd_pct` | EXACT_MATCH |
| L217 | `5.90%` | pct | 5.9 | 5.9000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L217 | `80%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L217 | `0.08%` | pct | 0.08 | 0.0700 | 0.0100 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_fee_income.yoy_pct` | EXACT_MATCH |
| L218 | `0.42%` | pct | 0.42 | 0.4200 | 0.0000 | `verified_metrics::periods_verified[2025Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L222 | `4.57%` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L225 | `1,650 億元` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L225 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L225 | `+10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L225 | `13.38 倍` | multiple | 13.38 | 13.3800 | 0.0000 | `report_metrics::segments_and_parent_sub.parent_vs_group_2025FY.parent_re_to_ord_div_x` | EXACT_MATCH |
| L226 | `+56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L226 | `+31.38%` | pct | 31.38 | 31.3800 | 0.0000 | `report_metrics::asset_quality_5d.overdue_1_to_90d.2026H1_vs_2025FY_6m_pct` | EXACT_MATCH |
| L226 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L226 | `+36.37%` | pct | 36.37 | 36.3700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L226 | `-2.68%` | pct | -2.68 | -2.6800 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.upside_downside_pct` | EXACT_MATCH |
| L226 | `+17.46%` | pct | 17.46 | 17.4600 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bull.upside_downside_pct` | EXACT_MATCH |
| L226 | `-24.49%` | pct | -24.49 | -24.4900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bear.upside_downside_pct` | EXACT_MATCH |
| L226 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L227 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L233 | `71.20%` | pct | 71.2 | 71.2000 | 0.0000 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage3_cov_pct` | EXACT_MATCH |
| L233 | `70.0%` | pct | 70 | 70.0100 | 0.0100 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.2024FY.writeoff_to_loan_impairment_pct` | EXACT_MATCH |
| L234 | `1.10%` | pct | 1.1 | 1.1100 | 0.0100 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.npl_stage_coverage_2026H1.stage1_cov_pct` | EXACT_MATCH |
| L234 | `80.0%` | pct | 80 | 80.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_percentile` | EXACT_MATCH |
| L235 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L236 | `12.04%` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L236 | `12.20%` | pct | 12.2 | 12.2000 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.cet1_ratio_pct` | EXACT_MATCH |
| L236 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L237 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L237 | `19.07%` | pct | 19.07 | 19.0700 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.etr_pct` | EXACT_MATCH |
| L247 | `61.43%` | pct | 61.43 | 61.4300 | 0.0000 | `report_metrics::segments_and_parent_sub.2026H1.bochk_share_of_group_trading_pct` | EXACT_MATCH |
| L247 | `25.18%` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L248 | `72.16%` | pct | 72.16 | 72.1500 | 0.0100 | `report_metrics::segments_and_parent_sub.2025FY.domestic_pbt_share_pct` | EXACT_MATCH |
| L248 | `+56.24%` | pct | 56.24 | 56.2400 | 0.0000 | `report_metrics::asset_quality_5d.domestic_personal_npl_surge.mortgage.6m_pct` | EXACT_MATCH |
| L248 | `+31.38%` | pct | 31.38 | 31.3800 | 0.0000 | `report_metrics::asset_quality_5d.overdue_1_to_90d.2026H1_vs_2025FY_6m_pct` | EXACT_MATCH |
| L249 | `52.28%` | pct | 52.28 | 52.2800 | 0.0000 | `report_metrics::asset_quality_5d.writeoff_and_recovery_dynamics.pcr_sensitivity_to_250pct.gap_pct_of_2025fy_pbt` | EXACT_MATCH |
| L250 | `1.27%` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L250 | `+10.38%` | pct | 10.38 | 10.3800 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_interest_income.yoy_pct` | EXACT_MATCH |
| L250 | `-45.34%` | pct | -45.34 | -45.3400 | 0.0000 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.net_trading_gains.yoy_pct` | EXACT_MATCH |
| L250 | `+397.17%` | pct | 397.17 | 397.1700 | 0.0000 | `report_metrics::revenue_quality.transfer_gains_breakdown.2026H1.ac_yoy_pct` | EXACT_MATCH |
| L250 | `6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L250 | `19.07%` | pct | 19.07 | 19.0700 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.Q3_2026.etr_pct` | EXACT_MATCH |
| L251 | `1,650 億` | amount_yi | 1650 | 1650.0000 | 0.0000 | `report_metrics::capital_quality_8a.mof_dilution.gross_proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L251 | `1.07%` | pct | 1.07 | 1.0700 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.goodwill_intang_pct_of_ord_eq` | EXACT_MATCH |
| L251 | `13.38 倍` | multiple | 13.38 | 13.3800 | 0.0000 | `report_metrics::segments_and_parent_sub.parent_vs_group_2025FY.parent_re_to_ord_div_x` | EXACT_MATCH |
| L256 | `+14.05%` | pct | 14.05 | 14.0500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.operating_profit` | EXACT_MATCH |
| L256 | `+6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L265 | `+4.30%` | pct | 4.3 | 4.3000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L265 | `+6.36%` | pct | 6.36 | 6.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L280 | `HK$10.1602` | amount_unit | 10.1602 | 10.1602 | 0.0000 | `report_metrics::valuation_and_scenarios.bvps_2026Q3_hkd`（每股/單價） | EXACT_MATCH |
| L280 | `HK$6.055` | amount_unit | 6.055 | 6.0550 | 0.0000 | `report_metrics::valuation_and_scenarios.h_share_price_hkd`（每股/單價） | EXACT_MATCH |
| L281 | `-24.49%` | pct | -24.49 | -24.4900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bear.upside_downside_pct` | EXACT_MATCH |
| L281 | `HK$4.57` | amount_unit | 4.57 | 4.5700 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bear.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L282 | `12.1%` | pct | 12.1 | 12.1000 | 0.0000 | `report_metrics::revenue_quality.2024FY.net_fee_share_pct` | EXACT_MATCH |
| L282 | `3.0%` | pct | 3 | 2.9900 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.dta_pct_of_ordinary_equity` | EXACT_MATCH |
| L282 | `-2.68%` | pct | -2.68 | -2.6800 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.upside_downside_pct` | EXACT_MATCH |
| L282 | `HK$5.89` | amount_unit | 5.89 | 5.8900 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.base.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L283 | `9.0%` | pct | 9 | 9.0100 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L283 | `3.0%` | pct | 3 | 2.9900 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.dta_pct_of_ordinary_equity` | EXACT_MATCH |
| L283 | `+17.46%` | pct | 17.46 | 17.4600 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bull.upside_downside_pct` | EXACT_MATCH |
| L283 | `HK$7.11` | amount_unit | 7.11 | 7.1100 | 0.0000 | `report_metrics::valuation_and_scenarios.scenarios.bull.target_price_hkd`（每股/單價） | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[0]=6327.7` | amount_yi | 6327.7 | 6327.7100 | 0.0100 | `verified_metrics::periods_verified[2024FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `fig2:歸屬本行股東淨利潤（億元）[0]=2378.4` | amount_yi | 2378.4 | 2378.4100 | 0.0100 | `verified_metrics::periods_verified[2024FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:歸屬本行股東淨利潤（億元）[1]=2430.2` | amount_yi | 2430.2 | 2430.2100 | 0.0100 | `verified_metrics::periods_verified[2025FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:歸屬本行股東淨利潤（億元）[2]=1776.6` | amount_yi | 1776.6 | 1776.6000 | 0.0000 | `verified_metrics::periods_verified[2025Q3].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:淨息差 NIM（%）[0]=1.4` | pct | 1.4 | 1.4000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026H1.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L0 | `fig2:淨息差 NIM（%）[1]=1.26` | pct | 1.26 | 1.2600 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L0 | `fig2:淨息差 NIM（%）[2]=1.27` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L0 | `fig2:淨息差 NIM（%）[3]=1.27` | pct | 1.27 | 1.2600 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L0 | `fig3:2024 年末（%）[0]=0.61` | pct | 0.61 | 0.6100 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L0 | `fig3:2025 年末（%）[0]=0.6` | pct | 0.6 | 0.6100 | 0.0100 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L0 | `fig3:2025 年末（%）[1]=2.18` | pct | 2.18 | 2.1800 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L0 | `fig3:2025 年末（%）[3]=2.18` | pct | 2.18 | 2.1800 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L0 | `fig4:核心一級資本充足率 CET1（%）[0]=12.2` | pct | 12.2 | 12.2000 | 0.0000 | `report_metrics::capital_quality_8a.2024FY.cet1_ratio_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本充足率 CET1（%）[1]=12.53` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::capital_quality_8a.2025FY.cet1_ratio_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本充足率 CET1（%）[2]=12.04` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本充足率 CET1（%）[3]=12.04` | pct | 12.04 | 12.0400 | 0.0000 | `report_metrics::capital_quality_8a.2026H1.cet1_ratio_pct` | EXACT_MATCH |
| L0 | `fig5:批發性負債佔總負債比（%）[0]=20.9` | pct | 20.9 | 20.9000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2024FY.wholesale_liab_pct_of_liab` | EXACT_MATCH |
| L0 | `fig5:批發性負債佔總負債比（%）[1]=22.1` | pct | 22.1 | 22.1000 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.wholesale_liab_pct_of_liab` | EXACT_MATCH |
| L0 | `fig5:批發性負債佔總負債比（%）[2]=23.98` | pct | 23.98 | 23.9800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2026H1.wholesale_liab_pct_of_liab` | EXACT_MATCH |
| L0 | `fig5:批發性負債佔總負債比（%）[3]=25.18` | pct | 25.18 | 25.1800 | 0.0000 | `report_metrics::balance_sheet_and_funding.2025FY.fin_inv_pct_of_assets` | EXACT_MATCH |
| L0 | `fig6:H 股市賬率 P/B（倍）[1]=0.632` | pct | 0.632 | 0.6290 | 0.0030 | `report_metrics::dupont_roe.2026H1_annualized.roa_parent_pct` | EXACT_MATCH |
| L0 | `fig6:H 股市賬率 P/B（倍）[2]=0.603` | pct | 0.603 | 0.6100 | 0.0070 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_pct_of_cet1_or_eq` | EXACT_MATCH |
| L0 | `fig6:H 股市賬率 P/B（倍）[3]=0.595` | pct | 0.595 | 0.5870 | 0.0080 | `report_metrics::dupont_roe.2026H1_annualized.roa_ordinary_pct` | EXACT_MATCH |
| L0 | `fig6:H 股市賬率 P/B（倍）[5]=0.523` | pct | 0.523 | 0.5200 | 0.0030 | `report_metrics::yoy_income_statement.9M2026_vs_9M2025.non_interest_income.yoy_pct` | EXACT_MATCH |
| L0 | `fig6:目標價／現價（港元）[0]=4.57` | pct | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L0 | `fig6:目標價／現價（港元）[1]=5.89` | pct | 5.89 | 5.8900 | 0.0000 | `report_metrics::effective_tax_rate_and_wedge.2024FY.minority_share_of_np_pct` | EXACT_MATCH |
| L13 | `90%` | pct | 90 | 89.5800 | 0.4200 | `report_metrics::ytd_9m2026_bs_changes.loan_to_deposit_change_check.2025FY_gross_ldr_pct` | ROUNDED_MATCH |
| L19 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L24 | `5,268.0 億` | amount_yi | 5268 | 5268.0200 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L24 | `3,596.1 億元` | amount_yi | 3596.1 | 3596.0600 | 0.0400 | `raw_extracted::periods[2026Q3].income_statement.net_interest_income`（原表×1000000→億） | ROUNDED_MATCH |
| L25 | `1,874.8 億` | amount_yi | 1874.8 | 1874.8200 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L28 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L31 | `1,524 億元` | amount_yi | 1524 | 1524.2000 | 0.2000 | `verified_metrics::periods_verified[2025H1].scale_yi.operating_profit` | ROUNDED_MATCH |
| L45 | `250,202.2 億元` | amount_yi | 250202 | 250202.2200 | 0.0200 | `raw_extracted::periods[2026Q3].notes.gross_loans_incl_accrued`（原表×1000000→億） | ROUNDED_MATCH |
| L45 | `108,977.9 億元` | amount_yi | 108978 | 108977.8500 | 0.0500 | `raw_extracted::periods[2026Q3].notes.financial_investments_total`（原表×1000000→億） | ROUNDED_MATCH |
| L62 | `270,638.6 億元` | amount_yi | 270639 | 270638.6300 | 0.0300 | `raw_extracted::periods[2026Q3].balance_sheet.customer_deposits`（原表×1000000→億） | ROUNDED_MATCH |
| L62 | `19,234.7 億元` | amount_yi | 19234.7 | 19234.7300 | 0.0300 | `report_metrics::ytd_9m2026_bs_changes.loan_to_deposit_change_check.deposit_gap_vs_loan_plus_inv_ytd_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L62 | `22,039.3 億元` | amount_yi | 22039.3 | 22039.3400 | 0.0400 | `raw_extracted::periods[2026Q3].balance_sheet.due_to_central_banks`（原表×1000000→億） | ROUNDED_MATCH |
| L68 | `63.4 億元` | amount_yi | 63.4 | 63.4200 | 0.0200 | `report_metrics::effective_tax_rate_and_wedge.q3_2026_tax_headwind_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L93 | `205.2 億元` | amount_yi | 205.2 | 205.1700 | 0.0300 | `raw_extracted::periods[2026Q3].income_statement.net_gains_financial_investments`（原表×1000000→億） | ROUNDED_MATCH |
| L109 | `20.2%` | pct | 20.2 | 20.1800 | 0.0200 | `report_metrics::ytd_9m2026_bs_changes.debt_investments.ytd_pct` | ROUNDED_MATCH |
| L126 | `1,000 億元` | amount_yi | 1000 | 999.6900 | 0.3100 | `raw_extracted::periods[2025FY].balance_sheet.preference_shares`（原表×1000000→億） | ROUNDED_MATCH |
| L128 | `277.2 億元` | amount_yi | 277.2 | -277.2400 | 0.0400 | `raw_extracted::periods[2026Q3].notes.q3_standalone_reported.ecl_charge`（原表×1000000→億） | ROUNDED_MATCH |
| L128 | `6,027.6 億元` | amount_yi | 6027.6 | 6027.5800 | 0.0200 | `raw_extracted::periods[2026Q3].notes.loan_allowance_implied`（原表×1000000→億） | ROUNDED_MATCH |
| L128 | `6,061.7 億元` | amount_yi | 6061.7 | 6061.7400 | 0.0400 | `raw_extracted::periods[2026H1].notes.loan_allowance_total`（原表×1000000→億） | ROUNDED_MATCH |
| L131 | `1,000 億元` | amount_yi | 1000 | 999.6900 | 0.3100 | `raw_extracted::periods[2025FY].balance_sheet.preference_shares`（原表×1000000→億） | ROUNDED_MATCH |
| L137 | `295.5 億元` | amount_yi | 295.5 | 295.4600 | 0.0400 | `report_metrics::valuation_and_scenarios.gw_intang_2026H1_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L137 | `741.9 億元` | amount_yi | 741.9 | 741.8600 | 0.0400 | `report_metrics::balance_sheet_and_funding.2026H1.dta_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L137 | `835.0 億元` | amount_yi | 835 | 834.9800 | 0.0200 | `report_metrics::balance_sheet_and_funding.2026Q3.dta_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L137 | `10%` | pct | 10 | -10.0200 | 0.0200 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.interest_expense.mag_yoy_pct` | ROUNDED_MATCH |
| L153 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L154 | `952.7 億元` | amount_yi | 952.7 | 952.6800 | 0.0200 | `raw_extracted::periods[2024FY].balance_sheet.other_comprehensive_income`（原表×1000000→億） | ROUNDED_MATCH |
| L154 | `170.8 億元` | amount_yi | 170.8 | 170.7500 | 0.0500 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L158 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L160 | `5,478.4 億元` | amount_yi | 5478.4 | 5478.3800 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.ocf` | ROUNDED_MATCH |
| L160 | `12,500.9 億元` | amount_yi | 12500.9 | 12500.9300 | 0.0300 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.free_cash_flow` | ROUNDED_MATCH |
| L168 | `24.0%` | pct | 24 | 23.9800 | 0.0200 | `report_metrics::balance_sheet_and_funding.2026H1.wholesale_liab_pct_of_liab` | ROUNDED_MATCH |
| L170 | `729.2 億元` | amount_yi | 729.2 | 729.1700 | 0.0300 | `report_metrics::capital_quality_8a.mof_dilution.total_ord_div_2025_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L170 | `383.4 億元` | amount_yi | 383.4 | 383.4300 | 0.0300 | `raw_extracted::periods[2026H1].notes.interim_dividends_proposed_total`（原表×1000000→億） | ROUNDED_MATCH |
| L170 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L172 | `31%` | pct | 31 | 30.9700 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.target_vs_median_pct` | ROUNDED_MATCH |
| L176 | `90%` | pct | 90 | 89.5800 | 0.4200 | `report_metrics::ytd_9m2026_bs_changes.loan_to_deposit_change_check.2025FY_gross_ldr_pct` | ROUNDED_MATCH |
| L178 | `8%` | pct | 8 | 8.0200 | 0.0200 | `report_metrics::dupont_roe.2026H1_annualized.roe_parent_implied_pct` | ROUNDED_MATCH |
| L178 | `10%` | pct | 10 | 10.0300 | 0.0300 | `report_metrics::revenue_quality.2025H1.trading_plus_transfer_share_pct` | ROUNDED_MATCH |
| L199 | `7.5%` | pct | 7.5 | 7.4800 | 0.0200 | `report_metrics::ytd_9m2026_bs_changes.total_liabilities.ytd_pct` | ROUNDED_MATCH |
| L200 | `8.3%` | pct | 8.3 | 8.2700 | 0.0300 | `report_metrics::revenue_quality.9M2025.trading_share_pct` | ROUNDED_MATCH |
| L205 | `1,524 億元` | amount_yi | 1524 | 1524.2000 | 0.2000 | `verified_metrics::periods_verified[2025H1].scale_yi.operating_profit` | ROUNDED_MATCH |
| L212 | `1,524 億` | amount_yi | 1524 | 1524.2000 | 0.2000 | `verified_metrics::periods_verified[2025H1].scale_yi.operating_profit` | ROUNDED_MATCH |
| L214 | `1,649.5 億元` | amount_yi | 1649.5 | 1649.5266 | 0.0266 | `report_metrics::capital_quality_8a.mof_dilution.net_proceeds_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L217 | `75%` | pct | 75 | 75.3800 | 0.3800 | `report_metrics::balance_sheet_and_funding.2024FY.deposits_pct_of_liab` | ROUNDED_MATCH |
| L225 | `27%` | pct | 27 | 27.1000 | 0.1000 | `report_metrics::ytd_9m2026_bs_changes.due_to_central_banks.ytd_pct` | ROUNDED_MATCH |
| L225 | `28%` | pct | 28 | 28.0500 | 0.0500 | `report_metrics::segments_and_parent_sub.2025FY.total_overseas_pbt_share_pct` | ROUNDED_MATCH |
| L233 | `1,000 億元` | amount_yi | 1000 | 999.6900 | 0.3100 | `raw_extracted::periods[2025FY].balance_sheet.preference_shares`（原表×1000000→億） | ROUNDED_MATCH |
| L235 | `170.8 億元` | amount_yi | 170.8 | 170.7500 | 0.0500 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L235 | `10%` | pct | 10 | -10.0200 | 0.0200 | `report_metrics::yoy_income_statement.2025FY_vs_2024FY.interest_expense.mag_yoy_pct` | ROUNDED_MATCH |
| L247 | `27%` | pct | 27 | 27.1000 | 0.1000 | `report_metrics::ytd_9m2026_bs_changes.due_to_central_banks.ytd_pct` | ROUNDED_MATCH |
| L247 | `28%` | pct | 28 | 28.0500 | 0.0500 | `report_metrics::segments_and_parent_sub.2025FY.total_overseas_pbt_share_pct` | ROUNDED_MATCH |
| L281 | `7.5%` | pct | 7.5 | 7.4800 | 0.0200 | `report_metrics::ytd_9m2026_bs_changes.total_liabilities.ytd_pct` | ROUNDED_MATCH |
| L281 | `2.5%` | pct | 2.5 | -2.5200 | 0.0200 | `report_metrics::ytd_9m2026_bs_changes.trading_financial_assets.ytd_pct` | ROUNDED_MATCH |
| L282 | `8.3%` | pct | 8.3 | 8.2700 | 0.0300 | `report_metrics::revenue_quality.9M2025.trading_share_pct` | ROUNDED_MATCH |
| L0 | `fig2:營業收入（億元）[1]=6598.7` | amount_yi | 6598.7 | 6598.6600 | 0.0400 | `verified_metrics::periods_verified[2025FY].scale_yi.revenue` | ROUNDED_MATCH |
| L0 | `fig2:營業收入（億元）[2]=4921.2` | amount_yi | 4921.2 | 4921.1500 | 0.0500 | `raw_extracted::periods[2025Q3].income_statement.revenue`（原表×1000000→億） | ROUNDED_MATCH |
| L0 | `fig2:營業收入（億元）[3]=5268.0` | amount_yi | 5268 | 5268.0200 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L0 | `fig2:歸屬本行股東淨利潤（億元）[3]=1874.8` | amount_yi | 1874.8 | 1874.8200 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L0 | `fig3:2024 年末（%）[1]=1.6` | pct | 1.6 | 1.5500 | 0.0500 | `report_metrics::revenue_quality.precious_metals_passthrough.2025FY.margin_pct` | ROUNDED_MATCH |
| L0 | `fig4:歸母累計其他綜合收益 OCI 儲備（億元人民幣）[0]=952.7` | amount_yi | 952.7 | 952.6800 | 0.0200 | `raw_extracted::periods[2024FY].balance_sheet.other_comprehensive_income`（原表×1000000→億） | ROUNDED_MATCH |
| L0 | `fig4:歸母累計其他綜合收益 OCI 儲備（億元人民幣）[1]=598.3` | amount_yi | 598.3 | 598.3400 | 0.0400 | `report_metrics::balance_sheet_and_funding.2025FY.oci_parent_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L0 | `fig4:歸母累計其他綜合收益 OCI 儲備（億元人民幣）[2]=386.5` | amount_yi | 386.5 | 386.4500 | 0.0500 | `report_metrics::balance_sheet_and_funding.2026H1.oci_parent_rmb_m`（百萬→億） | ROUNDED_MATCH |
| L0 | `fig4:歸母累計其他綜合收益 OCI 儲備（億元人民幣）[3]=170.8` | amount_yi | 170.8 | 170.7500 | 0.0500 | `report_metrics::balance_sheet_and_funding.2026Q3.oci_parent_rmb_m`（百萬→億） | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L7 | `200%` | pct | 200 | conclusion: 淨息差率先企穩於 1.27%（首九個月淨利息收入大增 10.38%）與近三成境外利潤護城河相當紮實，財政部 1,65 |
| L7 | `198.30%` | pct | 198.3 | conclusion: 淨息差率先企穩於 1.27%（首九個月淨利息收入大增 10.38%）與近三成境外利潤護城河相當紮實，財政部 1,65 |
| L12 | `781.9 億元` | amount_yi | 781.9 | score_note: 70 / 100（滿分 100，越高越穩健；芝加哥布斯盲評 68 分，解盲確認淨息差企穩與境外護城河後微調至 70  |
| L12 | `200%` | pct | 200 | score_note: 70 / 100（滿分 100，越高越穩健；芝加哥布斯盲評 68 分，解盲確認淨息差企穩與境外護城河後微調至 70  |
| L19 | `25.62%` | pct | 25.62 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1.27% 且首九個月淨 |
| L19 | `198.30%` | pct | 198.3 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1.27% 且首九個月淨 |
| L19 | `200%` | pct | 200 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1.27% 且首九個月淨 |
| L19 | `195%` | pct | 195 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1.27% 且首九個月淨 |
| L19 | `11.75%` | pct | 11.75 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：淨息差率先企穩於 1.27% 且首九個月淨 |
| L26 | `200%` | pct | 200 | \| 紅 \| 借出的錢收得回多少（9 月底） \| 不良 1.22% \| 四大行最低，惟撥備覆蓋率跌破 200% 至 198.30%（六 |
| L26 | `198.30%` | pct | 198.3 | \| 紅 \| 借出的錢收得回多少（9 月底） \| 不良 1.22% \| 四大行最低，惟撥備覆蓋率跌破 200% 至 198.30%（六 |
| L35 | `200%` | pct | 200 | - **撥備覆蓋率（PCR）**：銀行提前留出來應付「借出去收不回的錢」的防震準備金，除以全部不良貸款餘額；200% 代表每 1 元壞賬備了 |
| L45 | `60.86%` | pct | 60.86 | **先看格局：境內做規模，境外撐利潤。** 截至 2026 年 9 月底，中國銀行總資產達 **411,084.5 億元人民幣**（約 41 |
| L52 | `66.06%` | pct | 66.06 | \| **中銀香港集團（持股 66.06%）** \| 456.9 \| 15.16% \| 251.9 \| **15.46%** \|  |
| L55 | `-0.20%` | pct | -0.2 | \| **分部間抵銷** \| -5.9 \| -0.20% \| -1.6 \| -0.10% \| 內部資金轉移定價按市場基準抵銷 \| |
| L56 | `100.00%` | pct | 100 | \| **集團合計除稅前利潤** \| **3,012.9** \| **100.00%** \| **1,629.2** \| **100 |
| L56 | `100.00%` | pct | 100 | \| **集團合計除稅前利潤** \| **3,012.9** \| **100.00%** \| **1,629.2** \| **100 |
| L62 | `15,667.3 億元` | amount_yi | 15667.3 | **負債端的隱憂：存款增速追不上資產擴張。** 銀行做生意最講究便宜、穩定的客戶存款。2026 年首九個月，中行客戶貸款總額增加 **15, |
| L62 | `12,381.8 億元` | amount_yi | 12381.8 | **負債端的隱憂：存款增速追不上資產擴張。** 銀行做生意最講究便宜、穩定的客戶存款。2026 年首九個月，中行客戶貸款總額增加 **15, |
| L62 | `28,049.1 億元` | amount_yi | 28049.1 | **負債端的隱憂：存款增速追不上資產擴張。** 銀行做生意最講究便宜、穩定的客戶存款。2026 年首九個月，中行客戶貸款總額增加 **15, |
| L62 | `8,814.3 億元` | amount_yi | 8814.3 | **負債端的隱憂：存款增速追不上資產擴張。** 銀行做生意最講究便宜、穩定的客戶存款。2026 年首九個月，中行客戶貸款總額增加 **15, |
| L62 | `-0.56%` | pct | -0.56 | **負債端的隱憂：存款增速追不上資產擴張。** 銀行做生意最講究便宜、穩定的客戶存款。2026 年首九個月，中行客戶貸款總額增加 **15, |
| L68 | `244.6 億元` | amount_yi | 244.6 | **先看總賬：利息主業顯著回暖，但稅後淨利增速被稅率拉住。** 芝加哥布斯盲評階段已捕捉到一項核心異常：2026 年第三季單季營業利潤同比大 |
| L68 | `197.8 億元` | amount_yi | 197.8 | **先看總賬：利息主業顯著回暖，但稅後淨利增速被稅率拉住。** 芝加哥布斯盲評階段已捕捉到一項核心異常：2026 年第三季單季營業利潤同比大 |
| L78 | `25.72%` | pct | 25.72 | \| **營業費用**（成本收入比） \| -2,357.7（28.77%） \| -2,566.2（27.84%） \| -1,865.8 |
| L93 | `12.0 億元` | amount_yi | 12 | - **客觀現象**：2026 首九個月淨交易收益大跌 **-45.34%**（上半年匯兌及匯率產品收益暴跌 **-86.07%**）；同期 |
| L93 | `59.8 億元` | amount_yi | 59.8 | - **客觀現象**：2026 首九個月淨交易收益大跌 **-45.34%**（上半年匯兌及匯率產品收益暴跌 **-86.07%**）；同期 |
| L93 | `689.3 億元` | amount_yi | 689.3 | - **客觀現象**：2026 首九個月淨交易收益大跌 **-45.34%**（上半年匯兌及匯率產品收益暴跌 **-86.07%**）；同期 |
| L93 | `1,643.3 億元` | amount_yi | 1643.3 | - **客觀現象**：2026 首九個月淨交易收益大跌 **-45.34%**（上半年匯兌及匯率產品收益暴跌 **-86.07%**）；同期 |
| L96 | `100 億元` | amount_yi | 100 | - **下期驗證指標**：觀察 2026 年報全年 AC 債券處置收益是否超過 **100 億元**，以及淨交易收益（特別是匯兌業務）能否止 |
| L97 | `227.3 億元` | amount_yi | 227.3 | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達 227.3 億元** |
| L97 | `223.0 億元` | amount_yi | 223 | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達 227.3 億元** |
| L97 | `41.7 億元` | amount_yi | 41.7 | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達 227.3 億元** |
| L97 | `-116.9 億元` | amount_yi | -116.9 | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達 227.3 億元** |
| L97 | `1.0 億元` | amount_yi | 1 | 2. **貴金屬通道總額法灌水營收，但不虛增利潤**：附註揭露 2026 上半年其他營業收入中的**貴金屬銷售收入高達 227.3 億元** |
| L101 | `200%` | pct | 200 | > [!TLDR] 本章一句話：表觀 1.22% 的不良率雖是國有四大行最低，但穿透附註後亮起兩盞紅燈——境內個人住房貸款（按揭）不良半年暴 |
| L101 | `198.30%` | pct | 198.3 | > [!TLDR] 本章一句話：表觀 1.22% 的不良率雖是國有四大行最低，但穿透附註後亮起兩盞紅燈——境內個人住房貸款（按揭）不良半年暴 |
| L112 | `100%` | pct | 100 | \| **逾期 >90 天／不良偏離度** \| 66.34% \| 71.78% \| **72.16%** \| *季報未披露* \|  |
| L114 | `+134.3 億元` | amount_yi | 134.3 | \| **境內個人住房貸款（按揭）不良／率** \| 251.4 / 0.61% \| 238.8 / 0.60% \| **373.1 / |
| L115 | `200.60%` | pct | 200.6 | \| **撥備覆蓋率（PCR）** \| 200.60% \| 200.37% \| 200.85% \| **198.30%** \| * |
| L115 | `200.37%` | pct | 200.37 | \| **撥備覆蓋率（PCR）** \| 200.60% \| 200.37% \| 200.85% \| **198.30%** \| * |
| L115 | `200.85%` | pct | 200.85 | \| **撥備覆蓋率（PCR）** \| 200.60% \| 200.37% \| 200.85% \| **198.30%** \| * |
| L115 | `198.30%` | pct | 198.3 | \| **撥備覆蓋率（PCR）** \| 200.60% \| 200.37% \| 200.85% \| **198.30%** \| * |
| L115 | `200%` | pct | 200 | \| **撥備覆蓋率（PCR）** \| 200.60% \| 200.37% \| 200.85% \| **198.30%** \| * |
| L117 | `27,701.3 億元` | amount_yi | 27701.3 | （資料來源：2025 年報第 84–86、276–279 頁；2026 中期報告第 46–48、146–147 頁；2026 第三季度報告第 |
| L123 | `822.7 億元` | amount_yi | 822.7 | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由 6.26% 微降至  |
| L123 | `1,171.7 億元` | amount_yi | 1171.7 | - **客觀現象**：2026 上半年境內企業貸款不良率由 **1.22%** 降至 **1.14%**（對公房地產由 6.26% 微降至  |
| L127 | `200%` | pct | 200 | 2. **8A 紅旗②：信用減值大增 20.53%，撥備覆蓋率卻反跌破 200% 至六大行墊底**： |
| L128 | `34.2 億元` | amount_yi | 34.2 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `311.4 億元` | amount_yi | 311.4 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `184.0 億元` | amount_yi | 184 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `198.30%` | pct | 198.3 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `289.13%` | pct | 289.13 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `233.21%` | pct | 233.21 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `211.64%` | pct | 211.64 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `204.74%` | pct | 204.74 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L128 | `200.11%` | pct | 200.11 | - **客觀現象**：2026 首九個月利潤表計提信用減值損失大增 **+20.53%** 至 **958.3 億元**（第三季單季 277 |
| L129 | `7,602.8 億元` | amount_yi | 7602.8 | - **會計／商業機理**：若按優質銀行 **250%** 撥備覆蓋率做壓力測試，中行需備妥 **7,602.8 億元**準備金，**缺口高 |
| L129 | `1,575.2 億元` | amount_yi | 1575.2 | - **會計／商業機理**：若按優質銀行 **250%** 撥備覆蓋率做壓力測試，中行需備妥 **7,602.8 億元**準備金，**缺口高 |
| L129 | `250%` | pct | 250 | - **會計／商業機理**：若按優質銀行 **250%** 撥備覆蓋率做壓力測試，中行需備妥 **7,602.8 億元**準備金，**缺口高 |
| L130 | `426.4 億元` | amount_yi | 426.4 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L130 | `56.6 億元` | amount_yi | 56.6 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L130 | `200%` | pct | 200 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L130 | `198.30%` | pct | 198.3 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L130 | `120%` | pct | 120 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L130 | `150%` | pct | 150 | - **正反兩解**：審慎視角認為，計提力度為保住 5.53% 淨利增長而未能守住 200% 心理線；積極視角指出，198.30% 仍高出監 |
| L131 | `200%` | pct | 200 | - **下期驗證指標**：2026 年報撥備覆蓋率須重返 **200%** 以上、第三階段（Stage 3）覆蓋率須守住 **70%**（上 |
| L135 | `781.9 億元` | amount_yi | 781.9 | > [!TLDR] 本章一句話：2025 年 6 月財政部 1,650 億元定增一度把核心一級資本推升至 12.53%，但短短一年內已回吐  |
| L137 | `11.35%` | pct | 11.35 | **先看資本純度與三道防線：家底乾淨，但消耗偏快。** 按銀行業資本質量記分卡（模組 8A）檢視，中國銀行的核心一級資本純度相當高——202 |
| L142 | `500 億` | amount_yi | 500 | \| **一級資本充足率（Tier 1）** \| 14.38% \| 14.34% \| 13.65% \| **13.86%** \|  |
| L145 | `-781.9 億元` | amount_yi | -781.9 | \| **歸母累計其他綜合收益（OCI 儲備）** \| **952.7** \| **598.3** \| **386.5** \| ** |
| L145 | `-82.1%` | pct | -82.1 | \| **歸母累計其他綜合收益（OCI 儲備）** \| **952.7** \| **598.3** \| **386.5** \| ** |
| L154 | `-535.7 億元` | amount_yi | -535.7 | 2. **分子遭到 OCI 儲備劇烈蒸發拖累**：2026 首九個月其他綜合收益淨額為 **-535.7 億元**，其中人民幣升值造成的外幣 |
| L154 | `-288.6 億元` | amount_yi | -288.6 | 2. **分子遭到 OCI 儲備劇烈蒸發拖累**：2026 首九個月其他綜合收益淨額為 **-535.7 億元**，其中人民幣升值造成的外幣 |
| L154 | `-192.9 億元` | amount_yi | -192.9 | 2. **分子遭到 OCI 儲備劇烈蒸發拖累**：2026 首九個月其他綜合收益淨額為 **-535.7 億元**，其中人民幣升值造成的外幣 |
| L154 | `203.9 億元` | amount_yi | 203.9 | 2. **分子遭到 OCI 儲備劇烈蒸發拖累**：2026 首九個月其他綜合收益淨額為 **-535.7 億元**，其中人民幣升值造成的外幣 |
| L160 | `9,040.4 億元` | amount_yi | 9040.4 | **先拆解「現金流暴增」的假象。** 單看 2026 首九個月合併現金流量表，中行經營活動現金流淨額達 **5,478.4 億元**（同比暴 |
| L165 | `44.9 億元` | amount_yi | 44.9 | - **客觀現象**：2026 首九個月批發性負債（同業存入＋央行借款＋同業拆入＋應付債券）合計升至 **95,116.3 億元**，佔總負 |
| L167 | `-14.90%` | pct | -14.9 | - **正反兩解**：審慎視角擔憂境內存款「搬家」至理財市場，削弱中行負債端穩定性；積極視角指出，2026 年貨幣市場同業利率處於低位，中行 |
| L167 | `39.75%` | pct | 39.75 | - **正反兩解**：審慎視角擔憂境內存款「搬家」至理財市場，削弱中行負債端穩定性；積極視角指出，2026 年貨幣市場同業利率處於低位，中行 |
| L168 | `120%` | pct | 120 | - **下期驗證指標**：追蹤 2026 年報批發性負債佔總負債比能否回落至 **24.0%** 以下，並核查第三支柱報告之 LCR（須 ≥ |
| L168 | `105%` | pct | 105 | - **下期驗證指標**：追蹤 2026 年報批發性負債佔總負債比能否回落至 **24.0%** 以下，並核查第三支柱報告之 LCR（須 ≥ |
| L170 | `30%` | pct | 30 | **再看分紅能力：派息比例小幅升級，母行儲備厚實但受資本約束。** 2025 年 6 月財政部定增使總股本擴大 **+9.45%** 至 * |
| L172 | `9,757.6 億元` | amount_yi | 9757.6 | 母行層面（2025 年報最新披露，2026 中報與三季報未披露母公司表），母行未分配利潤高達 **9,757.6 億元**，為 2025 全 |
| L172 | `3,075.1 億元` | amount_yi | 3075.1 | 母行層面（2025 年報最新披露，2026 中報與三季報未披露母公司表），母行未分配利潤高達 **9,757.6 億元**，為 2025 全 |
| L172 | `2,526.4 億元` | amount_yi | 2526.4 | 母行層面（2025 年報最新披露，2026 中報與三季報未披露母公司表），母行未分配利潤高達 **9,757.6 億元**，為 2025 全 |
| L176 | `25.62%` | pct | 25.62 | > [!TLDR] 本章一句話：現價 HK$6.055 合理偏緊——市賬率 0.595 倍處近五年 90% 以上高分位，基準目標價 HK$5 |
| L182 | `198.30%` | pct | 198.3 | \| **中國銀行（03988.HK）** \| **6.055** \| **0.595 倍** \| **7.21 倍** \| **6 |
| L183 | `211.64%` | pct | 211.64 | \| 工商銀行（01398.HK） \| 7.960 \| 0.603 倍 \| 6.69 倍 \| 6.23 倍 \| 4.72% \|  |
| L183 | `6.23 倍` | multiple | 6.23 | \| 工商銀行（01398.HK） \| 7.960 \| 0.603 倍 \| 6.69 倍 \| 6.23 倍 \| 4.72% \|  |
| L184 | `233.21%` | pct | 233.21 | \| 建設銀行（00939.HK） \| 10.440 \| 0.632 倍 \| 6.91 倍 \| 6.27 倍 \| 4.54% \| |
| L185 | `4.45%` | pct | 4.45 | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| 4.45% \|  |
| L185 | `+19.43%` | pct | 19.43 | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| 4.45% \|  |
| L185 | `289.13%` | pct | 289.13 | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| 4.45% \|  |
| L185 | `0.705 倍` | multiple | 0.705 | \| 農業銀行（01288.HK） \| 6.855 \| 0.705 倍 \| 7.22 倍 \| 6.75 倍 \| 4.45% \|  |
| L186 | `+35.13%` | pct | 35.13 | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| 4.56% \|  |
| L186 | `200.11%` | pct | 200.11 | \| 交通銀行（03328.HK） \| 8.635 \| 0.547 倍 \| 7.14 倍 \| 6.62 倍 \| 4.56% \|  |
| L187 | `204.74%` | pct | 204.74 | \| 郵儲銀行（01658.HK） \| 5.495 \| 0.523 倍 \| 6.78 倍 \| 6.34 倍 \| 4.87% \|  |
| L196 | `+34.45%` | pct | 34.45 | 2. **A/H 折價與中銀香港折讓（結構性安全墊）**：同日 A 股（601988.SS）收報 **RMB 6.94**（市賬率 0.80 |
| L196 | `25.62%` | pct | 25.62 | 2. **A/H 折價與中銀香港折讓（結構性安全墊）**：同日 A 股（601988.SS）收報 **RMB 6.94**（市賬率 0.80 |
| L196 | `0.801 倍` | multiple | 0.801 | 2. **A/H 折價與中銀香港折讓（結構性安全墊）**：同日 A 股（601988.SS）收報 **RMB 6.94**（市賬率 0.80 |
| L196 | `1.31 倍` | multiple | 1.31 | 2. **A/H 折價與中銀香港折讓（結構性安全墊）**：同日 A 股（601988.SS）收報 **RMB 6.94**（市賬率 0.80 |
| L197 | `0.83 倍` | multiple | 0.83 | 3. **經濟利潤錨與隱含要求回報**：按 2026 年 9 月底普通股每股淨資產 **HK$10.1602**（RMB 8.6615）及有 |
| L201 | `200%` | pct | 200 | - **樂觀情景（0.70 倍市賬率）**：假設撥備重返 200% 以上、股本回報率修復至 9.0% 並向農業銀行估值靠攏，目標價 **HK |
| L211 | `200 億` | amount_yi | 200 | \| 綠 \| 2. 2026 年末低息債券置換降本 \| 11–12 月贖回舊二級債與 200 億永續債，同時以 1.65%–1.84%  |
| L211 | `360 億` | amount_yi | 360 | \| 綠 \| 2. 2026 年末低息債券置換降本 \| 11–12 月贖回舊二級債與 200 億永續債，同時以 1.65%–1.84%  |
| L211 | `390 億` | amount_yi | 390 | \| 綠 \| 2. 2026 年末低息債券置換降本 \| 11–12 月贖回舊二級債與 200 億永續債，同時以 1.65%–1.84%  |
| L214 | `0.725 倍` | multiple | 0.725 | 1. **財政部 1,650 億元 A 股定向增發（核心資本一次性補血與短期攤薄）**：2025 年 6 月 17 日，中行以每股 **5. |
| L215 | `200 億元` | amount_yi | 200 | 2. **2026 年 10–12 月評級上調與低成本資本債置換**：2026 年 10 月 27 日，惠譽（Fitch）上調國有六大行生存 |
| L215 | `360 億元` | amount_yi | 360 | 2. **2026 年 10–12 月評級上調與低成本資本債置換**：2026 年 10 月 27 日，惠譽（Fitch）上調國有六大行生存 |
| L215 | `390 億元` | amount_yi | 390 | 2. **2026 年 10–12 月評級上調與低成本資本債置換**：2026 年 10 月 27 日，惠譽（Fitch）上調國有六大行生存 |
| L216 | `75.7 億元` | amount_yi | 75.7 | 3. **中國東方資產管理公司 1,524.3 億元歷史遺留債券三度展期至 2035 年**：2025 年報附註五、18(6)（第 212  |
| L217 | `765 億元` | amount_yi | 765 | 4. **持續關聯交易與治理結構核查（無明股實債異常）**：中央匯金直接持股 **58.59%**、財政部持股 **8.64%**、中信金融 |
| L217 | `292 億元` | amount_yi | 292 | 4. **持續關聯交易與治理結構核查（無明股實債異常）**：中央匯金直接持股 **58.59%**、財政部持股 **8.64%**、中信金融 |
| L217 | `156.9 億元` | amount_yi | 156.9 | 4. **持續關聯交易與治理結構核查（無明股實債異常）**：中央匯金直接持股 **58.59%**、財政部持股 **8.64%**、中信金融 |
| L217 | `58.59%` | pct | 58.59 | 4. **持續關聯交易與治理結構核查（無明股實債異常）**：中央匯金直接持股 **58.59%**、財政部持股 **8.64%**、中信金融 |
| L217 | `50%` | pct | 50 | 4. **持續關聯交易與治理結構核查（無明股實債異常）**：中央匯金直接持股 **58.59%**、財政部持股 **8.64%**、中信金融 |
| L222 | `200%` | pct | 200 | > [!TLDR] 本章一句話：給予「持有觀察」（70 分）——既持倉者可續持領息（4.57% 股息率＋2027 年 1 月派發中期息），新 |
| L225 | `25.62%` | pct | 25.62 | - **為何不「賣出」或「減持」？** 淨息差已率先企穩於 **1.27%**（首九個月淨利息收入大增 **+10.38%**）、境外與中銀 |
| L226 | `781.9 億元` | amount_yi | 781.9 | - **為何暫不「買入」？** 多空雙方於第二回合交鋒中均承認三項硬傷——① **撥備覆蓋率 198.30% 六大行墊底**且非貸款沖回紅利 |
| L226 | `198.30%` | pct | 198.3 | - **為何暫不「買入」？** 多空雙方於第二回合交鋒中均承認三項硬傷——① **撥備覆蓋率 198.30% 六大行墊底**且非貸款沖回紅利 |
| L233 | `198.30%` | pct | 198.3 | \| **防震墊厚實度（撥備覆蓋率與第三階段覆蓋率）** \| 198.30%／71.20% \| 撥備覆蓋率**跌破 195.0%**，或 |
| L233 | `195.0%` | pct | 195 | \| **防震墊厚實度（撥備覆蓋率與第三階段覆蓋率）** \| 198.30%／71.20% \| 撥備覆蓋率**跌破 195.0%**，或 |
| L234 | `1,171.7 億元` | amount_yi | 1171.7 | \| **居民房貸與先導風險池（按揭不良率與逾期 1–90 天）** \| 0.96%／1,171.7 億元 \| 境內個人住房貸款不良率* |
| L235 | `11.75%` | pct | 11.75 | \| **銀行應急本錢（核心一級資本與 OCI 儲備）** \| 12.04%／170.8 億元 \| 核心一級資本**跌破 11.75%* |
| L236 | `198.30%` | pct | 198.3 | \| **撥備回補＋資本止跌＋股價回調（升級組合條件）** \| 198.30%／12.04%／HK$6.055 \| 2026 年報同時確 |
| L236 | `200%` | pct | 200 | \| **撥備回補＋資本止跌＋股價回調（升級組合條件）** \| 198.30%／12.04%／HK$6.055 \| 2026 年報同時確 |
| L237 | `100 億元` | amount_yi | 100 | \| **淨息差與盈利含金量（NIM 與實際稅率）** \| 1.27%／19.07% \| 淨息差**跌破 1.24%**，或 AC 債券 |
| L249 | `1,575.2 億元` | amount_yi | 1575.2 | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.30% 跌破 200% |
| L249 | `184.0 億元` | amount_yi | 184 | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.30% 跌破 200% |
| L249 | `198.30%` | pct | 198.3 | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.30% 跌破 200% |
| L249 | `200%` | pct | 200 | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.30% 跌破 200% |
| L249 | `250%` | pct | 250 | \| **3. 防線厚實度（撥備與核銷節奏）** \| 20 \| **12** \| 扣分主因：撥備覆蓋率 198.30% 跌破 200% |
| L250 | `25.72%` | pct | 25.72 | \| **4. 面子與盈利含金量（NIM、非息與稅率）** \| 20 \| **15** \| 加分：淨息差企穩 1.27%、9M26 N |
| L251 | `781.9 億元` | amount_yi | 781.9 | \| **5. 資本品質、治理與估值安全邊際** \| 15 \| **13** \| 加分：CET1 純度高（商譽+無形 1.07%）、財 |
| L251 | `25.62%` | pct | 25.62 | \| **5. 資本品質、治理與估值安全邊際** \| 15 \| **13** \| 加分：CET1 純度高（商譽+無形 1.07%）、財 |
| L281 | `13.5%` | pct | 13.5 | - 悲觀情景（0.45 倍 P/B，ROE 7.5% / COE 13.5% / g 2.5%）：**HK$4.57（-24.49%）** |
| L298 | `100%` | pct | 100 | \| 逾期 >90 天偏離度 \| 逾期超過 90 天貸款除以不良貸款餘額；低於 100% 代表不良認定嚴格、未隱匿逾期壞賬。 \| |
| L0 | `fig1:2025 全年（億元）[0]=2173.8` | amount_yi | 2173.8 | charts_v1.json fig1 (2025 全年（億元）) |
| L0 | `fig1:2025 全年（億元）[1]=456.9` | amount_yi | 456.9 | charts_v1.json fig1 (2025 全年（億元）) |
| L0 | `fig1:2025 全年（億元）[2]=181.0` | amount_yi | 181 | charts_v1.json fig1 (2025 全年（億元）) |
| L0 | `fig1:2025 全年（億元）[3]=207.1` | amount_yi | 207.1 | charts_v1.json fig1 (2025 全年（億元）) |
| L0 | `fig1:2026 上半年（億元）[0]=1187.1` | amount_yi | 1187.1 | charts_v1.json fig1 (2026 上半年（億元）) |
| L0 | `fig1:2026 上半年（億元）[1]=251.9` | amount_yi | 251.9 | charts_v1.json fig1 (2026 上半年（億元）) |
| L0 | `fig1:2026 上半年（億元）[2]=86.7` | amount_yi | 86.7 | charts_v1.json fig1 (2026 上半年（億元）) |
| L0 | `fig1:2026 上半年（億元）[3]=105.0` | amount_yi | 105 | charts_v1.json fig1 (2026 上半年（億元）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[0]=289.13` | pct | 289.13 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[1]=233.21` | pct | 233.21 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[2]=211.64` | pct | 211.64 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[3]=204.74` | pct | 204.74 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[4]=200.11` | pct | 200.11 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
| L0 | `fig3:2026 年 9 月底撥備覆蓋率（%）[5]=198.3` | pct | 198.3 | charts_v1.json fig3 (2026 年 9 月底撥備覆蓋率（%）) |
