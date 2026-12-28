# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/03618/report_v1.md` |
| 對照底稿 | `workspace/03618/verified_metrics.json`, `workspace/03618/report_metrics.json`, `workspace/03618/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 590 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 212 |
| `ROUNDED_MATCH`（報告取整吻合） | 15 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 137 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 226 |
| JSON 自動命中率 | 38.5% (227/590) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L7 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | conclusion: 重慶農商行憑藉 73.47% 縣域儲蓄底盤把存款成本壓降至 1.24%，推動淨息差逆勢回升至 1 |
| L7 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | conclusion: 重慶農商行憑藉 73.47% 縣域儲蓄底盤把存款成本壓降至 1.24%，推動淨息差逆勢回升至 1 |
| L19 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣 |
| L19 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣 |
| L19 | `11.0%` | pct | 11 | 10.9400 | 0.0600 | `report_metrics::economic_profit_anchor.roae_26q3_ann_pct` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣 |
| L19 | `0.38 倍` | multiple | 0.38 | 0.4000 | 0.0200 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣 |
| L25 | `9.41%` | pct | 9.41 | 9.3600 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | \| 綠 \| 利潤與回報（2026 首九個月） \| RMB 115.34 億 \| 歸母淨利同比 +7.86%（年化 |
| L26 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| 橙 \| 資產質量（2026 年 9 月底） \| 不良 1.05% \| 撥備覆蓋率 353.00%、偏離度 7 |
| L43 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | > [!TLDR] 本章一句話：重慶農商行最核心的護城河不在放貸多激進，而是深耕重慶區縣吸收到 73.47% 的低成本縣 |
| L43 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | > [!TLDR] 本章一句話：重慶農商行最核心的護城河不在放貸多激進，而是深耕重慶區縣吸收到 73.47% 的低成本縣 |
| L47 | `1.73%` | pct | 1.73 | -1.7100 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_vs_median_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.45%` | pct | 1.45 | 1.3800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.66%` | pct | 1.66 | -1.7100 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_vs_median_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.36%` | pct | 1.36 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.46%` | pct | 1.46 | 1.3800 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L47 | `1.60%` | pct | 1.6 | 1.5600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | 這種龐大的縣域儲蓄底盤帶來兩個直接優勢：第一，隨著近年定期存款掛牌利率下調並陸續到期重定價，全行平均存款付息率由 202 |
| L51 | `0.71%` | pct | 0.71 | 0.6700 | 0.0400 | `verified_metrics::ttm_verified[2026H1_TTM].ratios.other_income_share_of_op_pct` | \| 總資產 \| 15,153.82 \| 16,661.84 \| 17,886.87 \| **17,760.75 |
| L55 | `1.45%` | pct | 1.45 | 1.3800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 平均存款付息率（年化） \| 1.73% \| 1.45% \| **1.24%** \| 本期未披露 \| 18 |
| L55 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | \| 平均存款付息率（年化） \| 1.73% \| 1.45% \| **1.24%** \| 本期未披露 \| 18 |
| L66 | `9.41%` | pct | 9.41 | 9.3600 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | > [!TLDR] 本章一句話：好消息是 2026 首九個月營收大增 8.44%、利息淨收入重挑大樑（+12.95%）， |
| L75 | `13.42%` | pct | 13.42 | 13.5100 | 0.0900 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | \| 交易與處置金融資產收益佔營收比 \| 13.42% \| 10.13% \| 9.23% \| **9.23%** |
| L75 | `9.23%` | pct | 9.23 | 9.2000 | 0.0300 | `verified_metrics::market_valuation.target_quote.roe_pct` | \| 交易與處置金融資產收益佔營收比 \| 13.42% \| 10.13% \| 9.23% \| **9.23%** |
| L75 | `9.23%` | pct | 9.23 | 9.2000 | 0.0300 | `verified_metrics::market_valuation.target_quote.roe_pct` | \| 交易與處置金融資產收益佔營收比 \| 13.42% \| 10.13% \| 9.23% \| **9.23%** |
| L79 | `9.41%` | pct | 9.41 | 9.3600 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | \| 實際所得稅率（ETR） \| 8.02% \| 9.41% \| 15.64% \| **15.23%** \|  |
| L83 | `13.42%` | pct | 13.42 | 13.5100 | 0.0900 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | **一個好消息：債市浮盈依賴大幅收斂，盈利回歸利息本業。** 2024 年債市大牛市時，交易與處置金融資產收益一度佔到營 |
| L83 | `9.23%` | pct | 9.23 | 9.2000 | 0.0300 | `verified_metrics::market_valuation.target_quote.roe_pct` | **一個好消息：債市浮盈依賴大幅收斂，盈利回歸利息本業。** 2024 年債市大牛市時，交易與處置金融資產收益一度佔到營 |
| L86 | `4.61 億元` | amount_yi | 4.61 | 4.5700 | 0.0400 | `verified_metrics::market_valuation.target_quote.pe_forward` | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68 |
| L86 | `2.68%` | pct | 2.68 | -2.7600 | 0.0800 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.true_ibd_incl_lease` | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68 |
| L86 | `2.43%` | pct | 2.43 | 2.3600 | 0.0700 | `verified_metrics::periods_verified[2024FY].ratios.other_income_share_of_op_pct` | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68 |
| L86 | `1.0 倍` | multiple | 1 | 1.0600 | 0.0600 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.cons_to_parent_assets_x` | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68 |
| L87 | `12.18 億元` | amount_yi | 12.18 | 12.1267 | 0.0533 | `raw_extracted::periods[2025FY].income_statement.fvoci_disposal_gain` | 2. **免稅盾縮水推高實際稅率**：過往重慶農商行因重倉免徵所得稅的國債與地方政府債，實際稅率長期壓在 8%–9.4% |
| L88 | `4.53%` | pct | 4.53 | 4.5600 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | 3. **輕資本手續費（中收）持續失血**：手續費及佣金淨收入由 2021 年的 27.24 億元一路萎縮至 2025  |
| L88 | `12.14%` | pct | 12.14 | 12.1900 | 0.0500 | `verified_metrics::periods_verified[2026H1].ratios.true_ibd_ratio_pct` | 3. **輕資本手續費（中收）持續失血**：手續費及佣金淨收入由 2021 年的 27.24 億元一路萎縮至 2025  |
| L88 | `9.45%` | pct | 9.45 | 9.3600 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | 3. **輕資本手續費（中收）持續失血**：手續費及佣金淨收入由 2021 年的 27.24 億元一路萎縮至 2025  |
| L92 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | > [!TLDR] 本章一句話：表面不良率（1.05%）、逾期認定（偏離度 72.35%）與撥備厚墊（353.00%）仍 |
| L94 | `0.56 億元` | amount_yi | 0.56 | 0.4718 | 0.0882 | `raw_extracted::periods[2026H1].income_statement.other_income` | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.8 |
| L94 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.8 |
| L94 | `1.25%` | pct | 1.25 | 1.2200 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.8 |
| L94 | `1.29%` | pct | 1.29 | 1.2200 | 0.0700 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.8 |
| L98 | `1.18%` | pct | 1.18 | 1.2200 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | \| 合併不良貸款率 \| 1.18% \| 1.08% \| 1.05% \| **1.05%** \| 綠｜五年連降 |
| L98 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| 合併不良貸款率 \| 1.18% \| 1.08% \| 1.05% \| **1.05%** \| 綠｜五年連降 |
| L98 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| 合併不良貸款率 \| 1.18% \| 1.08% \| 1.05% \| **1.05%** \| 綠｜五年連降 |
| L99 | `1.04%` | pct | 1.04 | 0.9800 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| * |
| L99 | `1.60%` | pct | 1.6 | 1.5600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| * |
| L99 | `0.55%` | pct | 0.55 | 0.5800 | 0.0300 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.other_income_share_of_op_pct` | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| * |
| L99 | `2.07%` | pct | 2.07 | 2.0200 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| * |
| L99 | `0.54%` | pct | 0.54 | 0.5800 | 0.0400 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.other_income_share_of_op_pct` | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| * |
| L102 | `1.46%` | pct | 1.46 | 1.3800 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| * |
| L102 | `1.42%` | pct | 1.42 | 1.3800 | 0.0400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| * |
| L102 | `1.40%` | pct | 1.4 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| * |
| L103 | `0.51%` | pct | 0.51 | 0.4900 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.other_income_share_of_op_pct` | \| 已重組貸款餘額（億元）／佔總貸款 \| — \| 35.09（0.44%） \| **43.45（0.51%）** |
| L104 | `3.96%` | pct | 3.96 | 3.9900 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47 |
| L111 | `26.68 億元` | amount_yi | 26.68 | 26.7280 | 0.0480 | `raw_extracted::periods[2023FY].income_statement.other_non_interest_income` | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%* |
| L111 | `43.92 億元` | amount_yi | 43.92 | 43.9800 | 0.0600 | `raw_extracted::periods[2024FY].balance_sheet.fixed_assets` | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%* |
| L111 | `3.31%` | pct | 3.31 | -3.4000 | 0.0900 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2023FY_vs_2022FY.revenue` | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%* |
| L111 | `1.49%` | pct | 1.49 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%* |
| L111 | `0.60%` | pct | 0.6 | 0.5800 | 0.0200 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.other_income_share_of_op_pct` | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%* |
| L112 | `0.35%` | pct | 0.35 | 0.3300 | 0.0200 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62 |
| L112 | `0.80%` | pct | 0.8 | 0.8500 | 0.0500 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62 |
| L118 | `8.5%` | pct | 8.5 | 8.4400 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（C |
| L120 | `1.36%` | pct | 1.36 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 套用銀行業資本質量記分卡（模組 8A）檢驗，它的本錢「水分極少」：第一，商譽僅 **4.40 億元**（僅佔核心一級資本 |
| L125 | `8.5%` | pct | 8.5 | 8.4400 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.8 |
| L126 | `+11.83%` | pct | 11.83 | 11.8100 | 0.0200 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | \| 風險加權資產（RWA，億元） \| 8,880.53 \| 10,348.11 \| 11,430.37 \| * |
| L126 | `+1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | \| 風險加權資產（RWA，億元） \| 8,880.53 \| 10,348.11 \| 11,430.37 \| * |
| L127 | `9.91%` | pct | 9.91 | 9.8600 | 0.0500 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | \| 遞延所得稅資產（DTA）／CET1 淨額 \| — \| 10.77% \| 9.91% \| **9.42%** |
| L127 | `9.42%` | pct | 9.42 | 9.3600 | 0.0600 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | \| 遞延所得稅資產（DTA）／CET1 淨額 \| — \| 10.77% \| 9.91% \| **9.42%** |
| L134 | `+11.83%` | pct | 11.83 | 11.8100 | 0.0200 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允 |
| L134 | `11.87%` | pct | 11.87 | 11.8100 | 0.0600 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允 |
| L134 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允 |
| L146 | `3.05 倍` | multiple | 3.05 | 3.0000 | 0.0500 | `verified_metrics::verification_summary.derived_standalone_quarters` | \| 母銀行單體淨利潤（億元人民幣） \| — \| 105.00 \| **108.53** \| — \| 佔合併淨 |
| L153 | `61.23 億元` | amount_yi | 61.23 | 61.1777 | 0.0523 | `raw_extracted::periods[2026H1].balance_sheet.employee_benefits_payable` | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資 |
| L153 | `2.33%` | pct | 2.33 | 2.3600 | 0.0300 | `verified_metrics::periods_verified[2024FY].ratios.other_income_share_of_op_pct` | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資 |
| L163 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| **重慶農商行（03618.HK）** \| **0.450x** \| **5.51x** \| **4.57x |
| L163 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| **重慶農商行（03618.HK）** \| **0.450x** \| **5.51x** \| **4.57x |
| L164 | `1.46%` | pct | 1.46 | 1.3800 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46%  |
| L164 | `5.47x` | multiple | 5.47 | 5.5100 | 0.0400 | `verified_metrics::market_valuation.target_quote.pe_ttm` | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46%  |
| L164 | `5.10x` | multiple | 5.1 | 5.1900 | 0.0900 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.net_profit_cash_content_x` | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46%  |
| L165 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \ |
| L165 | `0.357x` | multiple | 0.357 | 0.4000 | 0.0430 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \ |
| L165 | `3.25x` | multiple | 3.25 | 3.2200 | 0.0300 | `verified_metrics::periods_verified[2026Q3].ratios.net_profit_cash_content_x` | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \ |
| L166 | `1.60%` | pct | 1.6 | 1.5600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60%  |
| L166 | `0.522x` | multiple | 0.522 | 0.4500 | 0.0720 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60%  |
| L167 | `1.36%` | pct | 1.36 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36%  |
| L167 | `1.29%` | pct | 1.29 | 1.2200 | 0.0700 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36%  |
| L176 | `1.04 倍` | multiple | 1.04 | 1.0600 | 0.0200 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.cons_to_parent_assets_x` | 1. **經濟利潤估值錨檢驗**：按銀行業股權成本 k ＝ 10.5% 與 2026 首九個月年化 ROAE **10. |
| L176 | `0.43 倍` | multiple | 0.43 | 0.4500 | 0.0200 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | 1. **經濟利潤估值錨檢驗**：按銀行業股權成本 k ＝ 10.5% 與 2026 首九個月年化 ROAE **10. |
| L177 | `0.357 倍` | multiple | 0.357 | 0.4000 | 0.0430 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | 2. **相對估值呈現「盈便宜、賬不便宜」**：與同業比，重慶農商行的預測市盈率 **4.57 倍**（折價 -19.4 |
| L178 | `0.35 倍` | multiple | 0.35 | 0.4000 | 0.0500 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | 3. **三檔情景賠率測算（`report_metrics.json`）**：以每股淨資產 14.92 港元為錨，**熊 |
| L178 | `0.48 倍` | multiple | 0.48 | 0.4500 | 0.0300 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | 3. **三檔情景賠率測算（`report_metrics.json`）**：以每股淨資產 14.92 港元為錨，**熊 |
| L178 | `0.38 倍` | multiple | 0.38 | 0.4000 | 0.0200 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | 3. **三檔情景賠率測算（`report_metrics.json`）**：以每股淨資產 14.92 港元為錨，**熊 |
| L186 | `0.05%` | pct | 0.05 | 0.0000 | 0.0500 | `verified_metrics::periods_verified[2021FY].ratios.true_ibd_ratio_pct` | - **機理與影響**：600 萬罰款僅佔 2025 年淨利 **0.05%**，直接財務衝擊微乎其微；但原行長空缺數月 |
| L190 | `1.36%` | pct | 1.36 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | - **現象與機理**：8 月 24 日全額行使贖回權清償 2021 年發行的 40 億元無固定期限資本債券（票面利率  |
| L191 | `3.90%` | pct | 3.9 | 3.9900 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | - **對股東意義**：以真金白銀證明核心資本充裕、無須續發高息永續債「借新還舊」，直接增厚普通股股東可分配利潤（下一筆 |
| L194 | `9.99 億元` | amount_yi | 9.99 | 9.9558 | 0.0342 | `raw_extracted::periods[2025H1].income_statement.fvoci_disposal_gain` | - **現象與機理**：2025 全年核銷 14.00 億元、2026 上半年再核銷 9.99 億元，把歷史遺留的攤餘成 |
| L208 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先 |
| L208 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先 |
| L209 | `3.31%` | pct | 3.31 | -3.4000 | 0.0900 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2023FY_vs_2022FY.revenue` | - **為何暫不「買入／強力買入」**：現價 6.72 港元（0.45 倍市賬率，處五家同業第 60 百分位）已反映近一 |
| L216 | `0.38 倍` | multiple | 0.38 | 0.4000 | 0.0200 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | \| **治理整改與換屆驗收** \| 在任董事 6 名、限 2027-03 整改 \| 2027-01-06 順利補選 |
| L217 | `0.51%` | pct | 0.51 | 0.4900 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.other_income_share_of_op_pct` | \| **關注類遷徙率與重組貸款** \| 遷徙率 36.68%／重組貸 0.51%（43.45 億） \| 2026  |
| L217 | `0.60%` | pct | 0.6 | 0.5800 | 0.0200 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.other_income_share_of_op_pct` | \| **關注類遷徙率與重組貸款** \| 遷徙率 36.68%／重組貸 0.51%（43.45 億） \| 2026  |
| L218 | `1.0 倍` | multiple | 1 | 1.0600 | 0.0600 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.cons_to_parent_assets_x` | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% |
| L219 | `11.87%` | pct | 11.87 | 11.8100 | 0.0600 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | \| **核心本錢與債市利率衝擊** \| 集團 CET1 12.53%（母行 11.87%）／OCI 敏感度 -123 |
| L219 | `11.0%` | pct | 11 | 10.9400 | 0.0600 | `report_metrics::economic_profit_anchor.roae_26q3_ann_pct` | \| **核心本錢與債市利率衝擊** \| 集團 CET1 12.53%（母行 11.87%）／OCI 敏感度 -123 |
| L220 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| **息差、稅率與盈利彈性** \| NIM 1.63%／ETR 15.23%／單季淨利 +12.39% \| NI |
| L221 | `0.80%` | pct | 0.8 | 0.8500 | 0.0500 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | \| **廣義政信與整改違約風險** \| 水利公共設施不良 0.47%／整改進行中 \| 水利公共設施不良率突破 0. |
| L231 | `1.24%` | pct | 1.24 | 1.2200 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | \| 1. 生息資產與負債格局 \| 20 \| **16** \| 80% \| 縣域存款佔比 73.47%、存款付息 |
| L232 | `1.05%` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35 |
| L233 | `4.61 億` | amount_yi | 4.61 | 4.5700 | 0.0400 | `verified_metrics::market_valuation.target_quote.pe_forward` | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3 |
| L234 | `1.63%` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII + |
| L234 | `9.23%` | pct | 9.23 | 9.2000 | 0.0300 | `verified_metrics::market_valuation.target_quote.roe_pct` | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII + |
| L234 | `4.53%` | pct | 4.53 | 4.5600 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII + |
| L235 | `1.36%` | pct | 1.36 | 1.3800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | \| 5. 資本質量、8A 與治理 \| 20 \| **13** \| 65% \| CET1 12.53%、商譽僅  |
| L235 | `9.42%` | pct | 9.42 | 9.3600 | 0.0600 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | \| 5. 資本質量、8A 與治理 \| 20 \| **13** \| 65% \| CET1 12.53%、商譽僅  |
| L242 | `61.23 億` | amount_yi | 61.23 | -61.2449 | 0.0149 | `raw_extracted::periods[2025Q3].income_statement.operating_expenses` | - **已啟用**：`8A 銀行資本質量記分卡與三紅旗`（命中紅旗 #2 核銷高於計提黃旗）；`8D 聯營還原`（小米消 |
| L242 | `9.42%` | pct | 9.42 | 9.3600 | 0.0600 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | - **已啟用**：`8A 銀行資本質量記分卡與三紅旗`（命中紅旗 #2 核銷高於計提黃旗）；`8D 聯營還原`（小米消 |
| L249 | `0.35x` | multiple | 0.35 | 0.4000 | 0.0500 | `verified_metrics::periods_verified[2024FY].ratios.net_profit_cash_content_x` | \| **熊市情景** \| 0.35x \| **HK$5.22** \| -22.3% \| 7.49% \| 關注 |
| L250 | `1.60%` | pct | 1.6 | 1.5600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | \| **基準情景** \| 0.48x \| **HK$7.16** \| +6.6% \| 5.46% \| 202 |
| L250 | `0.48x` | multiple | 0.48 | 0.4500 | 0.0300 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | \| **基準情景** \| 0.48x \| **HK$7.16** \| +6.6% \| 5.46% \| 202 |
| L0 | `fig1:淨息差（%）[1]=1.97` | pct | 1.97 | 2.0200 | 0.0500 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig1:淨息差（%）[3]=1.61` | pct | 1.61 | 1.5600 | 0.0500 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig1:淨息差（%）[5]=1.66` | pct | 1.66 | 1.5600 | 0.1000 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig1:淨息差（%）[6]=1.63` | pct | 1.63 | 1.5600 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig3:不良貸款率（%）[0]=1.25` | pct | 1.25 | 1.2200 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig3:不良貸款率（%）[2]=1.19` | pct | 1.19 | 1.2200 | 0.0300 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig3:不良貸款率（%）[3]=1.18` | pct | 1.18 | 1.2200 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig3:不良貸款率（%）[5]=1.05` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig3:不良貸款率（%）[6]=1.05` | pct | 1.05 | 0.9800 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig4:核心一級資本比率（%）[0]=12.47` | pct | 12.47 | 12.5300 | 0.0600 | `report_metrics::stress_and_capital.cet1_26q3_pct` | charts_v1.json fig4 (核心一級資本比率（%）) |
| L0 | `fig4:核心一級資本比率（%）[2]=13.53` | pct | 13.53 | 13.5100 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | charts_v1.json fig4 (核心一級資本比率（%）) |
| L0 | `fig6:市賬率（倍）[1]=0.357` | pct | 0.357 | 0.3300 | 0.0270 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | charts_v1.json fig6 (市賬率（倍）) |
| L0 | `fig6:市賬率（倍）[2]=0.404` | pct | 0.404 | 0.4300 | 0.0260 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.investment_income_share_of_op_pct` | charts_v1.json fig6 (市賬率（倍）) |
| L0 | `fig6:市賬率（倍）[3]=0.45` | pct | 0.45 | 0.4300 | 0.0200 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.investment_income_share_of_op_pct` | charts_v1.json fig6 (市賬率（倍）) |
| L0 | `fig6:市賬率（倍）[4]=0.522` | pct | 0.522 | 0.4900 | 0.0320 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.other_income_share_of_op_pct` | charts_v1.json fig6 (市賬率（倍）) |
| L0 | `fig6:市賬率（倍）[5]=0.629` | pct | 0.629 | 0.6700 | 0.0410 | `verified_metrics::ttm_verified[2026H1_TTM].ratios.other_income_share_of_op_pct` | charts_v1.json fig6 (市賬率（倍）) |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L6 | `HK$6.72` | amount_unit | 6.72 | 6.7200 | 0.0000 | `report_metrics::valuation_and_dividend.price_hkd`（每股/單價） | EXACT_MATCH |
| L7 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L7 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L7 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L12 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L13 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L13 | `4.57 倍` | multiple | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L19 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L19 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L19 | `11.81%` | pct | 11.81 | 11.8100 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L19 | `11.39%` | pct | 11.39 | 11.3900 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.target_vs_median_pct` | EXACT_MATCH |
| L19 | `+6.6%` | pct | 6.6 | 6.6000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2023FY_vs_2022FY_BS.total_assets` | EXACT_MATCH |
| L19 | `-22.3%` | pct | -22.3 | -22.3000 | 0.0000 | `report_metrics::scenarios.bear.upside_pct` | EXACT_MATCH |
| L19 | `6.89%` | pct | 6.89 | 6.8900 | 0.0000 | `report_metrics::valuation_and_dividend.buy_trigger_yield_pct` | EXACT_MATCH |
| L19 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L24 | `RMB 234.85 億` | amount_yi | 234.85 | 234.8491 | 0.0009 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | EXACT_MATCH |
| L24 | `+8.44%` | pct | 8.44 | 8.4400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L24 | `+9.86%` | pct | 9.86 | 9.8600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L25 | `RMB 115.34 億` | amount_yi | 115.34 | 115.3363 | 0.0037 | `raw_extracted::periods[2026Q3].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L25 | `+7.86%` | pct | 7.86 | 7.8600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L25 | `10.94%` | pct | 10.94 | 10.9400 | 0.0000 | `report_metrics::economic_profit_anchor.roae_26q3_ann_pct` | EXACT_MATCH |
| L27 | `40 億` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L27 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L28 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L28 | `HK$0.3909` | amount_unit | 0.3909 | 0.3909 | 0.0000 | `report_metrics::valuation_and_dividend.dps_full_cycle_hkd` | EXACT_MATCH |
| L29 | `25.48%` | pct | 25.48 | 25.4800 | 0.0000 | `report_metrics::valuation_and_dividend.ah_premium_pct` | EXACT_MATCH |
| L29 | `60%` | pct | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_percentile` | EXACT_MATCH |
| L29 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L31 | `40 億` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L35 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025H1_vs_2024FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L43 | `40%` | pct | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_percentile` | EXACT_MATCH |
| L45 | `17,760.75 億元` | amount_yi | 17760.8 | 17760.7455 | 0.0045 | `raw_extracted::periods[2026Q3].balance_sheet.total_assets`（原表×1000→億） | EXACT_MATCH |
| L45 | `10,732.79 億元` | amount_yi | 10732.8 | 10732.7909 | 0.0009 | `raw_extracted::periods[2026Q3].balance_sheet.customer_deposits`（原表×1000→億） | EXACT_MATCH |
| L45 | `8,368.60 億元` | amount_yi | 8368.6 | 8368.5950 | 0.0050 | `raw_extracted::periods[2026Q3].notes.gross_customer_loans`（原表×1000→億） | EXACT_MATCH |
| L62 | `7,175.78 億元` | amount_yi | 7175.78 | 7175.7831 | 0.0031 | `raw_extracted::periods[2026Q3].notes.financial_investments_total`（原表×1000→億） | EXACT_MATCH |
| L62 | `0.86%` | pct | 0.86 | 0.8500 | 0.0100 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L66 | `8.44%` | pct | 8.44 | 8.4400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L68 | `234.85 億元` | amount_yi | 234.85 | 234.8491 | 0.0009 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | EXACT_MATCH |
| L68 | `115.34 億元` | amount_yi | 115.34 | 115.3363 | 0.0037 | `raw_extracted::periods[2026Q3].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L68 | `304.48 億元` | amount_yi | 304.48 | 304.4816 | 0.0016 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.revenue` | EXACT_MATCH |
| L68 | `129.68 億元` | amount_yi | 129.68 | 129.6846 | 0.0046 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.net_profit_parent` | EXACT_MATCH |
| L68 | `+8.44%` | pct | 8.44 | 8.4400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L68 | `+9.86%` | pct | 9.86 | 9.8600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L68 | `+7.86%` | pct | 7.86 | 7.8600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L68 | `+12.39%` | pct | 12.39 | 12.3900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L68 | `10.94%` | pct | 10.94 | 10.9400 | 0.0000 | `report_metrics::economic_profit_anchor.roae_26q3_ann_pct` | EXACT_MATCH |
| L83 | `12.68 億元` | amount_yi | 12.68 | 12.6794 | 0.0006 | `raw_extracted::periods[2024FY].income_statement.ac_disposal_gain`（原表×1000→億） | EXACT_MATCH |
| L83 | `0.08 億元` | amount_yi | 0.08 | 0.0798 | 0.0002 | `raw_extracted::periods[2026H1].income_statement.ac_disposal_gain`（原表×1000→億） | EXACT_MATCH |
| L86 | `1.15 億元` | amount_yi | 1.15 | 1.1530 | 0.0030 | `raw_extracted::periods[2026H1].notes.ecl_allowance_bills_fvoci`（原表×1000→億） | EXACT_MATCH |
| L86 | `19.93 億元` | amount_yi | 19.93 | -19.9301 | 0.0001 | `raw_extracted::periods[2026H1].income_statement.ecl_charge`（原表×1000→億） | EXACT_MATCH |
| L87 | `9.95 億元` | amount_yi | 9.95 | 9.9558 | 0.0058 | `raw_extracted::periods[2025H1].income_statement.fvoci_disposal_gain`（原表×1000→億） | EXACT_MATCH |
| L87 | `+13.51%` | pct | 13.51 | 13.5100 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | EXACT_MATCH |
| L87 | `+7.86%` | pct | 7.86 | 7.8600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L88 | `27.24 億元` | amount_yi | 27.24 | 27.2420 | 0.0020 | `raw_extracted::periods[2021FY].income_statement.net_fee_income`（原表×1000→億） | EXACT_MATCH |
| L88 | `12.94 億元` | amount_yi | 12.94 | 12.9444 | 0.0044 | `raw_extracted::periods[2025FY].income_statement.net_fee_income`（原表×1000→億） | EXACT_MATCH |
| L88 | `10.65 億元` | amount_yi | 10.65 | 10.6455 | 0.0045 | `raw_extracted::periods[2026Q3].income_statement.net_fee_income`（原表×1000→億） | EXACT_MATCH |
| L88 | `1,449.48 億元` | amount_yi | 1449.48 | 1449.4800 | 0.0000 | `raw_extracted::periods[2026H1].notes.unconsolidated_wmp_aum`（原表×1000→億） | EXACT_MATCH |
| L94 | `87.84 億元` | amount_yi | 87.84 | 87.8400 | 0.0000 | `raw_extracted::periods[2026Q3].notes.npl_balance`（原表×1000→億） | EXACT_MATCH |
| L94 | `2.03%` | pct | 2.03 | 2.0200 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L94 | `0.86%` | pct | 0.86 | 0.8500 | 0.0100 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L94 | `0.00%` | pct | 0 | 0.0000 | 0.0000 | `verified_metrics::periods_verified[2021FY].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L103 | `0.44%` | pct | 0.44 | 0.4300 | 0.0100 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L111 | `43.45 億元` | amount_yi | 43.45 | 43.4510 | 0.0010 | `raw_extracted::periods[2026H1].notes.restructured_loans`（原表×1000→億） | EXACT_MATCH |
| L111 | `22.19 億元` | amount_yi | 22.19 | 22.1893 | 0.0007 | `raw_extracted::periods[2026H1].notes.write_offs_loans`（原表×1000→億） | EXACT_MATCH |
| L111 | `15.84 億元` | amount_yi | 15.84 | 15.8400 | 0.0000 | `raw_extracted::periods[2026H1].notes.npl_abs_securitized_transfer`（原表×1000→億） | EXACT_MATCH |
| L112 | `0.47%` | pct | 0.47 | 0.4800 | 0.0100 | `verified_metrics::periods_verified[2026H1].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L116 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L118 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L118 | `7.5%` | pct | 7.5 | 7.4900 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2022FY_vs_2021FY.net_profit_parent` | EXACT_MATCH |
| L118 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::economic_profit_anchor.cost_of_equity_pct` | EXACT_MATCH |
| L120 | `4.40 億元` | amount_yi | 4.4 | 4.4010 | 0.0010 | `raw_extracted::periods[2023FY].notes.ifrs_cas_goodwill_diff`（原表×1000→億） | EXACT_MATCH |
| L120 | `40 億元` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L120 | `1.60 億元` | amount_yi | 1.6 | 1.5925 | 0.0075 | `raw_extracted::periods[2024FY].notes.ecl_allowance_bills_fvoci`（原表×1000→億） | EXACT_MATCH |
| L120 | `19.99 億元` | amount_yi | 19.99 | 19.9931 | 0.0031 | `raw_extracted::periods[2026Q3].balance_sheet.other_equity_instruments`（原表×1000→億） | EXACT_MATCH |
| L120 | `1,734.00 億元` | amount_yi | 1734 | 1733.9960 | 0.0040 | `raw_extracted::periods[2026Q3].notes.hqla`（原表×1000→億） | EXACT_MATCH |
| L120 | `0.30%` | pct | 0.3 | 0.2900 | 0.0100 | `verified_metrics::periods_verified[2025FY].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L120 | `4.00%` | pct | 4 | 3.9900 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L124 | `12.33%` | pct | 12.33 | 12.3300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26h1_pct` | EXACT_MATCH |
| L124 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L124 | `7.5%` | pct | 7.5 | 7.4900 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2022FY_vs_2021FY.net_profit_parent` | EXACT_MATCH |
| L125 | `40 億` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L125 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::economic_profit_anchor.cost_of_equity_pct` | EXACT_MATCH |
| L134 | `3,421.11 億元` | amount_yi | 3421.11 | 3421.1104 | 0.0004 | `raw_extracted::periods[2026Q3].balance_sheet.other_debt_investments`（原表×1000→億） | EXACT_MATCH |
| L134 | `48.36 億元` | amount_yi | 48.36 | 48.3627 | 0.0027 | `raw_extracted::periods[2026Q3].balance_sheet.investment_revaluation_reserve`（原表×1000→億） | EXACT_MATCH |
| L134 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L134 | `11.45%` | pct | 11.45 | 11.4500 | 0.0000 | `report_metrics::stress_and_capital.cet1_after_100bp_q3_pct` | EXACT_MATCH |
| L138 | `2.02%` | pct | 2.02 | 2.0200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L138 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L140 | `2.02%` | pct | 2.02 | 2.0200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L140 | `2.02%` | pct | 2.02 | 2.0200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L140 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L140 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L153 | `15,570.70 億元` | amount_yi | 15570.7 | 15570.7021 | 0.0021 | `raw_extracted::periods[2025FY].parent_balance_sheet.total_assets`（原表×1000→億） | EXACT_MATCH |
| L153 | `108.53 億元` | amount_yi | 108.53 | 108.5318 | 0.0018 | `raw_extracted::periods[2025FY].parent_income_statement.net_profit`（原表×1000→億） | EXACT_MATCH |
| L153 | `57.29 億元` | amount_yi | 57.29 | 57.2867 | 0.0033 | `raw_extracted::periods[2025FY].parent_balance_sheet.investments_in_subsidiaries`（原表×1000→億） | EXACT_MATCH |
| L153 | `838.41 億元` | amount_yi | 838.41 | 838.4100 | 0.0000 | `raw_extracted::periods[2026H1].notes.subsidiaries_summary.cqrcb_leasing_80pct.assets`（原表×1000→億） | EXACT_MATCH |
| L153 | `8.88 億元` | amount_yi | 8.88 | 8.8800 | 0.0000 | `raw_extracted::periods[2026H1].notes.subsidiaries_summary.cqrcb_leasing_80pct.net_profit`（原表×1000→億） | EXACT_MATCH |
| L153 | `72.60 億元` | amount_yi | 72.6 | 72.5956 | 0.0044 | `raw_extracted::periods[2026H1].balance_sheet.interbank_deposits`（原表×1000→億） | EXACT_MATCH |
| L153 | `50.29 億元` | amount_yi | 50.29 | 50.2900 | 0.0000 | `raw_extracted::periods[2026H1].notes.subsidiaries_summary.village_banks_12.assets`（原表×1000→億） | EXACT_MATCH |
| L153 | `3.72 億元` | amount_yi | 3.72 | 3.7233 | 0.0033 | `verified_metrics::periods_verified[2025FY].scale_yi.ocf` | EXACT_MATCH |
| L153 | `185.40 億元` | amount_yi | 185.4 | 185.3996 | 0.0004 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.ocf` | EXACT_MATCH |
| L153 | `80%` | pct | 80 | 80.0000 | 0.0000 | `report_metrics::scorecard.dimensions[0].pct` | EXACT_MATCH |
| L157 | `11.39%` | pct | 11.39 | 11.3900 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.target_vs_median_pct` | EXACT_MATCH |
| L157 | `25.48%` | pct | 25.48 | 25.4800 | 0.0000 | `report_metrics::valuation_and_dividend.ah_premium_pct` | EXACT_MATCH |
| L157 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L157 | `0.453 倍` | multiple | 0.453 | 0.4500 | 0.0030 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L157 | `4.57 倍` | multiple | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L157 | `HK$6.72` | amount_unit | 6.72 | 6.7200 | 0.0000 | `report_metrics::valuation_and_dividend.price_hkd`（每股/單價） | EXACT_MATCH |
| L163 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L163 | `+11.81%` | pct | 11.81 | 11.8100 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L163 | `0.450x` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L163 | `5.51x` | multiple | 5.51 | 5.5100 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L163 | `4.57x` | multiple | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L164 | `+3.99%` | pct | 3.99 | 3.9900 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L164 | `0.404x` | multiple | 0.404 | 0.4040 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L165 | `0.98%` | pct | 0.98 | 0.9800 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | EXACT_MATCH |
| L166 | `0.99%` | pct | 0.99 | 0.9800 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | EXACT_MATCH |
| L166 | `6.77x` | multiple | 6.77 | 6.7700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.peer_median` | EXACT_MATCH |
| L168 | `2.03%` | pct | 2.03 | 2.0200 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L169 | `60%` | pct | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_percentile` | EXACT_MATCH |
| L169 | `40%` | pct | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.target_percentile` | EXACT_MATCH |
| L169 | `+3.99%` | pct | 3.99 | 3.9900 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L169 | `60%` | pct | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_percentile` | EXACT_MATCH |
| L176 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::economic_profit_anchor.cost_of_equity_pct` | EXACT_MATCH |
| L176 | `10.94%` | pct | 10.94 | 10.9400 | 0.0000 | `report_metrics::economic_profit_anchor.roae_26q3_ann_pct` | EXACT_MATCH |
| L176 | `9.20%` | pct | 9.2 | 9.2000 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L176 | `24.31%` | pct | 24.31 | 24.3100 | 0.0000 | `report_metrics::economic_profit_anchor.implied_cost_of_equity_pct` | EXACT_MATCH |
| L176 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L177 | `-19.40%` | pct | -19.4 | -19.4000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_forward.target_vs_median_pct` | EXACT_MATCH |
| L177 | `+25.48%` | pct | 25.48 | 25.4800 | 0.0000 | `report_metrics::valuation_and_dividend.ah_premium_pct` | EXACT_MATCH |
| L177 | `+11.81%` | pct | 11.81 | 11.8100 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L177 | `80%` | pct | 80 | 80.0000 | 0.0000 | `report_metrics::scorecard.dimensions[0].pct` | EXACT_MATCH |
| L177 | `4.57 倍` | multiple | 4.57 | 4.5700 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L177 | `0.450 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L177 | `0.453 倍` | multiple | 0.453 | 0.4500 | 0.0030 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L177 | `0.404 倍` | multiple | 0.404 | 0.4040 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L178 | `-22.3%` | pct | -22.3 | -22.3000 | 0.0000 | `report_metrics::scenarios.bear.upside_pct` | EXACT_MATCH |
| L178 | `7.49%` | pct | 7.49 | 7.4900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2022FY_vs_2021FY.net_profit_parent` | EXACT_MATCH |
| L178 | `+6.6%` | pct | 6.6 | 6.6000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2023FY_vs_2022FY_BS.total_assets` | EXACT_MATCH |
| L178 | `5.46%` | pct | 5.46 | 5.4600 | 0.0000 | `report_metrics::scenarios.base.implied_div_yield_pct` | EXACT_MATCH |
| L178 | `+24.3%` | pct | 24.3 | 24.3000 | 0.0000 | `report_metrics::scenarios.bull.upside_pct` | EXACT_MATCH |
| L178 | `4.68%` | pct | 4.68 | 4.6800 | 0.0000 | `report_metrics::scenarios.bull.implied_div_yield_pct` | EXACT_MATCH |
| L178 | `+6.6%` | pct | 6.6 | 6.6000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2023FY_vs_2022FY_BS.total_assets` | EXACT_MATCH |
| L178 | `-22.3%` | pct | -22.3 | -22.3000 | 0.0000 | `report_metrics::scenarios.bear.upside_pct` | EXACT_MATCH |
| L178 | `6.89%` | pct | 6.89 | 6.8900 | 0.0000 | `report_metrics::valuation_and_dividend.buy_trigger_yield_pct` | EXACT_MATCH |
| L182 | `40 億` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L189 | `40 億元` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L189 | `4.00%` | pct | 4 | 3.9900 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L190 | `40 億元` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L190 | `1.60 億元` | amount_yi | 1.6 | 1.5925 | 0.0075 | `raw_extracted::periods[2024FY].notes.ecl_allowance_bills_fvoci`（原表×1000→億） | EXACT_MATCH |
| L190 | `4.00%` | pct | 4 | 3.9900 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L191 | `20 億元` | amount_yi | 20 | 19.9959 | 0.0041 | `raw_extracted::periods[2025FY].balance_sheet.investment_revaluation_reserve`（原表×1000→億） | EXACT_MATCH |
| L198 | `5%` | pct | 5 | 5.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L198 | `0.99%` | pct | 0.99 | 0.9800 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | EXACT_MATCH |
| L198 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025H1_vs_2024FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L201 | `4.40 億元` | amount_yi | 4.4 | 4.4010 | 0.0010 | `raw_extracted::periods[2023FY].notes.ifrs_cas_goodwill_diff`（原表×1000→億） | EXACT_MATCH |
| L208 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L208 | `5.82%` | pct | 5.82 | 5.8200 | 0.0000 | `report_metrics::valuation_and_dividend.true_div_yield_pct` | EXACT_MATCH |
| L209 | `+11.81%` | pct | 11.81 | 11.8100 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L209 | `+6.6%` | pct | 6.6 | 6.6000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2023FY_vs_2022FY_BS.total_assets` | EXACT_MATCH |
| L209 | `-22.3%` | pct | -22.3 | -22.3000 | 0.0000 | `report_metrics::scenarios.bear.upside_pct` | EXACT_MATCH |
| L209 | `0.45 倍` | multiple | 0.45 | 0.4500 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L216 | `6.89%` | pct | 6.89 | 6.8900 | 0.0000 | `report_metrics::valuation_and_dividend.buy_trigger_yield_pct` | EXACT_MATCH |
| L217 | `43.45 億` | amount_yi | 43.45 | 43.4510 | 0.0010 | `raw_extracted::periods[2026H1].notes.restructured_loans`（原表×1000→億） | EXACT_MATCH |
| L219 | `48.36 億` | amount_yi | 48.36 | 48.3627 | 0.0027 | `raw_extracted::periods[2026Q3].balance_sheet.investment_revaluation_reserve`（原表×1000→億） | EXACT_MATCH |
| L219 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L219 | `11.5%` | pct | 11.5 | 11.5000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.operating_profit` | EXACT_MATCH |
| L220 | `+12.39%` | pct | 12.39 | 12.3900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L220 | `1.55%` | pct | 1.55 | 1.5600 | 0.0100 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L220 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2023FY_vs_2022FY.operating_profit` | EXACT_MATCH |
| L221 | `0.47%` | pct | 0.47 | 0.4800 | 0.0100 | `verified_metrics::periods_verified[2026H1].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L231 | `80%` | pct | 80 | 80.0000 | 0.0000 | `report_metrics::scorecard.dimensions[0].pct` | EXACT_MATCH |
| L232 | `43.45 億` | amount_yi | 43.45 | 43.4510 | 0.0010 | `raw_extracted::periods[2026H1].notes.restructured_loans`（原表×1000→億） | EXACT_MATCH |
| L232 | `64%` | pct | 64 | 64.0000 | 0.0000 | `report_metrics::scorecard.dimensions[1].pct` | EXACT_MATCH |
| L232 | `0.86%` | pct | 0.86 | 0.8500 | 0.0100 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L233 | `70%` | pct | 70 | 70.0000 | 0.0000 | `report_metrics::scorecard.dimensions[2].pct` | EXACT_MATCH |
| L234 | `73%` | pct | 73 | 73.0000 | 0.0000 | `report_metrics::scorecard.dimensions[3].pct` | EXACT_MATCH |
| L235 | `40 億` | amount_yi | 40 | 40.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L235 | `65%` | pct | 65 | 65.0000 | 0.0000 | `report_metrics::scorecard.dimensions[4].pct` | EXACT_MATCH |
| L235 | `12.53%` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L235 | `0.30%` | pct | 0.3 | 0.2900 | 0.0100 | `verified_metrics::periods_verified[2025FY].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L236 | `2.02%` | pct | 2.02 | 2.0200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L244 | `48.36 億元` | amount_yi | 48.36 | 48.3627 | 0.0027 | `raw_extracted::periods[2026Q3].balance_sheet.investment_revaluation_reserve`（原表×1000→億） | EXACT_MATCH |
| L245 | `HK$14.92` | amount_unit | 14.92 | 14.9200 | 0.0000 | `report_metrics::valuation_and_dividend.bvps_hkd`（每股/單價） | EXACT_MATCH |
| L247 | `HK$6.72` | amount_unit | 6.72 | 6.7200 | 0.0000 | `report_metrics::valuation_and_dividend.price_hkd`（每股/單價） | EXACT_MATCH |
| L249 | `-22.3%` | pct | -22.3 | -22.3000 | 0.0000 | `report_metrics::scenarios.bear.upside_pct` | EXACT_MATCH |
| L249 | `7.49%` | pct | 7.49 | 7.4900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2022FY_vs_2021FY.net_profit_parent` | EXACT_MATCH |
| L249 | `HK$5.22` | amount_unit | 5.22 | 5.2200 | 0.0000 | `report_metrics::scenarios.bear.price_hkd`（每股/單價） | EXACT_MATCH |
| L250 | `+6.6%` | pct | 6.6 | 6.6000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2023FY_vs_2022FY_BS.total_assets` | EXACT_MATCH |
| L250 | `5.46%` | pct | 5.46 | 5.4600 | 0.0000 | `report_metrics::scenarios.base.implied_div_yield_pct` | EXACT_MATCH |
| L250 | `HK$7.16` | amount_unit | 7.16 | 7.1600 | 0.0000 | `report_metrics::scenarios.base.price_hkd`（每股/單價） | EXACT_MATCH |
| L251 | `+24.3%` | pct | 24.3 | 24.3000 | 0.0000 | `report_metrics::scenarios.bull.upside_pct` | EXACT_MATCH |
| L251 | `4.68%` | pct | 4.68 | 4.6800 | 0.0000 | `report_metrics::scenarios.bull.implied_div_yield_pct` | EXACT_MATCH |
| L251 | `HK$8.36` | amount_unit | 8.36 | 8.3600 | 0.0000 | `report_metrics::scenarios.bull.price_hkd`（每股/單價） | EXACT_MATCH |
| L263 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025H1_vs_2024FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[0]=308.5` | amount_yi | 308.5 | 308.4960 | 0.0040 | `raw_extracted::periods[2021FY].income_statement.revenue`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[1]=289.41` | amount_yi | 289.41 | 289.4130 | 0.0030 | `verified_metrics::periods_verified[2022FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[2]=279.57` | amount_yi | 279.57 | 279.5720 | 0.0020 | `verified_metrics::periods_verified[2023FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[3]=282.31` | amount_yi | 282.31 | 282.3124 | 0.0024 | `raw_extracted::periods[2024FY].income_statement.revenue`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[4]=286.2` | amount_yi | 286.2 | 286.1994 | 0.0006 | `verified_metrics::periods_verified[2025FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `fig2:營業收入（億元）[5]=304.48` | amount_yi | 304.48 | 304.4816 | 0.0016 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.revenue` | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[0]=95.6` | amount_yi | 95.6 | 95.5970 | 0.0030 | `raw_extracted::periods[2021FY].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[1]=102.76` | amount_yi | 102.76 | 102.7560 | 0.0040 | `raw_extracted::periods[2022FY].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[2]=109.02` | amount_yi | 109.02 | 109.0240 | 0.0040 | `verified_metrics::periods_verified[2023FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[3]=115.13` | amount_yi | 115.13 | 115.1275 | 0.0025 | `verified_metrics::periods_verified[2024FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[4]=121.28` | amount_yi | 121.28 | 121.2842 | 0.0042 | `verified_metrics::periods_verified[2025FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig2:歸母淨利潤（億元）[5]=129.68` | amount_yi | 129.68 | 129.6846 | 0.0046 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig3:不良貸款率（%）[1]=1.22` | pct | 1.22 | 1.2200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.operating_margin_pct.target_vs_median_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本比率（%）[5]=12.33` | pct | 12.33 | 12.3300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26h1_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本比率（%）[6]=12.53` | pct | 12.53 | 12.5300 | 0.0000 | `report_metrics::stress_and_capital.cet1_26q3_pct` | EXACT_MATCH |
| L0 | `fig4:核心一級資本比率（%）[7]=11.45` | pct | 11.45 | 11.4500 | 0.0000 | `report_metrics::stress_and_capital.cet1_after_100bp_q3_pct` | EXACT_MATCH |
| L0 | `fig6:市賬率（倍）[0]=0.178` | pct | 0.178 | 0.1700 | 0.0080 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L19 | `25%` | pct | 25 | 25.4800 | 0.4800 | `report_metrics::valuation_and_dividend.ah_premium_pct` | ROUNDED_MATCH |
| L29 | `25%` | pct | 25 | 25.4800 | 0.4800 | `report_metrics::valuation_and_dividend.ah_premium_pct` | ROUNDED_MATCH |
| L39 | `1%` | pct | 1 | 0.9800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | ROUNDED_MATCH |
| L87 | `8%` | pct | 8 | 7.8600 | 0.1400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | ROUNDED_MATCH |
| L87 | `9.4%` | pct | 9.4 | 9.3600 | 0.0400 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | ROUNDED_MATCH |
| L94 | `100%` | pct | 100 | 99.6700 | 0.3300 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_cash_share_pct` | ROUNDED_MATCH |
| L101 | `100%` | pct | 100 | 99.6700 | 0.3300 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_cash_share_pct` | ROUNDED_MATCH |
| L111 | `25%` | pct | 25 | 25.4800 | 0.4800 | `report_metrics::valuation_and_dividend.ah_premium_pct` | ROUNDED_MATCH |
| L134 | `1%` | pct | 1 | 0.9800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2024FY_vs_2023FY.revenue` | ROUNDED_MATCH |
| L169 | `25%` | pct | 25 | 25.4800 | 0.4800 | `report_metrics::valuation_and_dividend.ah_premium_pct` | ROUNDED_MATCH |
| L198 | `14 億港元` | amount_yi | 14 | 14.3482 | 0.3482 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L217 | `35%` | pct | 35 | 35.5000 | 0.5000 | `verified_metrics::periods_verified[2022FY].ratios.net_margin_parent_pct` | ROUNDED_MATCH |
| L220 | `15.5%` | pct | 15.5 | 15.5300 | 0.0300 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.true_ibd_incl_lease` | ROUNDED_MATCH |
| L220 | `+3%` | pct | 3 | 3.2100 | 0.2100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2022FY_vs_2021FY.operating_profit` | ROUNDED_MATCH |
| L0 | `fig1:淨息差（%）[4]=1.6` | pct | 1.6 | 1.5600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L7 | `73.47%` | pct | 73.47 | conclusion: 重慶農商行憑藉 73.47% 縣域儲蓄底盤把存款成本壓降至 1.24%，推動淨息差逆勢回升至 1.63%，並坐擁 1 |
| L7 | `353.00%` | pct | 353 | conclusion: 重慶農商行憑藉 73.47% 縣域儲蓄底盤把存款成本壓降至 1.24%，推動淨息差逆勢回升至 1.63%，並坐擁 1 |
| L7 | `3.31%` | pct | 3.31 | conclusion: 重慶農商行憑藉 73.47% 縣域儲蓄底盤把存款成本壓降至 1.24%，推動淨息差逆勢回升至 1.63%，並坐擁 1 |
| L12 | `36.68%` | pct | 36.68 | score_note: 70 / 100（滿分 100，越高越穩健；芝加哥布斯盲評 65–72 分／中樞 67 分，解盲上調至 70 分）— |
| L19 | `353.00%` | pct | 353 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣域負債護城河（存款付 |
| L19 | `330%` | pct | 330 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣域負債護城河（存款付 |
| L19 | `85%` | pct | 85 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：盲評與解盲雙重確認其縣域負債護城河（存款付 |
| L24 | `+12.95%` | pct | 12.95 | \| 綠 \| 賺多少錢（2026 首九個月收入） \| RMB 234.85 億 \| 同比 +8.44%（第三季單季 +9.86%）；利 |
| L25 | `15.23%` | pct | 15.23 | \| 綠 \| 利潤與回報（2026 首九個月） \| RMB 115.34 億 \| 歸母淨利同比 +7.86%（年化股本回報率 10.9 |
| L26 | `353.00%` | pct | 353 | \| 橙 \| 資產質量（2026 年 9 月底） \| 不良 1.05% \| 撥備覆蓋率 353.00%、偏離度 72.35% 仍厚實； |
| L26 | `72.35%` | pct | 72.35 | \| 橙 \| 資產質量（2026 年 9 月底） \| 不良 1.05% \| 撥備覆蓋率 353.00%、偏離度 72.35% 仍厚實； |
| L26 | `2.23%` | pct | 2.23 | \| 橙 \| 資產質量（2026 年 9 月底） \| 不良 1.05% \| 撥備覆蓋率 353.00%、偏離度 72.35% 仍厚實； |
| L26 | `36.68%` | pct | 36.68 | \| 橙 \| 資產質量（2026 年 9 月底） \| 不良 1.05% \| 撥備覆蓋率 353.00%、偏離度 72.35% 仍厚實； |
| L37 | `120%` | pct | 120 | - **撥備覆蓋率**：銀行提前留出來防範壞賬的「儲備金」是不良貸款餘額的幾倍；監管底線為 120%–150%，優質銀行常維持在 250%  |
| L37 | `150%` | pct | 150 | - **撥備覆蓋率**：銀行提前留出來防範壞賬的「儲備金」是不良貸款餘額的幾倍；監管底線為 120%–150%，優質銀行常維持在 250%  |
| L37 | `250%` | pct | 250 | - **撥備覆蓋率**：銀行提前留出來防範壞賬的「儲備金」是不良貸款餘額的幾倍；監管底線為 120%–150%，優質銀行常維持在 250%  |
| L43 | `73.47%` | pct | 73.47 | > [!TLDR] 本章一句話：重慶農商行最核心的護城河不在放貸多激進，而是深耕重慶區縣吸收到 73.47% 的低成本縣域存款，把存款成本壓 |
| L43 | `47%` | pct | 47 | > [!TLDR] 本章一句話：重慶農商行最核心的護城河不在放貸多激進，而是深耕重慶區縣吸收到 73.47% 的低成本縣域存款，把存款成本壓 |
| L45 | `77.97%` | pct | 77.97 | **看銀行先看資金來源：誰能拿到最便宜、最穩定的錢，誰就在降息週期活得最好。** 截至 2026 年 9 月底，重慶農商行總資產達 **17 |
| L45 | `73.47%` | pct | 73.47 | **看銀行先看資金來源：誰能拿到最便宜、最穩定的錢，誰就在降息週期活得最好。** 截至 2026 年 9 月底，重慶農商行總資產達 **17 |
| L45 | `51.97%` | pct | 51.97 | **看銀行先看資金來源：誰能拿到最便宜、最穩定的錢，誰就在降息週期活得最好。** 截至 2026 年 9 月底，重慶農商行總資產達 **17 |
| L52 | `58.13%` | pct | 58.13 | \| 客戶貸款總額（含對公／零售／貼現） \| 7,142.73 \| 7,972.87 \| 8,447.46 \| **8,368.60 |
| L53 | `40.40%` | pct | 40.4 | \| 金融投資總額（以政府及準政府債為主） \| 6,280.03 \| 6,436.29 \| 7,370.15 \| **7,175.7 |
| L54 | `73.47%` | pct | 73.47 | \| 客戶存款總額 \| 9,419.46 \| 10,287.28 \| 10,890.55 \| **10,732.79** \| 縣域 |
| L54 | `71.13%` | pct | 71.13 | \| 客戶存款總額 \| 9,419.46 \| 10,287.28 \| 10,890.55 \| **10,732.79** \| 縣域 |
| L55 | `1.73%` | pct | 1.73 | \| 平均存款付息率（年化） \| 1.73% \| 1.45% \| **1.24%** \| 本期未披露 \| 18 個月連降 49 基 |
| L56 | `26.13%` | pct | 26.13 | \| 活期存款佔客戶存款比重 \| 26.13% \| 25.29% \| **23.27%** \| 本期未披露 \| 儲蓄定期化趨勢仍在 |
| L56 | `25.29%` | pct | 25.29 | \| 活期存款佔客戶存款比重 \| 26.13% \| 25.29% \| **23.27%** \| 本期未披露 \| 儲蓄定期化趨勢仍在 |
| L56 | `23.27%` | pct | 23.27 | \| 活期存款佔客戶存款比重 \| 26.13% \| 25.29% \| **23.27%** \| 本期未披露 \| 儲蓄定期化趨勢仍在 |
| L62 | `4,404.38 億元` | amount_yi | 4404.38 | **但必須看清資產端的一體兩面**：手握龐大縣域存款卻沒有足夠多優質零售借貸需求時，銀行截至 2026 年 9 月底把 **40.40% 的 |
| L62 | `2,219.11 億元` | amount_yi | 2219.11 | **但必須看清資產端的一體兩面**：手握龐大縣域存款卻沒有足夠多優質零售借貸需求時，銀行截至 2026 年 9 月底把 **40.40% 的 |
| L62 | `40.40%` | pct | 40.4 | **但必須看清資產端的一體兩面**：手握龐大縣域存款卻沒有足夠多優質零售借貸需求時，銀行截至 2026 年 9 月底把 **40.40% 的 |
| L62 | `26.27%` | pct | 26.27 | **但必須看清資產端的一體兩面**：手握龐大縣域存款卻沒有足夠多優質零售借貸需求時，銀行截至 2026 年 9 月底把 **40.40% 的 |
| L66 | `+12.95%` | pct | 12.95 | > [!TLDR] 本章一句話：好消息是 2026 首九個月營收大增 8.44%、利息淨收入重挑大樑（+12.95%），擺脫過度依賴賣債賺錢 |
| L66 | `15.23%` | pct | 15.23 | > [!TLDR] 本章一句話：好消息是 2026 首九個月營收大增 8.44%、利息淨收入重挑大樑（+12.95%），擺脫過度依賴賣債賺錢 |
| L68 | `25.66%` | pct | 25.66 | **先看總賬：走出 2022–2023 年營收連降谷底，主業重新接棒。** 2026 年首九個月，重慶農商行錄得營業收入 **234.85  |
| L75 | `10.13%` | pct | 10.13 | \| 交易與處置金融資產收益佔營收比 \| 13.42% \| 10.13% \| 9.23% \| **9.23%** \| — \| f |
| L79 | `8.02%` | pct | 8.02 | \| 實際所得稅率（ETR） \| 8.02% \| 9.41% \| 15.64% \| **15.23%** \| — \| foren |
| L79 | `15.64%` | pct | 15.64 | \| 實際所得稅率（ETR） \| 8.02% \| 9.41% \| 15.64% \| **15.23%** \| — \| foren |
| L79 | `15.23%` | pct | 15.23 | \| 實際所得稅率（ETR） \| 8.02% \| 9.41% \| 15.64% \| **15.23%** \| — \| foren |
| L83 | `12.95%` | pct | 12.95 | **一個好消息：債市浮盈依賴大幅收斂，盈利回歸利息本業。** 2024 年債市大牛市時，交易與處置金融資產收益一度佔到營收的 **13.42 |
| L83 | `85.85%` | pct | 85.85 | **一個好消息：債市浮盈依賴大幅收斂，盈利回歸利息本業。** 2024 年債市大牛市時，交易與處置金融資產收益一度佔到營收的 **13.42 |
| L86 | `11.26 億元` | amount_yi | 11.26 | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68%** 下調至 ** |
| L86 | `3.46 億元` | amount_yi | 3.46 | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68%** 下調至 ** |
| L86 | `45.13 億元` | amount_yi | 45.13 | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68%** 下調至 ** |
| L86 | `2.20%` | pct | 2.2 | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68%** 下調至 ** |
| L86 | `2.26 倍` | multiple | 2.26 | 1. **輕度「釋放撥備反哺利潤」跡象**：2026 年上半年，銀行把正常類（第一階段）貸款的撥備覆蓋率由 **2.68%** 下調至 ** |
| L87 | `18.25%` | pct | 18.25 | 2. **免稅盾縮水推高實際稅率**：過往重慶農商行因重倉免徵所得稅的國債與地方政府債，實際稅率長期壓在 8%–9.4%；但 2026 上半 |
| L87 | `15.64%` | pct | 15.64 | 2. **免稅盾縮水推高實際稅率**：過往重慶農商行因重倉免徵所得稅的國債與地方政府債，實際稅率長期壓在 8%–9.4%；但 2026 上半 |
| L87 | `15.23%` | pct | 15.23 | 2. **免稅盾縮水推高實際稅率**：過往重慶農商行因重倉免徵所得稅的國債與地方政府債，實際稅率長期壓在 8%–9.4%；但 2026 上半 |
| L92 | `72.35%` | pct | 72.35 | > [!TLDR] 本章一句話：表面不良率（1.05%）、逾期認定（偏離度 72.35%）與撥備厚墊（353.00%）仍是區域銀行資優生，幾 |
| L92 | `353.00%` | pct | 353 | > [!TLDR] 本章一句話：表面不良率（1.05%）、逾期認定（偏離度 72.35%）與撥備厚墊（353.00%）仍是區域銀行資優生，幾 |
| L92 | `3.31%` | pct | 3.31 | > [!TLDR] 本章一句話：表面不良率（1.05%）、逾期認定（偏離度 72.35%）與撥備厚墊（353.00%）仍是區域銀行資優生，幾 |
| L92 | `36.68%` | pct | 36.68 | > [!TLDR] 本章一句話：表面不良率（1.05%）、逾期認定（偏離度 72.35%）與撥備厚墊（353.00%）仍是區域銀行資優生，幾 |
| L94 | `1.11%` | pct | 1.11 | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.84 億元**（較年中 |
| L94 | `72.35%` | pct | 72.35 | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.84 億元**（較年中 |
| L94 | `353.00%` | pct | 353 | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.84 億元**（較年中 |
| L94 | `3.74%` | pct | 3.74 | **先給定心丸：對公防線硬、認定嚴、撥備厚。** 截至 2026 年 9 月底，重慶農商行合併不良貸款餘額 **87.84 億元**（較年中 |
| L98 | `1.08%` | pct | 1.08 | \| 合併不良貸款率 \| 1.18% \| 1.08% \| 1.05% \| **1.05%** \| 綠｜五年連降，優於多數同業 \| |
| L99 | `2.23%` | pct | 2.23 | \| 對公貸款不良率 vs 零售貸款不良率 \| 1.04% / 1.60% \| 0.55% / 2.07% \| **0.54% / 2 |
| L100 | `2.61%` | pct | 2.61 | \| 消費貸及信用卡（其他零售）不良率 \| — \| 2.61% \| **3.31%** \| 本期未披露 \| 紅｜餘額縮減 15.1 |
| L100 | `3.31%` | pct | 3.31 | \| 消費貸及信用卡（其他零售）不良率 \| — \| 2.61% \| **3.31%** \| 本期未披露 \| 紅｜餘額縮減 15.1 |
| L100 | `15.19%` | pct | 15.19 | \| 消費貸及信用卡（其他零售）不良率 \| — \| 2.61% \| **3.31%** \| 本期未披露 \| 紅｜餘額縮減 15.1 |
| L101 | `76.73%` | pct | 76.73 | \| 逾期 90 天以上／不良偏離度 \| 76.73% \| 67.17% \| **72.35%** \| 本期未披露 \| 綠｜遠低於 |
| L101 | `67.17%` | pct | 67.17 | \| 逾期 90 天以上／不良偏離度 \| 76.73% \| 67.17% \| **72.35%** \| 本期未披露 \| 綠｜遠低於 |
| L101 | `72.35%` | pct | 72.35 | \| 逾期 90 天以上／不良偏離度 \| 76.73% \| 67.17% \| **72.35%** \| 本期未披露 \| 綠｜遠低於 |
| L102 | `31.39%` | pct | 31.39 | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| **1.40% / 3 |
| L102 | `19.73%` | pct | 19.73 | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| **1.40% / 3 |
| L102 | `36.68%` | pct | 36.68 | \| 關注類貸款佔比／關注類向下遷徙率 \| 1.46% / 31.39% \| 1.42% / 19.73% \| **1.40% / 3 |
| L103 | `+23.83%` | pct | 23.83 | \| 已重組貸款餘額（億元）／佔總貸款 \| — \| 35.09（0.44%） \| **43.45（0.51%）** \| 本期未披露  |
| L104 | `363.44%` | pct | 363.44 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L104 | `4.28%` | pct | 4.28 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L104 | `367.26%` | pct | 367.26 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L104 | `357.47%` | pct | 357.47 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L104 | `3.74%` | pct | 3.74 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L104 | `353.00%` | pct | 353 | \| 撥備覆蓋率／撥貸比 \| 363.44% / 4.28% \| 367.26% / 3.96% \| 357.47% / **3.74 |
| L111 | `805.25 億元` | amount_yi | 805.25 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `46.55 億元` | amount_yi | 46.55 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `2.23%` | pct | 2.23 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `15.19%` | pct | 15.19 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `19.73%` | pct | 19.73 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `36.68%` | pct | 36.68 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `30.61%` | pct | 30.61 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `23.83%` | pct | 23.83 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `42.95%` | pct | 42.95 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L111 | `52.65%` | pct | 52.65 | - **暗湧一：零售消費貸與先行指標同步轉弱**。**客觀現象**：2026 上半年，零售不良率攀升至 **2.23%**，其中消費貸與信用 |
| L112 | `384.77 億元` | amount_yi | 384.77 | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62%）**集中於交通運 |
| L112 | `2,219.11 億元` | amount_yi | 2219.11 | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62%）**集中於交通運 |
| L112 | `93.62%` | pct | 93.62 | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62%）**集中於交通運 |
| L112 | `26.27%` | pct | 26.27 | - **暗湧二：重慶廣義政信高集中度**。對公前十大單一借款人合計 384.77 億元，其中 **9 席（佔 93.62%）**集中於交通運 |
| L116 | `440.93%` | pct | 440.93 | > [!TLDR] 本章一句話：靜態看，12.53% 核心本錢與 440.93% 流動性覆蓋率冠絕西南同業，短期絕無配股抽水之虞；動態看，+ |
| L118 | `12.72%` | pct | 12.72 | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（CET1）達 12.5 |
| L118 | `13.92%` | pct | 13.92 | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（CET1）達 12.5 |
| L118 | `8.65%` | pct | 8.65 | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（CET1）達 12.5 |
| L118 | `10.21%` | pct | 10.21 | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（CET1）達 12.5 |
| L118 | `9.61%` | pct | 9.61 | **銀行的「應急本錢」有多厚？靜態純度極高。** 截至 2026 年 9 月底，重慶農商行集團**核心一級資本充足率（CET1）達 12.5 |
| L120 | `440.93%` | pct | 440.93 | 套用銀行業資本質量記分卡（模組 8A）檢驗，它的本錢「水分極少」：第一，商譽僅 **4.40 億元**（僅佔核心一級資本淨額 **0.30% |
| L120 | `119.84%` | pct | 119.84 | 套用銀行業資本質量記分卡（模組 8A）檢驗，它的本錢「水分極少」：第一，商譽僅 **4.40 億元**（僅佔核心一級資本淨額 **0.30% |
| L120 | `8.01%` | pct | 8.01 | 套用銀行業資本質量記分卡（模組 8A）檢驗，它的本錢「水分極少」：第一，商譽僅 **4.40 億元**（僅佔核心一級資本淨額 **0.30% |
| L120 | `4.4 倍` | multiple | 4.4 | 套用銀行業資本質量記分卡（模組 8A）檢驗，它的本錢「水分極少」：第一，商譽僅 **4.40 億元**（僅佔核心一級資本淨額 **0.30% |
| L124 | `14.24%` | pct | 14.24 | \| 集團核心一級資本充足率（CET1） \| 14.24% \| 12.67% \| 12.33% \| **12.53%** \| 底線 |
| L124 | `12.67%` | pct | 12.67 | \| 集團核心一級資本充足率（CET1） \| 14.24% \| 12.67% \| 12.33% \| **12.53%** \| 底線 |
| L125 | `14.93%` | pct | 14.93 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `16.12%` | pct | 16.12 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `13.27%` | pct | 13.27 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `14.46%` | pct | 14.46 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `12.87%` | pct | 12.87 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `14.07%` | pct | 14.07 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `12.72%` | pct | 12.72 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L125 | `13.92%` | pct | 13.92 | \| 集團一級／總資本充足率 \| 14.93% / 16.12% \| 13.27% / 14.46% \| 12.87% / 14.07 |
| L127 | `10.77%` | pct | 10.77 | \| 遞延所得稅資產（DTA）／CET1 淨額 \| — \| 10.77% \| 9.91% \| **9.42%** \| 仍佔近一成， |
| L134 | `-41.99 億元` | amount_yi | -41.99 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `-82.20 億元` | amount_yi | -82.2 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `-123.21 億元` | amount_yi | -123.21 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `30.05%` | pct | 30.05 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `6.40%` | pct | 6.4 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `7.65%` | pct | 7.65 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L134 | `+16.53%` | pct | 16.53 | **但本報告法證深挖發現一項市場普遍低估的動態風險：債券久期敏感度翻近三倍。** 由於金融投資佔總資產逾四成（其中以公允價值變動計入其他綜合 |
| L140 | `24.50 億元` | amount_yi | 24.5 | **先解除「2.02% 股息率」的數據窗口誤會。** 公開行情腳本（`market_quotes.json`）顯示近 12 個月股息率僅 * |
| L140 | `30%` | pct | 30 | **先解除「2.02% 股息率」的數據窗口誤會。** 公開行情腳本（`market_quotes.json`）顯示近 12 個月股息率僅 * |
| L145 | `30.05%` | pct | 30.05 | \| 現金分紅率（佔歸母淨利） \| 30.05% \| 30.05% \| 30.05% \| **30.00%** \| 政策高度穩定， |
| L145 | `30.05%` | pct | 30.05 | \| 現金分紅率（佔歸母淨利） \| 30.05% \| 30.05% \| 30.05% \| **30.00%** \| 政策高度穩定， |
| L145 | `30.05%` | pct | 30.05 | \| 現金分紅率（佔歸母淨利） \| 30.05% \| 30.05% \| 30.05% \| **30.00%** \| 政策高度穩定， |
| L145 | `30.00%` | pct | 30 | \| 現金分紅率（佔歸母淨利） \| 30.05% \| 30.05% \| 30.05% \| **30.00%** \| 政策高度穩定， |
| L146 | `87.38%` | pct | 87.38 | \| 母銀行單體淨利潤（億元人民幣） \| — \| 105.00 \| **108.53** \| — \| 佔合併淨利 87.38%，覆 |
| L147 | `15.17 倍` | multiple | 15.17 | \| 母銀行保留盈利（未分配利潤，億元） \| — \| — \| **540.12** \| — \| 足夠覆蓋全年普通股派息 **15. |
| L153 | `93.45%` | pct | 93.45 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `87.38%` | pct | 87.38 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `17.27%` | pct | 17.27 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `8.70%` | pct | 8.7 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `30%` | pct | 30 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `8.15 倍` | multiple | 8.15 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L153 | `10.77 倍` | multiple | 10.77 | **母子公司雙表穿透：派息靠母行自給自足，無須子公司輸血。** 依張氏「母子公司對比」框架拆解，母銀行（單體）佔集團總資產 **93.45% |
| L163 | `353.00%` | pct | 353 | \| **重慶農商行（03618.HK）** \| **0.450x** \| **5.51x** \| **4.57x** \| **1. |
| L164 | `1.11%` | pct | 1.11 | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46% \| 1.11% \ |
| L164 | `249.48%` | pct | 249.48 | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46% \| 1.11% \ |
| L164 | `8.65%` | pct | 8.65 | \| 重慶銀行（01963.HK，同城對手） \| 0.404x \| 5.47x \| 5.10x \| 1.46% \| 1.11% \ |
| L165 | `277.02%` | pct | 277.02 | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \| 0.98% \| |
| L165 | `+44.58%` | pct | 44.58 | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \| 0.98% \| |
| L165 | `3.68x` | multiple | 3.68 | \| 徽商銀行（03698.HK，區域行） \| 0.357x \| 3.68x \| 3.25x \| 1.51% \| 0.98% \| |
| L166 | `204.74%` | pct | 204.74 | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60% \| 0.99% \ |
| L166 | `10.21%` | pct | 10.21 | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60% \| 0.99% \ |
| L166 | `+3.49%` | pct | 3.49 | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60% \| 0.99% \ |
| L166 | `6.33x` | multiple | 6.33 | \| 郵儲銀行（01658.HK，縣域對標） \| 0.522x \| 6.77x \| 6.33x \| 1.60% \| 0.99% \ |
| L167 | `233.21%` | pct | 233.21 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L167 | `14.39%` | pct | 14.39 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L167 | `+36.35%` | pct | 36.35 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L167 | `0.629x` | multiple | 0.629 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L167 | `6.88x` | multiple | 6.88 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L167 | `6.24x` | multiple | 6.24 | \| 建設銀行（00939.HK，國有大行） \| 0.629x \| 6.88x \| 6.24x \| 1.36% \| 1.29% \ |
| L168 | `1.08%` | pct | 1.08 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L168 | `161.85%` | pct | 161.85 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L168 | `9.61%` | pct | 9.61 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L168 | `-21.43%` | pct | -21.43 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L168 | `0.178x` | multiple | 0.178 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L168 | `9.31x` | multiple | 9.31 | \| 廣州農商行（01551.HK，農商行） \| 0.178x \| 9.31x \| — \| 未取得（2025 全年 1.08%） \ |
| L176 | `0.88 倍` | multiple | 0.88 | 1. **經濟利潤估值錨檢驗**：按銀行業股權成本 k ＝ 10.5% 與 2026 首九個月年化 ROAE **10.94%**（Yaho |
| L177 | `90%` | pct | 90 | 2. **相對估值呈現「盈便宜、賬不便宜」**：與同業比，重慶農商行的預測市盈率 **4.57 倍**（折價 -19.40%，第 25 百分 |
| L177 | `0.565 倍` | multiple | 0.565 | 2. **相對估值呈現「盈便宜、賬不便宜」**：與同業比，重慶農商行的預測市盈率 **4.57 倍**（折價 -19.40%，第 25 百分 |
| L178 | `0.56 倍` | multiple | 0.56 | 3. **三檔情景賠率測算（`report_metrics.json`）**：以每股淨資產 14.92 港元為錨，**熊市情景（0.35 倍 |
| L186 | `109.43 億元` | amount_yi | 109.43 | - **機理與影響**：600 萬罰款僅佔 2025 年淨利 **0.05%**，直接財務衝擊微乎其微；但原行長空缺數月（直至 10 月 2 |
| L186 | `15.70%` | pct | 15.7 | - **機理與影響**：600 萬罰款僅佔 2025 年淨利 **0.05%**，直接財務衝擊微乎其微；但原行長空缺數月（直至 10 月 2 |
| L190 | `12.72%` | pct | 12.72 | - **現象與機理**：8 月 24 日全額行使贖回權清償 2021 年發行的 40 億元無固定期限資本債券（票面利率 4.00%），每年直 |
| L193 | `23.99 億元` | amount_yi | 23.99 | 3. **【中性偏正｜歷史出清】18 個月內徹底核銷遺留第三階段信託計劃 23.99 億元** |
| L194 | `14.00 億元` | amount_yi | 14 | - **現象與機理**：2025 全年核銷 14.00 億元、2026 上半年再核銷 9.99 億元，把歷史遺留的攤餘成本（AC）第三階段不 |
| L194 | `10.95 億元` | amount_yi | 10.95 | - **現象與機理**：2025 全年核銷 14.00 億元、2026 上半年再核銷 9.99 億元，把歷史遺留的攤餘成本（AC）第三階段不 |
| L195 | `2.26 倍` | multiple | 2.26 | - **對股東意義**：雖然推高了上半年「核銷轉出 ÷ 減值計提＝2.26 倍」的表觀比例，但屬於動用既有厚撥備徹底卸下歷史非標包袱，降低未 |
| L197 | `1.11%` | pct | 1.11 | 4. **【籌碼壓力｜股東變動】復星國際年內減持至 1.11%、民企股東財信股權全額凍結** |
| L198 | `2.15 億股` | shares_yi | 2.15 | - **現象與影響**：復星國際 2026 年內累計減持約 **2.15 億股 H 股**（套現近 14 億港元），12 月 14 日後持股 |
| L198 | `1.125 億股` | shares_yi | 1.125 | - **現象與影響**：復星國際 2026 年內累計減持約 **2.15 億股 H 股**（套現近 14 億港元），12 月 14 日後持股 |
| L198 | `1.11%` | pct | 1.11 | - **現象與影響**：復星國際 2026 年內累計減持約 **2.15 億股 H 股**（套現近 14 億港元），12 月 14 日後持股 |
| L208 | `73.47%` | pct | 73.47 | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先同業的淨息差、12. |
| L208 | `353.00%` | pct | 353 | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先同業的淨息差、12. |
| L208 | `72.35%` | pct | 72.35 | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先同業的淨息差、12. |
| L208 | `15.17 倍` | multiple | 15.17 | - **為何不「減持／沽出」**：重慶農商行坐擁 73.47% 縣域儲蓄底盤、1.24% 超低存款成本、1.63% 領先同業的淨息差、12. |
| L209 | `-123.21 億元` | amount_yi | -123.21 | - **為何暫不「買入／強力買入」**：現價 6.72 港元（0.45 倍市賬率，處五家同業第 60 百分位）已反映近一年 +11.81%  |
| L209 | `36.68%` | pct | 36.68 | - **為何暫不「買入／強力買入」**：現價 6.72 港元（0.45 倍市賬率，處五家同業第 60 百分位）已反映近一年 +11.81%  |
| L217 | `36.68%` | pct | 36.68 | \| **關注類遷徙率與重組貸款** \| 遷徙率 36.68%／重組貸 0.51%（43.45 億） \| 2026 年報遷徙率維持 >3 |
| L217 | `85%` | pct | 85 | \| **關注類遷徙率與重組貸款** \| 遷徙率 36.68%／重組貸 0.51%（43.45 億） \| 2026 年報遷徙率維持 >3 |
| L218 | `353.00%` | pct | 353 | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% 或撥貸比跌破 3. |
| L218 | `3.74%` | pct | 3.74 | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% 或撥貸比跌破 3. |
| L218 | `330%` | pct | 330 | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% 或撥貸比跌破 3. |
| L218 | `3.50%` | pct | 3.5 | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% 或撥貸比跌破 3. |
| L218 | `2.20%` | pct | 2.2 | \| **撥備防線與反哺依賴度** \| 撥備覆蓋率 353.00%／撥貸比 3.74% \| 撥備覆蓋率跌破 330% 或撥貸比跌破 3. |
| L219 | `-123.21 億` | amount_yi | -123.21 | \| **核心本錢與債市利率衝擊** \| 集團 CET1 12.53%（母行 11.87%）／OCI 敏感度 -123.21 億 \| 集 |
| L220 | `15.23%` | pct | 15.23 | \| **息差、稅率與盈利彈性** \| NIM 1.63%／ETR 15.23%／單季淨利 +12.39% \| NIM 回落至 <1.5 |
| L231 | `73.47%` | pct | 73.47 | \| 1. 生息資產與負債格局 \| 20 \| **16** \| 80% \| 縣域存款佔比 73.47%、存款付息率降至 1.24%（ |
| L231 | `23.27%` | pct | 23.27 | \| 1. 生息資產與負債格局 \| 20 \| **16** \| 80% \| 縣域存款佔比 73.47%、存款付息率降至 1.24%（ |
| L231 | `40.40%` | pct | 40.4 | \| 1. 生息資產與負債格局 \| 20 \| **16** \| 80% \| 縣域存款佔比 73.47%、存款付息率降至 1.24%（ |
| L232 | `72.35%` | pct | 72.35 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L232 | `2.23%` | pct | 2.23 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L232 | `3.31%` | pct | 3.31 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L232 | `36.68%` | pct | 36.68 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L232 | `52.65%` | pct | 52.65 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L232 | `26.27%` | pct | 26.27 | \| 2. 信貸資產質量五維 \| 25 \| **16** \| 64% \| 不良率 1.05%、偏離度 72.35%、房地產 0.86 |
| L233 | `23.99 億` | amount_yi | 23.99 | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3.74%、遺留信託  |
| L233 | `11.26 億` | amount_yi | 11.26 | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3.74%、遺留信託  |
| L233 | `353.00%` | pct | 353 | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3.74%、遺留信託  |
| L233 | `3.74%` | pct | 3.74 | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3.74%、遺留信託  |
| L233 | `2.26 倍` | multiple | 2.26 | \| 3. 撥備厚實度與排雷 \| 20 \| **14** \| 70% \| 撥備覆蓋率 353.00%、撥貸比 3.74%、遺留信託  |
| L234 | `+12.95%` | pct | 12.95 | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII +12.95%、NIM |
| L234 | `25.66%` | pct | 25.66 | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII +12.95%、NIM |
| L234 | `15.23%` | pct | 15.23 | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII +12.95%、NIM |
| L234 | `15.64%` | pct | 15.64 | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII +12.95%、NIM |
| L234 | `-12.14%` | pct | -12.14 | \| 4. 盈利結構與 NIM 質量 \| 15 \| **11** \| 73% \| 2026 首九個月 NII +12.95%、NIM |
| L235 | `-123.21 億` | amount_yi | -123.21 | \| 5. 資本質量、8A 與治理 \| 20 \| **13** \| 65% \| CET1 12.53%、商譽僅 0.30% CET1 |
| L235 | `440.93%` | pct | 440.93 | \| 5. 資本質量、8A 與治理 \| 20 \| **13** \| 65% \| CET1 12.53%、商譽僅 0.30% CET1 |
| L242 | `30%` | pct | 30 | - **已啟用**：`8A 銀行資本質量記分卡與三紅旗`（命中紅旗 #2 核銷高於計提黃旗）；`8D 聯營還原`（小米消金 30% 表外資產 |
| L242 | `10.77x` | multiple | 10.77 | - **已啟用**：`8A 銀行資本質量記分卡與三紅旗`（命中紅旗 #2 核銷高於計提黃旗）；`8D 聯營還原`（小米消金 30% 表外資產 |
| L244 | `-123.21 億元` | amount_yi | -123.21 | - **應計分型（§8.4）**：FVOCI 投資重估儲備 48.36 億元屬「可變現但受利率週期逆轉的增值型應計」，須對照 +100bp  |
| L249 | `330%` | pct | 330 | \| **熊市情景** \| 0.35x \| **HK$5.22** \| -22.3% \| 7.49% \| 關注遷徙率續升、撥備跌破 |
| L251 | `0.56x` | multiple | 0.56 | \| **牛市情景** \| 0.56x \| **HK$8.36** \| +24.3% \| 4.68% \| 消費貸不良見頂、化債風險 |
| L251 | `0.565x` | multiple | 0.565 | \| **牛市情景** \| 0.56x \| **HK$8.36** \| +24.3% \| 4.68% \| 消費貸不良見頂、化債風險 |
| L0 | `fig1:淨息差（%）[0]=2.17` | pct | 2.17 | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig1:淨息差（%）[2]=1.73` | pct | 1.73 | charts_v1.json fig1 (淨息差（%）) |
| L0 | `fig3:不良貸款率（%）[4]=1.08` | pct | 1.08 | charts_v1.json fig3 (不良貸款率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[0]=340.25` | pct | 340.25 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[1]=357.74` | pct | 357.74 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[2]=366.7` | pct | 366.7 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[3]=363.44` | pct | 363.44 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[4]=367.26` | pct | 367.26 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[5]=357.47` | pct | 357.47 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig3:撥備覆蓋率（%）[6]=353.0` | pct | 353 | charts_v1.json fig3 (撥備覆蓋率（%）) |
| L0 | `fig4:核心一級資本比率（%）[1]=13.1` | pct | 13.1 | charts_v1.json fig4 (核心一級資本比率（%）) |
| L0 | `fig4:核心一級資本比率（%）[3]=14.24` | pct | 14.24 | charts_v1.json fig4 (核心一級資本比率（%）) |
| L0 | `fig4:核心一級資本比率（%）[4]=12.67` | pct | 12.67 | charts_v1.json fig4 (核心一級資本比率（%）) |
