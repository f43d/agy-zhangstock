# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/01810/report_v1.md` |
| 對照底稿 | `workspace/01810/verified_metrics.json`, `workspace/01810/report_metrics.json`, `workspace/01810/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 812 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 441 |
| `ROUNDED_MATCH`（報告取整吻合） | 187 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 24 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 160 |
| JSON 自動命中率 | 77.3% (628/812) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L61 | `12.04 億` | amount_yi | 12.04 | 12.0900 | 0.0500 | `report_metrics::segments.2025Q3_standalone.other_aiot.rev_k` | - **物聯網平台黏性持續加深**：截至 2026 年 9 月底，平台已連接物聯網設備（不含手機與平板）達 **12.0 |
| L61 | `+18.7%` | pct | 18.7 | 18.6200 | 0.0800 | `report_metrics::forensic_extras.module_8i_sbc_forensic.2025FY.sbc_share_of_pure_core_pct` | - **物聯網平台黏性持續加深**：截至 2026 年 9 月底，平台已連接物聯網設備（不含手機與平板）達 **12.0 |
| L95 | `4.0%` | pct | 4 | -4.0700 | 0.0700 | `report_metrics::segment_deltas.2026Q3_vs_2026Q2_qoq.ev_ai.rev_chg_pct` | - **下期驗證**：追蹤純經營核心利潤率能否由第三季 **1.99%** 回升至 **4.0%** 以上，以及非國際準 |
| L130 | `45.4 億` | amount_yi | 45.4 | 45.4820 | 0.0820 | `raw_extracted::periods[2024FY].income_statement.income_tax` | - **機理**：拆解 2026 上半年 341.7 億元明細，前四大項分別為可抵扣增值稅進項 **112.8 億（32 |
| L144 | `119.7 億元` | amount_yi | 119.7 | 119.6335 | 0.0665 | `raw_extracted::periods[2025FY].notes.ar_ageing_gross_k.3m_within` | 3. **第三類・撥備與遞延負債（約 175 億元）**：涵蓋產品質保準備 **119.7 億元** 與遞延稅項負債 * |
| L163 | `1.76%` | pct | 1.76 | 1.7400 | 0.0200 | `verified_metrics::periods_verified[2025H1].ratios.other_income_share_of_op_pct` | - **正反兩解**：正面看，34.6 億元僅佔集團淨資產 **1.27%**、佔現金儲備 **1.76%**，即便極端 |
| L201 | `5.41 億股` | shares_yi | 5.41 | 5.3599 | 0.0501 | `report_metrics::forensic_extras.module_8i_sbc_overhang.cancelled_b_shares_2026_to_nov19_m` | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026  |
| L209 | `2.04 倍` | multiple | 2.04 | 2.0120 | 0.0280 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.ptbv_actual_x` | \| **市賬率（P/B）／有形市賬率（P/TBV）** \| **2.00 倍 / 2.01 倍** \| **2.0 |
| L210 | `0.91 倍` | multiple | 0.91 | 0.9600 | 0.0500 | `verified_metrics::periods_verified[2025Q3].ratios.net_profit_cash_content_x` | \| 企業價值（EV）／營收（廣義非受限現金口徑） \| **0.91 倍** \| — \| EV **3,940.7 |
| L211 | `52.89 倍` | multiple | 52.89 | 52.8200 | 0.0700 | `report_metrics::report_summary_metrics.pe_core_pretax_diluted_x` | \| 企業價值（EV）／稅前純經營核心利潤 \| **37.45 倍** \| — \| 若改採狹義現金口徑（EV 5, |
| L215 | `0.92 倍` | multiple | 0.92 | 0.9600 | 0.0400 | `verified_metrics::periods_verified[2025Q3].ratios.net_profit_cash_content_x` | **經濟利潤估值錨檢驗**：2026 第三季近 12 個月小米平均有形股本回報率（ROTE，採僅扣商譽口徑；剔除全部無形 |
| L215 | `1.84 倍` | multiple | 1.84 | 1.7600 | 0.0800 | `verified_metrics::periods_verified[2025FY].ratios.unrestricted_cash_to_st_debt_x` | **經濟利潤估值錨檢驗**：2026 第三季近 12 個月小米平均有形股本回報率（ROTE，採僅扣商譽口徑；剔除全部無形 |
| L222 | `US$342.01` | amount_unit | 342.01 | 341.9900 | 0.0200 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2026H1.cat1_borrowings_ex_cb_yi` | \| 蘋果（AAPL.US） \| 全球消費電子軟硬生態 \| US$342.01 \| 49,702.0 \| 37. |
| L240 | `37.9 億港元` | amount_yi | 37.9 | 37.8497 | 0.0503 | `raw_extracted::periods[2025FY].notes.india_restricted_cash_k` | > [!TLDR] 本章一句話：2026 年最後兩個月，小米同時上演「汽車交付重破五萬、小米 18 強硬提價、創紀錄回購 |
| L257 | `37.9 億港元` | amount_yi | 37.9 | 37.8497 | 0.0503 | `raw_extracted::periods[2025FY].notes.india_restricted_cash_k` | 4. **創紀錄 135.7 億港元回購 vs 副董事長林斌 12 月配售套現 37.9 億港元（治理檢視）** |
| L258 | `37.9 億港元` | amount_yi | 37.9 | 37.8497 | 0.0503 | `raw_extracted::periods[2025FY].notes.india_restricted_cash_k` | - **現象**：2026 年截至 12 月 11 日公司累計回購逾 **135.7 億港元**（執行進度達 200 億 |
| L293 | `188.55 億` | amount_yi | 188.55 | 188.6125 | 0.0625 | `report_metrics::income_quality.2026Q1_standalone.total_opex_k` | - **已啟用選配 A14（股份支付稀釋）**：**自動觸發命中**（科技／新經濟企業且 2026 首九個月股份支付開支 |
| L359 | `119.7 億` | amount_yi | 119.7 | 119.6335 | 0.0665 | `raw_extracted::periods[2025FY].notes.ar_ageing_gross_k.3m_within` | - **藍圖 §8 紀律逐條對照**：§8.1 經濟利潤錨已於第 7 章執行（ROTE 9.20% vs k 10%–1 |
| L0 | `fig6:年末／現價市賬率（倍）[0]=2.81` | pct | 2.81 | 2.7300 | 0.0800 | `report_metrics::income_quality.2025Q4_standalone.pure_operating_core_margin_pct` | charts_v1.json fig6 (年末／現價市賬率（倍）) |
| L0 | `fig6:年末／現價市賬率（倍）[1]=1.69` | pct | 1.69 | 1.6600 | 0.0300 | `report_metrics::forensic_extras.module_8h_ar_ageing_forensic.2026H1.ecl_rate_pct` | charts_v1.json fig6 (年末／現價市賬率（倍）) |
| L0 | `fig6:年末／現價市賬率（倍）[2]=2.16` | pct | 2.16 | 2.1900 | 0.0300 | `verified_metrics::periods_verified[2026H1].ratios.core_profit_margin_int_only_pct` | charts_v1.json fig6 (年末／現價市賬率（倍）) |
| L0 | `fig6:年末／現價市賬率（倍）[4]=3.4` | pct | 3.4 | 3.3400 | 0.0600 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.roce_accounting_core_pct` | charts_v1.json fig6 (年末／現價市賬率（倍）) |
| L0 | `fig6:每股價格／情景目標價（港元）[2]=31.08` | pct | 31.08 | 31.1400 | 0.0600 | `report_metrics::forensic_extras.module_8g_inventory_forensic.phone_aiot_inv_26q3_vs_25fy_pct` | charts_v1.json fig6 (每股價格／情景目標價（港元）) |
| L0 | `fig6:每股價格／情景目標價（港元）[4]=42.54` | pct | 42.54 | 42.5000 | 0.0400 | `report_metrics::segments.2026Q3_standalone.smartphone.rev_share_pct` | charts_v1.json fig6 (每股價格／情景目標價（港元）) |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L6 | `HK$24.70` | amount_unit | 24.7 | 24.7000 | 0.0000 | `report_metrics::market_valuation.quote_and_shares.close_price_hkd`（每股/單價） | EXACT_MATCH |
| L7 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L12 | `34.6 億元` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L12 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L13 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L19 | `37.0%` | pct | 37 | -36.9900 | 0.0100 | `report_metrics::market_valuation.quote_and_shares.ytd_pct` | EXACT_MATCH |
| L19 | `27.6%` | pct | 27.6 | 27.6000 | 0.0000 | `report_metrics::market_valuation.peers[1].nm_pct` | EXACT_MATCH |
| L19 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L19 | `8.0%` | pct | 8 | 8.0000 | 0.0000 | `report_metrics::segments.2025H1.internet.rev_share_pct` | EXACT_MATCH |
| L19 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L24 | `1,072.4 億` | amount_yi | 1072.4 | 1072.3953 | 0.0047 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.revenue` | EXACT_MATCH |
| L24 | `-7.36%` | pct | -7.36 | -7.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L24 | `-5.20%` | pct | -5.2 | -5.2000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L25 | `-48.54%` | pct | -48.54 | -48.5400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L25 | `2.33%` | pct | 2.33 | 2.3300 | 0.0000 | `report_metrics::income_quality.2026_9M.pure_operating_core_margin_pct` | EXACT_MATCH |
| L27 | `1,969.0 億` | amount_yi | 1969 | 1969.0000 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.mda_reported_cash_reserve_k`（千→億） | EXACT_MATCH |
| L28 | `2.13%` | pct | 2.13 | 2.1300 | 0.0000 | `report_metrics::report_summary_metrics.buyback_ytd_yield_pct` | EXACT_MATCH |
| L28 | `2.50%` | pct | 2.5 | 2.5000 | 0.0000 | `report_metrics::income_quality.2026H1.pure_operating_core_margin_pct` | EXACT_MATCH |
| L29 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L36 | `1.2 倍` | multiple | 1.2 | 1.2000 | 0.0000 | `report_metrics::forensic_extras.module_8d_fvtpl_propping.2026Q3_TTM.fv_to_pure_core_x` | EXACT_MATCH |
| L38 | `257.41 億股` | shares_yi | 257.41 | 257.4116 | 0.0016 | `report_metrics::market_valuation.quote_and_shares.hkex_total_basic_shares`（股→億股） | EXACT_MATCH |
| L43 | `9.3%` | pct | 9.3 | 9.2900 | 0.0100 | `report_metrics::segments.2026_9M.smartphone.gm_pct` | EXACT_MATCH |
| L43 | `8.9%` | pct | 8.9 | 8.9000 | 0.0000 | `report_metrics::segments.2026H1.internet.rev_share_pct` | EXACT_MATCH |
| L43 | `75.5%` | pct | 75.5 | 75.5100 | 0.0100 | `report_metrics::segments.2026Q3_TTM.phone_aiot.rev_share_pct` | EXACT_MATCH |
| L45 | `-7.36%` | pct | -7.36 | -7.3600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L45 | `-16.02%` | pct | -16.02 | -16.0200 | 0.0000 | `report_metrics::report_summary_metrics.gp_9m_yoy_pct` | EXACT_MATCH |
| L45 | `20.63%` | pct | 20.63 | 20.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.gross_margin_pct` | EXACT_MATCH |
| L45 | `62.02%` | pct | 62.02 | 62.0200 | 0.0000 | `report_metrics::segments.2026_9M.region.mainland_share_pct` | EXACT_MATCH |
| L45 | `37.98%` | pct | 37.98 | 37.9800 | 0.0000 | `report_metrics::segments.2026_9M.region.row_share_pct` | EXACT_MATCH |
| L49 | `1,319.7（表列億）` | amount_yi | 1319.7 | 1319.7065 | 0.0065 | `report_metrics::segments.2026_9M.smartphone.rev_k`（千→億） | EXACT_MATCH |
| L49 | `41.86%` | pct | 41.86 | 41.8600 | 0.0000 | `report_metrics::segments.2026_9M.smartphone.rev_share_pct` | EXACT_MATCH |
| L49 | `18.85%` | pct | 18.85 | 18.8500 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.smartphone` | EXACT_MATCH |
| L49 | `9.29%` | pct | 9.29 | 9.2900 | 0.0000 | `report_metrics::segments.2026_9M.smartphone.gm_pct` | EXACT_MATCH |
| L50 | `26.36%` | pct | 26.36 | 26.3600 | 0.0000 | `report_metrics::segments.2026_9M.iot.rev_share_pct` | EXACT_MATCH |
| L50 | `28.26%` | pct | 28.26 | 28.2600 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.iot` | EXACT_MATCH |
| L50 | `22.11%` | pct | 22.11 | 22.1100 | 0.0000 | `report_metrics::segments.2026_9M.iot.gm_pct` | EXACT_MATCH |
| L51 | `211.2（表列億）` | amount_yi | 211.2 | 211.2071 | 0.0071 | `report_metrics::segments.2026_9M.internet.gp_k`（千→億） | EXACT_MATCH |
| L51 | `8.87%` | pct | 8.87 | 8.8700 | 0.0000 | `report_metrics::segments.2026_9M.internet.rev_share_pct` | EXACT_MATCH |
| L51 | `32.48%` | pct | 32.48 | 32.4800 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.internet` | EXACT_MATCH |
| L51 | `75.53%` | pct | 75.53 | 75.5300 | 0.0000 | `report_metrics::segments.2026_9M.internet.gm_pct` | EXACT_MATCH |
| L52 | `133.7（表列億）` | amount_yi | 133.7 | 133.7091 | 0.0091 | `report_metrics::segments.2026_9M.ev_ai.gp_k`（千→億） | EXACT_MATCH |
| L52 | `21.77%` | pct | 21.77 | 21.7700 | 0.0000 | `report_metrics::segments.2026_9M.ev_ai.rev_share_pct` | EXACT_MATCH |
| L52 | `20.56%` | pct | 20.56 | 20.5600 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.ev_ai` | EXACT_MATCH |
| L52 | `19.48%` | pct | 19.48 | 19.4800 | 0.0000 | `report_metrics::segments.2026_9M.ev_ai.gm_pct` | EXACT_MATCH |
| L53 | `78.23%` | pct | 78.23 | 78.2300 | 0.0000 | `report_metrics::segments.2026_9M.phone_aiot.rev_share_pct` | EXACT_MATCH |
| L53 | `79.44%` | pct | 79.44 | 79.4400 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.phone_aiot` | EXACT_MATCH |
| L53 | `20.94%` | pct | 20.94 | 20.9400 | 0.0000 | `report_metrics::segments.2026_9M.phone_aiot.gm_pct` | EXACT_MATCH |
| L60 | `29.1%` | pct | 29.1 | -29.1000 | 0.0000 | `report_metrics::forensic_extras.unit_economics.smartphone_25q3_vs_26q3.shipments_yoy_pct` | EXACT_MATCH |
| L60 | `11.08%` | pct | 11.08 | 11.0800 | 0.0000 | `report_metrics::segments.2025Q3_standalone.smartphone.gm_pct` | EXACT_MATCH |
| L60 | `9.18%` | pct | 9.18 | 9.1800 | 0.0000 | `report_metrics::segments.2026Q3_standalone.smartphone.gm_pct` | EXACT_MATCH |
| L60 | `8.55%` | pct | 8.55 | 8.5500 | 0.0000 | `report_metrics::segments.2026Q2_standalone.smartphone.gm_pct` | EXACT_MATCH |
| L60 | `+0.63pp` | pct | 0.63 | 0.6200 | 0.0100 | `report_metrics::segments.2025Q1_standalone.other_aiot.rev_share_pct` | EXACT_MATCH |
| L60 | `+39.83%` | pct | 39.83 | 39.8300 | 0.0000 | `report_metrics::forensic_extras.unit_economics.smartphone_25q3_vs_26q3.asp_yoy_pct` | EXACT_MATCH |
| L60 | `+15.75%` | pct | 15.75 | 15.7500 | 0.0000 | `report_metrics::forensic_extras.unit_economics.smartphone_25q3_vs_26q3.gp_per_unit_yoy_pct` | EXACT_MATCH |
| L60 | `76.87%` | pct | 76.87 | 76.8700 | 0.0000 | `report_metrics::segments.2025Q3_standalone.internet.gm_pct` | EXACT_MATCH |
| L60 | `73.78%` | pct | 73.78 | 73.7800 | 0.0000 | `report_metrics::segments.2026Q3_standalone.internet.gm_pct` | EXACT_MATCH |
| L62 | `80.0 億元` | amount_yi | 80 | 80.0000 | 0.0000 | `report_metrics::ev_metrics.2026Q3_standalone.segment_opex_m`（百萬→億） | EXACT_MATCH |
| L62 | `91.0 億元` | amount_yi | 91 | -91.0000 | 0.0000 | `report_metrics::ev_metrics.2026_9M.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L62 | `57.0 億` | amount_yi | 57 | -57.0000 | 0.0000 | `report_metrics::ev_metrics.2026H1.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L62 | `34.0 億` | amount_yi | 34 | -34.0000 | 0.0000 | `report_metrics::ev_metrics.2026Q3_standalone.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L62 | `-10.50%` | pct | -10.5 | -10.5000 | 0.0000 | `report_metrics::forensic_extras.unit_economics.ev_25fy_vs_26q3.asp_26q3_vs_25fy_pct` | EXACT_MATCH |
| L62 | `24.29%` | pct | 24.29 | 24.2900 | 0.0000 | `report_metrics::segments.2025FY.ev_ai.gm_pct` | EXACT_MATCH |
| L62 | `19.48%` | pct | 19.48 | 19.4800 | 0.0000 | `report_metrics::segments.2026_9M.ev_ai.gm_pct` | EXACT_MATCH |
| L62 | `19.20%` | pct | 19.2 | 19.2000 | 0.0000 | `report_metrics::segments.2026Q3_standalone.ev_ai.gm_pct` | EXACT_MATCH |
| L66 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L74 | `+16.55%` | pct | 16.55 | 16.5500 | 0.0000 | `report_metrics::report_summary_metrics.rd_9m_yoy_pct` | EXACT_MATCH |
| L75 | `-71.37%` | pct | -71.37 | -71.3700 | 0.0000 | `report_metrics::report_summary_metrics.core_9m_yoy_pct` | EXACT_MATCH |
| L77 | `+78.53%` | pct | 78.53 | 78.5300 | 0.0000 | `report_metrics::forensic_extras.other_income_forensic.2026_9M_yoy_pct` | EXACT_MATCH |
| L78 | `-45.40%` | pct | -45.4 | -45.4000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | EXACT_MATCH |
| L80 | `-48.54%` | pct | -48.54 | -48.5400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L82 | `20.92%` | pct | 20.92 | 20.9200 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L82 | `5.88%` | pct | 5.88 | 5.8800 | 0.0000 | `report_metrics::income_quality.2024FY.pure_operating_core_margin_pct` | EXACT_MATCH |
| L82 | `22.26%` | pct | 22.26 | 22.2600 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L82 | `6.30%` | pct | 6.3 | 6.3000 | 0.0000 | `report_metrics::income_quality.2025FY.pure_operating_core_margin_pct` | EXACT_MATCH |
| L82 | `22.75%` | pct | 22.75 | 22.7500 | 0.0000 | `verified_metrics::periods_verified[2025Q3].ratios.gross_margin_pct` | EXACT_MATCH |
| L82 | `7.53%` | pct | 7.53 | 7.5300 | 0.0000 | `verified_metrics::ttm_verified[2026H1_TTM].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L82 | `20.63%` | pct | 20.63 | 20.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.gross_margin_pct` | EXACT_MATCH |
| L82 | `2.33%` | pct | 2.33 | 2.3300 | 0.0000 | `report_metrics::income_quality.2026_9M.pure_operating_core_margin_pct` | EXACT_MATCH |
| L82 | `20.68%` | pct | 20.68 | 20.6800 | 0.0000 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.gross_margin_pct` | EXACT_MATCH |
| L82 | `2.43%` | pct | 2.43 | 2.4300 | 0.0000 | `report_metrics::income_quality.2026Q3_TTM.pure_operating_core_margin_pct` | EXACT_MATCH |
| L82 | `5.20pp` | pct | 5.2 | -5.2000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L89 | `+16.55%` | pct | 16.55 | 16.5500 | 0.0000 | `report_metrics::report_summary_metrics.rd_9m_yoy_pct` | EXACT_MATCH |
| L89 | `7.25%` | pct | 7.25 | 7.2500 | 0.0000 | `report_metrics::income_quality.2025H1.sbc_share_of_opex_pct` | EXACT_MATCH |
| L89 | `8.70%` | pct | 8.7 | 8.7000 | 0.0000 | `report_metrics::income_quality.2026_9M.rd_ratio_pct` | EXACT_MATCH |
| L89 | `12.63%` | pct | 12.63 | 12.6300 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.pure_op_roce_pct` | EXACT_MATCH |
| L89 | `13.56%` | pct | 13.56 | 13.5600 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.rd_cap_restatement_3y.pure_op_roce_rd_adj_pct` | EXACT_MATCH |
| L92 | `31.7 億元` | amount_yi | 31.7 | 31.6962 | 0.0038 | `raw_extracted::periods[2025FY].notes.ap_ageing_k.6_12m`（原表×1000→億） | EXACT_MATCH |
| L92 | `32.22%` | pct | 32.22 | 32.2200 | 0.0000 | `report_metrics::income_quality.2026_9M.pure_core_share_of_op_pct` | EXACT_MATCH |
| L92 | `67.78%` | pct | 67.78 | 67.7800 | 0.0000 | `report_metrics::forensic_extras.module_8d_fvtpl_propping.2026_9M.non_core_share_of_op_pct` | EXACT_MATCH |
| L92 | `48.26%` | pct | 48.26 | 48.2600 | 0.0000 | `report_metrics::income_quality.2026_9M.fv_change_share_of_op_pct` | EXACT_MATCH |
| L92 | `55.92%` | pct | 55.92 | 55.9200 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.fv_change_share_of_op_pct` | EXACT_MATCH |
| L92 | `16.85%` | pct | 16.85 | 16.8500 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L93 | `774.7 億元` | amount_yi | 774.7 | 774.6970 | 0.0030 | `report_metrics::balance_sheet_restructure.2026Q3.strategic_investments_k`（千→億） | EXACT_MATCH |
| L93 | `94.72%` | pct | 94.72 | 94.7200 | 0.0000 | `report_metrics::forensic_extras.module_8d_fv_hierarchy.2026H1.l3_share_of_total_fv_pct` | EXACT_MATCH |
| L93 | `100.57%` | pct | 100.57 | 100.5700 | 0.0000 | `report_metrics::forensic_extras.module_8d_fv_hierarchy.2026H1.l3_unrealized_share_of_l3_fv_change_pct` | EXACT_MATCH |
| L93 | `97.02%` | pct | 97.02 | 97.0200 | 0.0000 | `report_metrics::forensic_extras.module_8f_fund_finance_impact.2026Q3_standalone.fund_non_ifrs_share_of_fin_cost_pct` | EXACT_MATCH |
| L93 | `91.51%` | pct | 91.51 | 91.5100 | 0.0000 | `report_metrics::forensic_extras.module_8f_fund_finance_impact.2026_9M.fund_non_ifrs_share_of_fin_cost_pct` | EXACT_MATCH |
| L94 | `14.67%` | pct | 14.67 | 14.6700 | 0.0000 | `report_metrics::forensic_extras.module_8d_ecosystem_portfolio_q3.q3_5pct_shock_vs_9m26_pbt_pct` | EXACT_MATCH |
| L95 | `32.4 億元` | amount_yi | 32.4 | 32.3916 | 0.0084 | `raw_extracted::periods[2026Q3].notes.sbc_expense_k`（原表×1000→億） | EXACT_MATCH |
| L95 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L100 | `145.7%` | pct | 145.7 | 145.6900 | 0.0100 | `report_metrics::forensic_extras.module_8g_inventory_forensic.raw_materials_26q3_vs_25fy_pct` | EXACT_MATCH |
| L103 | `2,496.8 億元` | amount_yi | 2496.8 | 2496.8022 | 0.0022 | `report_metrics::balance_sheet_restructure.2026Q3.pure_operating_assets_k`（千→億） | EXACT_MATCH |
| L103 | `774.7 億元` | amount_yi | 774.7 | 774.6970 | 0.0030 | `report_metrics::balance_sheet_restructure.2026Q3.strategic_investments_k`（千→億） | EXACT_MATCH |
| L103 | `46.76%` | pct | 46.76 | 46.7600 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.pure_operating_assets_pct` | EXACT_MATCH |
| L103 | `38.42%` | pct | 38.42 | 38.4200 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_to_assets_pct` | EXACT_MATCH |
| L103 | `14.51%` | pct | 14.51 | 14.5100 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.strategic_investments_pct` | EXACT_MATCH |
| L103 | `0.32%` | pct | 0.32 | 0.3200 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.goodwill_pct` | EXACT_MATCH |
| L103 | `+33.73%` | pct | 33.73 | 33.7300 | 0.0000 | `report_metrics::report_summary_metrics.inv_jump_9m_pct` | EXACT_MATCH |
| L103 | `20.28%` | pct | 20.28 | 20.2800 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.inventory_pct` | EXACT_MATCH |
| L103 | `+38.43%` | pct | 38.43 | 38.4300 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.q3_vs_fy25_jump_pct` | EXACT_MATCH |
| L103 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L107 | `+27.59%` | pct | 27.59 | 27.5900 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.inventory` | EXACT_MATCH |
| L108 | `+145.69%` | pct | 145.69 | 145.6900 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.raw_materials_26q3_vs_25fy_pct` | EXACT_MATCH |
| L108 | `53.14%` | pct | 53.14 | 53.1400 | 0.0000 | `report_metrics::inventory_analysis.2026Q3.raw_materials_share_pct` | EXACT_MATCH |
| L109 | `-16.39%` | pct | -16.39 | -16.3900 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.finished_goods_26q3_vs_25fy_pct` | EXACT_MATCH |
| L110 | `3.81%` | pct | 3.81 | 3.8100 | 0.0000 | `report_metrics::inventory_analysis.2024FY.impairment_coverage_pct` | EXACT_MATCH |
| L110 | `3.57%` | pct | 3.57 | 3.5700 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.accounts_receivable_pct` | EXACT_MATCH |
| L110 | `3.23%` | pct | 3.23 | -3.2300 | 0.0000 | `report_metrics::segments.2026H1.other_aiot.gm_pct` | EXACT_MATCH |
| L110 | `2.29%` | pct | 2.29 | 2.2900 | 0.0000 | `report_metrics::inventory_analysis.2026Q3.impairment_coverage_pct` | EXACT_MATCH |
| L110 | `+27.93%` | pct | 27.93 | 27.9300 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_provision_expense_9m_yoy_pct` | EXACT_MATCH |
| L111 | `78.9 天` | days | 78.9 | 78.9000 | 0.0000 | `report_metrics::working_capital_days.2024FY_ending.dio_days` | EXACT_MATCH |
| L111 | `73.7 天` | days | 73.7 | 73.7000 | 0.0000 | `report_metrics::working_capital_days.2025FY_avg.dio_days` | EXACT_MATCH |
| L111 | `91.2 天` | days | 91.2 | 91.2000 | 0.0000 | `report_metrics::working_capital_days.2026H1_avg.dio_days` | EXACT_MATCH |
| L111 | `103.8 天` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L112 | `88.92%` | pct | 88.92 | 88.9200 | 0.0000 | `report_metrics::forensic_extras.module_8h_ar_ageing_forensic.2026Q3.within_6m_share_pct` | EXACT_MATCH |
| L112 | `1.90%` | pct | 1.9 | 1.9000 | 0.0000 | `report_metrics::forensic_extras.module_8h_ar_ageing_forensic.2026Q3.ecl_rate_pct` | EXACT_MATCH |
| L112 | `14.6 天` | days | 14.6 | 14.6000 | 0.0000 | `report_metrics::working_capital_days.2024FY_ending.dso_days` | EXACT_MATCH |
| L112 | `11.9 天` | days | 11.9 | 11.9000 | 0.0000 | `report_metrics::working_capital_days.2025FY_avg.dso_days` | EXACT_MATCH |
| L112 | `15.2 天` | days | 15.2 | 15.2000 | 0.0000 | `report_metrics::working_capital_days.2026H1_avg.dso_days` | EXACT_MATCH |
| L112 | `16.7 天` | days | 16.7 | 16.7000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dso_days` | EXACT_MATCH |
| L113 | `124.0 天` | days | 124 | 124.0000 | 0.0000 | `report_metrics::working_capital_days.2024FY_ending.dpo_days` | EXACT_MATCH |
| L113 | `107.3 天` | days | 107.3 | 107.3000 | 0.0000 | `report_metrics::working_capital_days.2025FY_avg.dpo_days` | EXACT_MATCH |
| L113 | `125.9 天` | days | 125.9 | 125.9000 | 0.0000 | `report_metrics::working_capital_days.2026H1_avg.dpo_days` | EXACT_MATCH |
| L113 | `124.6 天` | days | 124.6 | 124.6000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dpo_days` | EXACT_MATCH |
| L122 | `145.7%` | pct | 145.7 | 145.6900 | 0.0100 | `report_metrics::forensic_extras.module_8g_inventory_forensic.raw_materials_26q3_vs_25fy_pct` | EXACT_MATCH |
| L123 | `53.14%` | pct | 53.14 | 53.1400 | 0.0000 | `report_metrics::inventory_analysis.2026Q3.raw_materials_share_pct` | EXACT_MATCH |
| L123 | `-16.39%` | pct | -16.39 | -16.3900 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.finished_goods_26q3_vs_25fy_pct` | EXACT_MATCH |
| L123 | `+64.79%` | pct | 64.79 | 64.7900 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.ev_inv_26q3_vs_25fy_pct` | EXACT_MATCH |
| L123 | `+31.14%` | pct | 31.14 | 31.1400 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.phone_aiot_inv_26q3_vs_25fy_pct` | EXACT_MATCH |
| L123 | `73.7 天` | days | 73.7 | 73.7000 | 0.0000 | `report_metrics::working_capital_days.2025FY_avg.dio_days` | EXACT_MATCH |
| L123 | `103.8 天` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L124 | `35.8 億元` | amount_yi | 35.8 | 35.8070 | 0.0070 | `report_metrics::cash_flow_detail.2026Q3_standalone.capex_mda_m`（百萬→億） | EXACT_MATCH |
| L124 | `+27.93%` | pct | 27.93 | 27.9300 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_provision_expense_9m_yoy_pct` | EXACT_MATCH |
| L124 | `2.41%` | pct | 2.41 | 2.4100 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_expense_share_of_cogs_9m26_pct` | EXACT_MATCH |
| L124 | `1.79%` | pct | 1.79 | 1.7900 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_expense_share_of_cogs_9m25_pct` | EXACT_MATCH |
| L124 | `3.57%` | pct | 3.57 | 3.5700 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.accounts_receivable_pct` | EXACT_MATCH |
| L124 | `2.29%` | pct | 2.29 | 2.2900 | 0.0000 | `report_metrics::inventory_analysis.2026Q3.impairment_coverage_pct` | EXACT_MATCH |
| L124 | `+43.91%` | pct | 43.91 | 43.9100 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_writeoff_9m_yoy_pct` | EXACT_MATCH |
| L124 | `1.43 倍` | multiple | 1.43 | 1.4300 | 0.0000 | `report_metrics::forensic_extras.module_8h_warranty_3way.2026_9M.expense_to_settled_x` | EXACT_MATCH |
| L126 | `2.5%` | pct | 2.5 | 2.5000 | 0.0000 | `report_metrics::income_quality.2026H1.pure_operating_core_margin_pct` | EXACT_MATCH |
| L128 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L129 | `104.8 億元` | amount_yi | 104.8 | 104.8020 | 0.0020 | `report_metrics::cash_flow_detail.2024FY.capex_mda_m`（百萬→億） | EXACT_MATCH |
| L129 | `+36.64%` | pct | 36.64 | 36.6400 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.q3_vs_h1_jump_pct` | EXACT_MATCH |
| L129 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L129 | `68.43%` | pct | 68.43 | 68.4300 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.depreciable_net_to_cost_pct` | EXACT_MATCH |
| L129 | `85.42%` | pct | 85.42 | 85.4200 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.factory_equip_net_to_cost_pct` | EXACT_MATCH |
| L129 | `32.85%` | pct | 32.85 | 32.8500 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2025FY.cip_to_fixed_assets_net_pct` | EXACT_MATCH |
| L129 | `40.38%` | pct | 40.38 | 40.3800 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.cip_to_fixed_assets_net_pct` | EXACT_MATCH |
| L129 | `63.54%` | pct | 63.54 | 63.5400 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026Q3_standalone.capex_mda_ev_share_pct` | EXACT_MATCH |
| L129 | `1.36 倍` | multiple | 1.36 | 1.3600 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026_9M.capex_mda_to_da_x` | EXACT_MATCH |
| L130 | `46.0 億元` | amount_yi | 46 | 45.9935 | 0.0065 | `report_metrics::income_quality.2026Q3_standalone.profit_before_tax_k`（千→億） | EXACT_MATCH |
| L130 | `32.81%` | pct | 32.81 | 32.8100 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.vat_share_pct` | EXACT_MATCH |
| L130 | `25.36%` | pct | 25.36 | 25.3600 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.outsourcing_share_pct` | EXACT_MATCH |
| L130 | `+59.26%` | pct | 59.26 | 59.2600 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.prepaid_expenses_vs_fy25_pct` | EXACT_MATCH |
| L130 | `13.20%` | pct | 13.2 | 13.2000 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.prepayments_to_suppliers_share_pct` | EXACT_MATCH |
| L130 | `+78.73%` | pct | 78.73 | 78.7300 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.associates_vs_fy25_pct` | EXACT_MATCH |
| L130 | `67.48%` | pct | 67.48 | -67.4800 | 0.0000 | `report_metrics::forensic_extras.related_party_forensic.2026H1_purchases_yoy_pct` | EXACT_MATCH |
| L131 | `2.0 億元` | amount_yi | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L136 | `34.6 億` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L139 | `1,969.0 億元` | amount_yi | 1969 | 1969.0000 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.mda_reported_cash_reserve_k`（千→億） | EXACT_MATCH |
| L141 | `48.99%` | pct | 48.99 | 48.9900 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L142 | `50.8 億` | amount_yi | 50.8 | 50.8003 | 0.0003 | `raw_extracted::periods[2026Q3].balance_sheet.bonds_payable`（原表×1000→億） | EXACT_MATCH |
| L142 | `50.4 億元` | amount_yi | 50.4 | 50.4076 | 0.0076 | `report_metrics::cash_and_debt.2026H1.lease_liabilities_total_k`（千→億） | EXACT_MATCH |
| L142 | `50.8 億元` | amount_yi | 50.8 | 50.8003 | 0.0003 | `raw_extracted::periods[2026Q3].balance_sheet.bonds_payable`（原表×1000→億） | EXACT_MATCH |
| L142 | `173.1 億元` | amount_yi | 173.1 | 173.1018 | 0.0018 | `report_metrics::segments.2025_9M.ev_ai.gp_k`（千→億） | EXACT_MATCH |
| L142 | `13.65%` | pct | 13.65 | 13.6500 | 0.0000 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2026Q3.est_broad_debt_incl_q3_fund_fv_to_assets_pct` | EXACT_MATCH |
| L142 | `+25.83%` | pct | 25.83 | 25.8300 | 0.0000 | `report_metrics::report_summary_metrics.borr_growth_pct` | EXACT_MATCH |
| L148 | `1,969.0 億` | amount_yi | 1969 | 1969.0000 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.mda_reported_cash_reserve_k`（千→億） | EXACT_MATCH |
| L148 | `27.63%` | pct | 27.63 | 27.6300 | 0.0000 | `report_metrics::report_summary_metrics.net_cash_share_mcap_pct` | EXACT_MATCH |
| L148 | `2.19 倍` | multiple | 2.19 | 2.1900 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L148 | `5.41 倍` | multiple | 5.41 | 5.4100 | 0.0000 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2026Q3.cash_stress_test.cash_plus_st_td_to_st_borrowings_x` | EXACT_MATCH |
| L153 | `50.4 億` | amount_yi | 50.4 | 50.4076 | 0.0076 | `report_metrics::cash_and_debt.2026H1.lease_liabilities_total_k`（千→億） | EXACT_MATCH |
| L153 | `9.46%` | pct | 9.46 | 9.4600 | 0.0000 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L154 | `2.19 倍` | multiple | 2.19 | 2.1900 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L154 | `5.41 倍` | multiple | 5.41 | 5.4100 | 0.0000 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2026Q3.cash_stress_test.cash_plus_st_td_to_st_borrowings_x` | EXACT_MATCH |
| L155 | `0.32%` | pct | 0.32 | 0.3200 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.goodwill_pct` | EXACT_MATCH |
| L155 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::income_quality.2025Q3_standalone.non_ifrs_net_margin_pct` | EXACT_MATCH |
| L156 | `20.28%` | pct | 20.28 | 20.2800 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.inventory_pct` | EXACT_MATCH |
| L156 | `103.8 天` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L157 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L158 | `34.6 億` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L158 | `81.73%` | pct | 81.73 | 81.7300 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.india_share_of_restricted_pct` | EXACT_MATCH |
| L160 | `34.6 億元` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L161 | `34.6 億元` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L161 | `81.73%` | pct | 81.73 | 81.7300 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.india_share_of_restricted_pct` | EXACT_MATCH |
| L163 | `34.6 億元` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L163 | `1.27%` | pct | 1.27 | -1.2700 | 0.0000 | `report_metrics::segments.2026Q3_standalone.other_aiot.gm_pct` | EXACT_MATCH |
| L176 | `392.3 億` | amount_yi | 392.3 | 392.2910 | 0.0090 | `raw_extracted::periods[2026Q3].notes.fvtpl_lt_breakdown_k.preferred_shares`（原表×1000→億） | EXACT_MATCH |
| L177 | `63.54%` | pct | 63.54 | 63.5400 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026Q3_standalone.capex_mda_ev_share_pct` | EXACT_MATCH |
| L179 | `+8.63%` | pct | 8.63 | 8.6300 | 0.0000 | `report_metrics::forensic_extras.module_8_accruals.2026Q3_TTM.accruals_to_avg_assets_pct` | EXACT_MATCH |
| L179 | `1.47 倍` | multiple | 1.47 | 1.4700 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L179 | `1.03 倍` | multiple | 1.03 | 1.0300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L179 | `0.21 倍` | multiple | 0.21 | 0.2100 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L179 | `-2.04 倍` | multiple | -2.04 | -2.0400 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L182 | `104.8 億` | amount_yi | 104.8 | 104.8020 | 0.0020 | `report_metrics::cash_flow_detail.2024FY.capex_mda_m`（百萬→億） | EXACT_MATCH |
| L187 | `1,059.7 億元` | amount_yi | 1059.7 | 1059.7074 | 0.0074 | `report_metrics::parent_analysis.2025FY.parent_total_assets_k`（千→億） | EXACT_MATCH |
| L187 | `392.3 億元` | amount_yi | 392.3 | 392.2910 | 0.0090 | `raw_extracted::periods[2026Q3].notes.fvtpl_lt_breakdown_k.preferred_shares`（原表×1000→億） | EXACT_MATCH |
| L187 | `15.5 億元` | amount_yi | 15.5 | 15.4945 | 0.0055 | `report_metrics::parent_analysis.2025FY.parent_cash_k`（千→億） | EXACT_MATCH |
| L187 | `3.4 億元` | amount_yi | 3.4 | 3.4043 | 0.0043 | `report_metrics::parent_analysis.2025FY.parent_net_profit_k`（千→億） | EXACT_MATCH |
| L187 | `+142.96%` | pct | 142.96 | 142.9600 | 0.0000 | `report_metrics::forensic_extras.parent_vs_consolidated_forensic.2025FY.parent_prepay_yoy_pct` | EXACT_MATCH |
| L187 | `4.92%` | pct | 4.92 | 4.9200 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.parent_cash_share_pct` | EXACT_MATCH |
| L187 | `4.79 倍` | multiple | 4.79 | 4.7900 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.cons_to_parent_assets_x` | EXACT_MATCH |
| L187 | `9.33 倍` | multiple | 9.33 | 9.3300 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.control_investment_pure_leverage_x` | EXACT_MATCH |
| L188 | `64.43%` | pct | 64.43 | 64.4300 | 0.0000 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2026Q3.cash_stress_test.mainland_cash_share_of_fy25_cash_td_rc_pct` | EXACT_MATCH |
| L188 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::income_quality.2025Q3_standalone.non_ifrs_net_margin_pct` | EXACT_MATCH |
| L192 | `32.4 億元` | amount_yi | 32.4 | 32.3916 | 0.0084 | `raw_extracted::periods[2026Q3].notes.sbc_expense_k`（原表×1000→億） | EXACT_MATCH |
| L192 | `1.03%` | pct | 1.03 | 1.0300 | 0.0000 | `report_metrics::income_quality.2024FY.sbc_share_of_rev_pct` | EXACT_MATCH |
| L192 | `44.17%` | pct | 44.17 | 44.1700 | 0.0000 | `report_metrics::cash_and_debt.2024FY.bs_broad_cash_to_assets_pct` | EXACT_MATCH |
| L192 | `3.10%` | pct | 3.1 | 3.1000 | 0.0000 | `report_metrics::forensic_extras.module_8i_sbc_overhang.overhang_pct_of_26h1_shares` | EXACT_MATCH |
| L193 | `4.315 億股` | shares_yi | 4.315 | 4.3154 | 0.0004 | `report_metrics::sbc_and_buyback.2026_9M_to_lpd_buyback_shares_m`（百萬股→億股） | EXACT_MATCH |
| L193 | `5.360 億股` | shares_yi | 5.36 | 5.3599 | 0.0001 | `report_metrics::forensic_extras.module_8i_sbc_overhang.cancelled_b_shares_2026_to_nov19_m`（百萬股→億股） | EXACT_MATCH |
| L193 | `67.8%` | pct | 67.8 | 67.8000 | 0.0000 | `report_metrics::report_summary_metrics.buyback_plan_pct` | EXACT_MATCH |
| L193 | `2.13%` | pct | 2.13 | 2.1300 | 0.0000 | `report_metrics::report_summary_metrics.buyback_ytd_yield_pct` | EXACT_MATCH |
| L193 | `2.50%` | pct | 2.5 | 2.5000 | 0.0000 | `report_metrics::income_quality.2026H1.pure_operating_core_margin_pct` | EXACT_MATCH |
| L193 | `4.44 倍` | multiple | 4.44 | 4.4400 | 0.0000 | `report_metrics::forensic_extras.module_8i_sbc_overhang.buyback_to_new_grant_ratio_h1_x` | EXACT_MATCH |
| L198 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L200 | `44.19 億股` | shares_yi | 44.19 | 44.1920 | 0.0020 | `report_metrics::market_valuation.quote_and_shares.hkex_class_a_shares`（股→億股） | EXACT_MATCH |
| L201 | `212.90 億股` | shares_yi | 212.9 | 212.8964 | 0.0036 | `report_metrics::market_valuation.quote_and_shares.yahoo_shares_outstanding_trap`（股→億股） | EXACT_MATCH |
| L201 | `257.41 億股` | shares_yi | 257.41 | 257.4116 | 0.0016 | `report_metrics::market_valuation.quote_and_shares.hkex_total_basic_shares`（股→億股） | EXACT_MATCH |
| L201 | `44.19 億股` | shares_yi | 44.19 | 44.1920 | 0.0020 | `report_metrics::market_valuation.quote_and_shares.hkex_class_a_shares`（股→億股） | EXACT_MATCH |
| L201 | `213.22 億股` | shares_yi | 213.22 | 213.2196 | 0.0004 | `report_metrics::market_valuation.quote_and_shares.hkex_class_b_shares`（股→億股） | EXACT_MATCH |
| L201 | `262.82 億股` | shares_yi | 262.82 | 262.8188 | 0.0012 | `report_metrics::market_valuation.quote_and_shares.total_diluted_shares_core`（股→億股） | EXACT_MATCH |
| L201 | `17%` | pct | 17 | 16.9900 | 0.0100 | `report_metrics::five_year.2022.gm_pct` | EXACT_MATCH |
| L203 | `257.41 億股` | shares_yi | 257.41 | 257.4116 | 0.0016 | `report_metrics::market_valuation.quote_and_shares.hkex_total_basic_shares`（股→億股） | EXACT_MATCH |
| L203 | `262.82 億股` | shares_yi | 262.82 | 262.8188 | 0.0012 | `report_metrics::market_valuation.quote_and_shares.total_diluted_shares_core`（股→億股） | EXACT_MATCH |
| L203 | `HK$24.70` | amount_unit | 24.7 | 24.7000 | 0.0000 | `report_metrics::market_valuation.quote_and_shares.close_price_hkd`（每股/單價） | EXACT_MATCH |
| L205 | `22.12 倍` | multiple | 22.12 | 22.1100 | 0.0100 | `verified_metrics::periods_verified[2024FY].ratios.interest_coverage_ebit_x` | EXACT_MATCH |
| L207 | `28.87 倍` | multiple | 28.87 | 28.8700 | 0.0000 | `report_metrics::report_summary_metrics.pe_nonifrs_ex_sbc_basic_x` | EXACT_MATCH |
| L208 | `52.82 倍` | multiple | 52.82 | 52.8200 | 0.0000 | `report_metrics::report_summary_metrics.pe_core_pretax_diluted_x` | EXACT_MATCH |
| L208 | `62.25 倍` | multiple | 62.25 | 62.2500 | 0.0000 | `report_metrics::report_summary_metrics.pe_core_aftertax_diluted_x` | EXACT_MATCH |
| L209 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L209 | `2.01 倍` | multiple | 2.01 | 2.0120 | 0.0020 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.ptbv_actual_x` | EXACT_MATCH |
| L210 | `4,322.2 億` | amount_yi | 4322.2 | 4322.1928 | 0.0072 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.revenue` | EXACT_MATCH |
| L215 | `9.48%` | pct | 9.48 | 9.4800 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.rote_ex_all_intangibles_pct` | EXACT_MATCH |
| L215 | `18.44%` | pct | 18.44 | 18.4400 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_25fy_peak_pct` | EXACT_MATCH |
| L215 | `9.20%` | pct | 9.2 | 9.2000 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_ttm_avg_pct` | EXACT_MATCH |
| L215 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::income_quality.2025Q3_standalone.non_ifrs_net_margin_pct` | EXACT_MATCH |
| L215 | `18.44%` | pct | 18.44 | 18.4400 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_25fy_peak_pct` | EXACT_MATCH |
| L215 | `2.01 倍` | multiple | 2.01 | 2.0120 | 0.0020 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.ptbv_actual_x` | EXACT_MATCH |
| L215 | `2.41 倍` | multiple | 2.41 | 2.4100 | 0.0000 | `report_metrics::report_summary_metrics.growth_prem_k11_x` | EXACT_MATCH |
| L215 | `1.20 倍` | multiple | 1.2 | 1.2000 | 0.0000 | `report_metrics::forensic_extras.module_8d_fvtpl_propping.2026Q3_TTM.fv_to_pure_core_x` | EXACT_MATCH |
| L221 | `20.7%` | pct | 20.7 | 20.7000 | 0.0000 | `report_metrics::segments.2026Q3_TTM.phone_aiot.gm_pct` | EXACT_MATCH |
| L221 | `9.1%` | pct | 9.1 | 9.1000 | 0.0000 | `report_metrics::market_valuation.peers[0].roe_pct` | EXACT_MATCH |
| L221 | `0.00%` | pct | 0 | 0.0000 | 0.0000 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_fa_share_pct` | EXACT_MATCH |
| L221 | `22.1 倍` | multiple | 22.1 | 22.1100 | 0.0100 | `verified_metrics::periods_verified[2024FY].ratios.interest_coverage_ebit_x` | EXACT_MATCH |
| L221 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L221 | `HK$24.70` | amount_unit | 24.7 | 24.7000 | 0.0000 | `report_metrics::market_valuation.quote_and_shares.close_price_hkd`（每股/單價） | EXACT_MATCH |
| L222 | `48.8%` | pct | 48.8 | 48.8000 | 0.0000 | `report_metrics::market_valuation.peers[1].gm_pct` | EXACT_MATCH |
| L222 | `142.3%` | pct | 142.3 | 142.3000 | 0.0000 | `report_metrics::market_valuation.peers[1].roe_pct` | EXACT_MATCH |
| L222 | `0.31%` | pct | 0.31 | 0.3100 | 0.0000 | `report_metrics::market_valuation.peers[1].div_yield_pct` | EXACT_MATCH |
| L223 | `16.3%` | pct | 16.3 | 16.3000 | 0.0000 | `report_metrics::market_valuation.peers[2].gm_pct` | EXACT_MATCH |
| L223 | `2.27%` | pct | 2.27 | 2.2700 | 0.0000 | `report_metrics::market_valuation.peers[2].div_yield_pct` | EXACT_MATCH |
| L224 | `26.4%` | pct | 26.4 | 26.4000 | 0.0000 | `report_metrics::market_valuation.peers[3].gm_pct` | EXACT_MATCH |
| L224 | `20.1%` | pct | 20.1 | 20.1000 | 0.0000 | `report_metrics::market_valuation.peers[3].roe_pct` | EXACT_MATCH |
| L224 | `4.89%` | pct | 4.89 | 4.8900 | 0.0000 | `report_metrics::market_valuation.peers[3].div_yield_pct` | EXACT_MATCH |
| L225 | `18.2%` | pct | 18.2 | 18.2000 | 0.0000 | `report_metrics::market_valuation.peers[4].gm_pct` | EXACT_MATCH |
| L225 | `11.9%` | pct | 11.9 | 11.9000 | 0.0000 | `report_metrics::market_valuation.peers[4].roe_pct` | EXACT_MATCH |
| L225 | `0.74%` | pct | 0.74 | 0.7400 | 0.0000 | `report_metrics::segment_deltas.2026Q3_vs_2025Q3_yoy.internet.rev_chg_pct` | EXACT_MATCH |
| L225 | `1.76 倍` | multiple | 1.76 | 1.7600 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L226 | `13.4%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::market_valuation.peers[5].gm_pct` | EXACT_MATCH |
| L226 | `-6.2%` | pct | -6.2 | -6.2000 | 0.0000 | `report_metrics::market_valuation.peers[5].roe_pct` | EXACT_MATCH |
| L226 | `0.00%` | pct | 0 | 0.0000 | 0.0000 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_fa_share_pct` | EXACT_MATCH |
| L226 | `1.24 倍` | multiple | 1.24 | 1.2300 | 0.0100 | `verified_metrics::periods_verified[2025H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L227 | `19.3%` | pct | 19.3 | 19.3000 | 0.0000 | `report_metrics::market_valuation.peers[6].gm_pct` | EXACT_MATCH |
| L227 | `3.8%` | pct | 3.8 | 3.8000 | 0.0000 | `report_metrics::market_valuation.peers[6].roe_pct` | EXACT_MATCH |
| L227 | `0.00%` | pct | 0 | 0.0000 | 0.0000 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_fa_share_pct` | EXACT_MATCH |
| L233 | `257.41 億股` | shares_yi | 257.41 | 257.4116 | 0.0016 | `report_metrics::market_valuation.quote_and_shares.hkex_total_basic_shares`（股→億股） | EXACT_MATCH |
| L234 | `-15.3%` | pct | -15.3 | -15.3000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.upside_basic_pct` | EXACT_MATCH |
| L234 | `14 倍` | multiple | 14 | 14.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.phone_aiot_pe_x` | EXACT_MATCH |
| L234 | `0.8 倍` | multiple | 0.8 | 0.8000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.ev_ai_ps_x` | EXACT_MATCH |
| L234 | `HK$20.92` | amount_unit | 20.92 | 20.9200 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.target_price_basic_hkd` | EXACT_MATCH |
| L234 | `HK$20.49` | amount_unit | 20.49 | 20.4900 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.target_price_diluted_hkd` | EXACT_MATCH |
| L234 | `HK$18.15` | amount_unit | 18.15 | 18.1500 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.consolidated_pe_crosscheck.target_price_basic_hkd` | EXACT_MATCH |
| L235 | `+25.8%` | pct | 25.8 | 25.8000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.upside_basic_pct` | EXACT_MATCH |
| L235 | `17 倍` | multiple | 17 | 17.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.phone_aiot_pe_x` | EXACT_MATCH |
| L235 | `1.3 倍` | multiple | 1.3 | 1.3000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.ev_ai_ps_x` | EXACT_MATCH |
| L235 | `HK$31.08` | amount_unit | 31.08 | 31.0800 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.target_price_basic_hkd` | EXACT_MATCH |
| L235 | `HK$30.44` | amount_unit | 30.44 | 30.4400 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.target_price_diluted_hkd` | EXACT_MATCH |
| L235 | `HK$31.19` | amount_unit | 31.19 | 31.1900 | 0.0000 | `report_metrics::market_valuation.scenarios.base.consolidated_pe_crosscheck.target_price_basic_hkd` | EXACT_MATCH |
| L236 | `+72.2%` | pct | 72.2 | 72.2000 | 0.0000 | `report_metrics::market_valuation.scenarios.bull.sotp.upside_basic_pct` | EXACT_MATCH |
| L236 | `20 倍` | multiple | 20 | 20.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.consolidated_pe_crosscheck.forward_pe_x` | EXACT_MATCH |
| L236 | `2.0 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L236 | `HK$42.54` | amount_unit | 42.54 | 42.5400 | 0.0000 | `report_metrics::market_valuation.scenarios.bull.sotp.target_price_basic_hkd` | EXACT_MATCH |
| L236 | `HK$41.67` | amount_unit | 41.67 | 41.6700 | 0.0000 | `report_metrics::market_valuation.scenarios.bull.sotp.target_price_diluted_hkd` | EXACT_MATCH |
| L236 | `HK$43.10` | amount_unit | 43.1 | 43.1000 | 0.0000 | `report_metrics::market_valuation.scenarios.bull.consolidated_pe_crosscheck.target_price_basic_hkd` | EXACT_MATCH |
| L242 | `91 億` | amount_yi | 91 | -91.0000 | 0.0000 | `report_metrics::ev_metrics.2026_9M.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L243 | `91.0 億元` | amount_yi | 91 | -91.0000 | 0.0000 | `report_metrics::ev_metrics.2026_9M.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L243 | `34.0 億元` | amount_yi | 34 | -34.0000 | 0.0000 | `report_metrics::ev_metrics.2026Q3_standalone.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L243 | `24.29%` | pct | 24.29 | 24.2900 | 0.0000 | `report_metrics::segments.2025FY.ev_ai.gm_pct` | EXACT_MATCH |
| L243 | `19.20%` | pct | 19.2 | 19.2000 | 0.0000 | `report_metrics::segments.2026Q3_standalone.ev_ai.gm_pct` | EXACT_MATCH |
| L244 | `80.0 億元` | amount_yi | 80 | 80.0000 | 0.0000 | `report_metrics::ev_metrics.2026Q3_standalone.segment_opex_m`（百萬→億） | EXACT_MATCH |
| L244 | `8.11%` | pct | 8.11 | 8.1100 | 0.0000 | `report_metrics::forensic_extras.unit_economics.ev_25fy_vs_26q3.opex_26q3_qoq_pct` | EXACT_MATCH |
| L247 | `22%` | pct | 22 | 22.0000 | 0.0000 | `report_metrics::segments.2026Q1_standalone.total.gm_pct` | EXACT_MATCH |
| L248 | `22%` | pct | 22 | 22.0000 | 0.0000 | `report_metrics::segments.2026Q1_standalone.total.gm_pct` | EXACT_MATCH |
| L249 | `8%` | pct | 8 | 8.0000 | 0.0000 | `report_metrics::segments.2025H1.internet.rev_share_pct` | EXACT_MATCH |
| L258 | `67.8%` | pct | 67.8 | 67.8000 | 0.0000 | `report_metrics::report_summary_metrics.buyback_plan_pct` | EXACT_MATCH |
| L260 | `63.96%` | pct | 63.96 | 63.9600 | 0.0000 | `report_metrics::segments.2026Q2_standalone.region.mainland_share_pct` | EXACT_MATCH |
| L260 | `23.49%` | pct | 23.49 | 23.4900 | 0.0000 | `report_metrics::forensic_extras.wvr_governance.leijun_economic_stake_pct` | EXACT_MATCH |
| L260 | `73.55%` | pct | 73.55 | 73.5500 | 0.0000 | `report_metrics::forensic_extras.wvr_governance.wvr_combined_total_voting_pct` | EXACT_MATCH |
| L260 | `2.72 倍` | multiple | 2.72 | 2.7200 | 0.0000 | `report_metrics::forensic_extras.wvr_governance.leijun_vote_to_econ_wedge_x` | EXACT_MATCH |
| L262 | `34.6 億元` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L263 | `34.61 億元` | amount_yi | 34.61 | 34.6073 | 0.0027 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L264 | `1.27%` | pct | 1.27 | -1.2700 | 0.0000 | `report_metrics::segments.2026Q3_standalone.other_aiot.gm_pct` | EXACT_MATCH |
| L268 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L271 | `0.32%` | pct | 0.32 | 0.3200 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.goodwill_pct` | EXACT_MATCH |
| L271 | `2.50%` | pct | 2.5 | 2.5000 | 0.0000 | `report_metrics::income_quality.2026H1.pure_operating_core_margin_pct` | EXACT_MATCH |
| L271 | `15.3%` | pct | 15.3 | -15.3000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.upside_basic_pct` | EXACT_MATCH |
| L272 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L272 | `9.20%` | pct | 9.2 | 9.2000 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_ttm_avg_pct` | EXACT_MATCH |
| L272 | `2.01 倍` | multiple | 2.01 | 2.0120 | 0.0020 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.ptbv_actual_x` | EXACT_MATCH |
| L272 | `2.2 倍` | multiple | 2.2 | 2.1900 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L279 | `103.8 天` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L280 | `34.0 億` | amount_yi | 34 | -34.0000 | 0.0000 | `report_metrics::ev_metrics.2026Q3_standalone.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L280 | `20.0%` | pct | 20 | 20.0100 | 0.0100 | `report_metrics::segments.2026Q2_standalone.phone_aiot.gm_pct` | EXACT_MATCH |
| L281 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L281 | `1.75 倍` | multiple | 1.75 | 1.7600 | 0.0100 | `verified_metrics::periods_verified[2025FY].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L281 | `HK$24.70` | amount_unit | 24.7 | 24.7000 | 0.0000 | `report_metrics::market_valuation.quote_and_shares.close_price_hkd`（每股/單價） | EXACT_MATCH |
| L281 | `HK$20.5` | amount_unit | 20.5 | 20.5000 | 0.0000 | `report_metrics::forensic_extras.module_8_accruals.2026H1.ocf_yi` | EXACT_MATCH |
| L282 | `9.18%` | pct | 9.18 | 9.1800 | 0.0000 | `report_metrics::segments.2026Q3_standalone.smartphone.gm_pct` | EXACT_MATCH |
| L282 | `2.41%` | pct | 2.41 | 2.4100 | 0.0000 | `report_metrics::forensic_extras.module_8g_inventory_forensic.impairment_expense_share_of_cogs_9m26_pct` | EXACT_MATCH |
| L282 | `8.0%` | pct | 8 | 8.0000 | 0.0000 | `report_metrics::segments.2025H1.internet.rev_share_pct` | EXACT_MATCH |
| L283 | `46.0 億` | amount_yi | 46 | 45.9935 | 0.0065 | `report_metrics::income_quality.2026Q3_standalone.profit_before_tax_k`（千→億） | EXACT_MATCH |
| L283 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L283 | `2.0%` | pct | 2 | 1.9900 | 0.0100 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L292 | `+8.63%` | pct | 8.63 | 8.6300 | 0.0000 | `report_metrics::forensic_extras.module_8_accruals.2026Q3_TTM.accruals_to_avg_assets_pct` | EXACT_MATCH |
| L292 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L292 | `1.43 倍` | multiple | 1.43 | 1.4300 | 0.0000 | `report_metrics::forensic_extras.module_8h_warranty_3way.2026_9M.expense_to_settled_x` | EXACT_MATCH |
| L293 | `262.82 億股` | shares_yi | 262.82 | 262.8188 | 0.0012 | `report_metrics::market_valuation.quote_and_shares.total_diluted_shares_core`（股→億股） | EXACT_MATCH |
| L293 | `32.39 億元` | amount_yi | 32.39 | 32.3916 | 0.0016 | `report_metrics::income_quality.2026_9M.sbc_expense_k`（千→億） | EXACT_MATCH |
| L293 | `44.17%` | pct | 44.17 | 44.1700 | 0.0000 | `report_metrics::cash_and_debt.2024FY.bs_broad_cash_to_assets_pct` | EXACT_MATCH |
| L293 | `2.50%` | pct | 2.5 | 2.5000 | 0.0000 | `report_metrics::income_quality.2026H1.pure_operating_core_margin_pct` | EXACT_MATCH |
| L298 | `1,969.0 億` | amount_yi | 1969 | 1969.0000 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.mda_reported_cash_reserve_k`（千→億） | EXACT_MATCH |
| L298 | `0.32%` | pct | 0.32 | 0.3200 | 0.0000 | `report_metrics::balance_sheet_restructure.2026Q3.goodwill_pct` | EXACT_MATCH |
| L298 | `9.46%` | pct | 9.46 | 9.4600 | 0.0000 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L298 | `8.74%` | pct | 8.74 | 8.7400 | 0.0000 | `report_metrics::income_quality.2026H1.rd_ratio_pct` | EXACT_MATCH |
| L299 | `75.53%` | pct | 75.53 | 75.5300 | 0.0000 | `report_metrics::segments.2026_9M.internet.gm_pct` | EXACT_MATCH |
| L299 | `32.48%` | pct | 32.48 | 32.4800 | 0.0000 | `report_metrics::report_summary_metrics.seg_gp_share_9m26_pct.internet` | EXACT_MATCH |
| L299 | `15.75%` | pct | 15.75 | 15.7500 | 0.0000 | `report_metrics::forensic_extras.unit_economics.smartphone_25q3_vs_26q3.gp_per_unit_yoy_pct` | EXACT_MATCH |
| L299 | `1.99%` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L299 | `48.26%` | pct | 48.26 | 48.2600 | 0.0000 | `report_metrics::income_quality.2026_9M.fv_change_share_of_op_pct` | EXACT_MATCH |
| L300 | `-2.04 倍` | multiple | -2.04 | -2.0400 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L300 | `124.6 天` | days | 124.6 | 124.6000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dpo_days` | EXACT_MATCH |
| L300 | `103.8 天` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L301 | `91.0 億` | amount_yi | 91 | -91.0000 | 0.0000 | `report_metrics::ev_metrics.2026_9M.segment_op_loss_m`（百萬→億） | EXACT_MATCH |
| L301 | `29.1%` | pct | 29.1 | -29.1000 | 0.0000 | `report_metrics::forensic_extras.unit_economics.smartphone_25q3_vs_26q3.shipments_yoy_pct` | EXACT_MATCH |
| L302 | `34.6 億` | amount_yi | 34.6 | 34.6073 | 0.0072 | `report_metrics::cash_and_debt.2026Q3.india_restricted_cash_k`（千→億） | EXACT_MATCH |
| L302 | `78.73%` | pct | 78.73 | 78.7300 | 0.0000 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.associates_vs_fy25_pct` | EXACT_MATCH |
| L302 | `63.96%` | pct | 63.96 | 63.9600 | 0.0000 | `report_metrics::segments.2026Q2_standalone.region.mainland_share_pct` | EXACT_MATCH |
| L316 | `17.75%` | pct | 17.75 | 17.7500 | 0.0000 | `report_metrics::five_year.2021.gm_pct` | EXACT_MATCH |
| L316 | `16.99%` | pct | 16.99 | 16.9900 | 0.0000 | `report_metrics::five_year.2022.gm_pct` | EXACT_MATCH |
| L316 | `21.21%` | pct | 21.21 | 21.2100 | 0.0000 | `report_metrics::five_year.2023.gm_pct` | EXACT_MATCH |
| L316 | `20.92%` | pct | 20.92 | 20.9200 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L316 | `22.26%` | pct | 22.26 | 22.2600 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L316 | `20.63%` | pct | 20.63 | 20.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.gross_margin_pct` | EXACT_MATCH |
| L316 | `20.68%` | pct | 20.68 | 20.6800 | 0.0000 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.gross_margin_pct` | EXACT_MATCH |
| L317 | `5.89%` | pct | 5.89 | 5.8900 | 0.0000 | `report_metrics::five_year.2021.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `0.88%` | pct | 0.88 | 0.8800 | 0.0000 | `report_metrics::five_year.2022.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `6.45%` | pct | 6.45 | 6.4500 | 0.0000 | `report_metrics::five_year.2023.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `6.47%` | pct | 6.47 | 6.4700 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `9.11%` | pct | 9.11 | 9.1100 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `5.73%` | pct | 5.73 | 5.7300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L317 | `5.69%` | pct | 5.69 | 5.6900 | 0.0000 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L331 | `18.31%` | pct | 18.31 | 18.3100 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2025FY.roe_parent_pct` | EXACT_MATCH |
| L331 | `9.14%` | pct | 9.14 | 9.1400 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.roe_parent_pct` | EXACT_MATCH |
| L332 | `18.44%` | pct | 18.44 | 18.4400 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_25fy_peak_pct` | EXACT_MATCH |
| L332 | `9.20%` | pct | 9.2 | 9.2000 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_ttm_avg_pct` | EXACT_MATCH |
| L333 | `18.99%` | pct | 18.99 | 18.9900 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2025FY.rote_ex_all_intangibles_pct` | EXACT_MATCH |
| L333 | `9.48%` | pct | 9.48 | 9.4800 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.rote_ex_all_intangibles_pct` | EXACT_MATCH |
| L334 | `56.17%` | pct | 56.17 | 56.1700 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2025FY.pure_op_roce_pct` | EXACT_MATCH |
| L334 | `12.63%` | pct | 12.63 | 12.6300 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.pure_op_roce_pct` | EXACT_MATCH |
| L335 | `49.15%` | pct | 49.15 | 49.1500 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2025FY.rd_cap_restatement_2y_exact.pure_op_roce_rd_adj_2y_pct` | EXACT_MATCH |
| L335 | `13.56%` | pct | 13.56 | 13.5600 | 0.0000 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.rd_cap_restatement_3y.pure_op_roce_rd_adj_pct` | EXACT_MATCH |
| L337 | `1,059.7 億元` | amount_yi | 1059.7 | 1059.7074 | 0.0074 | `report_metrics::parent_analysis.2025FY.parent_total_assets_k`（千→億） | EXACT_MATCH |
| L337 | `392.3 億` | amount_yi | 392.3 | 392.2910 | 0.0090 | `raw_extracted::periods[2026Q3].notes.fvtpl_lt_breakdown_k.preferred_shares`（原表×1000→億） | EXACT_MATCH |
| L337 | `15.5 億` | amount_yi | 15.5 | 15.4945 | 0.0055 | `report_metrics::parent_analysis.2025FY.parent_cash_k`（千→億） | EXACT_MATCH |
| L337 | `3.4 億元` | amount_yi | 3.4 | 3.4043 | 0.0043 | `report_metrics::parent_analysis.2025FY.parent_net_profit_k`（千→億） | EXACT_MATCH |
| L337 | `+142.96%` | pct | 142.96 | 142.9600 | 0.0000 | `report_metrics::forensic_extras.parent_vs_consolidated_forensic.2025FY.parent_prepay_yoy_pct` | EXACT_MATCH |
| L337 | `4.92%` | pct | 4.92 | 4.9200 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.parent_cash_share_pct` | EXACT_MATCH |
| L337 | `4.79 倍` | multiple | 4.79 | 4.7900 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.cons_to_parent_assets_x` | EXACT_MATCH |
| L337 | `9.33 倍` | multiple | 9.33 | 9.3300 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.control_investment_pure_leverage_x` | EXACT_MATCH |
| L338 | `85.42%` | pct | 85.42 | 85.4200 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.factory_equip_net_to_cost_pct` | EXACT_MATCH |
| L338 | `68.43%` | pct | 68.43 | 68.4300 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.depreciable_net_to_cost_pct` | EXACT_MATCH |
| L338 | `40.38%` | pct | 40.38 | 40.3800 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.cip_to_fixed_assets_net_pct` | EXACT_MATCH |
| L338 | `37.98%` | pct | 37.98 | 37.9800 | 0.0000 | `report_metrics::segments.2026_9M.region.row_share_pct` | EXACT_MATCH |
| L338 | `1.36 倍` | multiple | 1.36 | 1.3600 | 0.0000 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026_9M.capex_mda_to_da_x` | EXACT_MATCH |
| L344 | `16.97 億元` | amount_yi | 16.97 | 16.9664 | 0.0036 | `report_metrics::balance_sheet_restructure.2024FY.goodwill_k`（千→億） | EXACT_MATCH |
| L344 | `50.41 億元` | amount_yi | 50.41 | 50.4076 | 0.0024 | `report_metrics::cash_and_debt.2026H1.lease_liabilities_total_k`（千→億） | EXACT_MATCH |
| L344 | `104.75 億元` | amount_yi | 104.75 | 104.7530 | 0.0030 | `report_metrics::cash_flow_detail.2026_9M.capex_mda_m`（百萬→億） | EXACT_MATCH |
| L350 | `14.0 倍` | multiple | 14 | 14.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.phone_aiot_pe_x` | EXACT_MATCH |
| L350 | `17.0 倍` | multiple | 17 | 17.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.phone_aiot_pe_x` | EXACT_MATCH |
| L350 | `20.0 倍` | multiple | 20 | 20.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.consolidated_pe_crosscheck.forward_pe_x` | EXACT_MATCH |
| L352 | `1,058.6 億` | amount_yi | 1058.6 | 1058.5991 | 0.0009 | `report_metrics::segments.2026Q3_TTM.ev_ai.rev_k`（千→億） | EXACT_MATCH |
| L352 | `0.8 倍` | multiple | 0.8 | 0.8000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.sotp.ev_ai_ps_x` | EXACT_MATCH |
| L352 | `1.3 倍` | multiple | 1.3 | 1.3000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.sotp.ev_ai_ps_x` | EXACT_MATCH |
| L352 | `2.0 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L354 | `774.7 億` | amount_yi | 774.7 | 774.6970 | 0.0030 | `report_metrics::balance_sheet_restructure.2026Q3.strategic_investments_k`（千→億） | EXACT_MATCH |
| L356 | `257.41 億股` | shares_yi | 257.41 | 257.4116 | 0.0016 | `report_metrics::market_valuation.quote_and_shares.hkex_total_basic_shares`（股→億股） | EXACT_MATCH |
| L356 | `262.82 億股` | shares_yi | 262.82 | 262.8188 | 0.0012 | `report_metrics::market_valuation.quote_and_shares.total_diluted_shares_core`（股→億股） | EXACT_MATCH |
| L357 | `20 倍` | multiple | 20 | 20.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.bear.consolidated_pe_crosscheck.forward_pe_x` | EXACT_MATCH |
| L357 | `25 倍` | multiple | 25 | 25.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.consolidated_pe_crosscheck.forward_pe_x` | EXACT_MATCH |
| L357 | `25 倍` | multiple | 25 | 25.0000 | 0.0000 | `report_metrics::market_valuation.scenarios.base.consolidated_pe_crosscheck.forward_pe_x` | EXACT_MATCH |
| L359 | `9.20%` | pct | 9.2 | 9.2000 | 0.0000 | `report_metrics::market_valuation.current_multiples.antill_lee_8_1.rote_ttm_avg_pct` | EXACT_MATCH |
| L359 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::income_quality.2025Q3_standalone.non_ifrs_net_margin_pct` | EXACT_MATCH |
| L370 | `1.2 倍` | multiple | 1.2 | 1.2000 | 0.0000 | `report_metrics::forensic_extras.module_8d_fvtpl_propping.2026Q3_TTM.fv_to_pure_core_x` | EXACT_MATCH |
| L0 | `fig1:收入（億元人民幣）[0]=1319.7` | amount_yi | 1319.7 | 1319.7065 | 0.0065 | `report_metrics::segments.2026_9M.smartphone.rev_k`（千→億） | EXACT_MATCH |
| L0 | `fig1:毛利（億元人民幣）[2]=211.2` | amount_yi | 211.2 | 211.2071 | 0.0071 | `report_metrics::segments.2026_9M.internet.gp_k`（千→億） | EXACT_MATCH |
| L0 | `fig1:毛利（億元人民幣）[3]=133.7` | amount_yi | 133.7 | 133.7091 | 0.0091 | `report_metrics::segments.2026_9M.ev_ai.gp_k`（千→億） | EXACT_MATCH |
| L0 | `fig1:毛利率（%）[0]=9.29` | pct | 9.29 | 9.2900 | 0.0000 | `report_metrics::segments.2026_9M.smartphone.gm_pct` | EXACT_MATCH |
| L0 | `fig1:毛利率（%）[1]=22.11` | pct | 22.11 | 22.1100 | 0.0000 | `report_metrics::segments.2026_9M.iot.gm_pct` | EXACT_MATCH |
| L0 | `fig1:毛利率（%）[2]=75.53` | pct | 75.53 | 75.5300 | 0.0000 | `report_metrics::segments.2026_9M.internet.gm_pct` | EXACT_MATCH |
| L0 | `fig1:毛利率（%）[3]=19.48` | pct | 19.48 | 19.4800 | 0.0000 | `report_metrics::segments.2026_9M.ev_ai.gm_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[3]=31.9` | amount_yi | 31.9 | 31.9058 | 0.0058 | `report_metrics::income_quality.2025Q4_standalone.pure_operating_core_profit_k`（千→億） | EXACT_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[3]=16.4` | amount_yi | 16.4 | 16.4059 | 0.0059 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2024FY.ppe_dep_expense_k`（千→億） | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[0]=8.95` | pct | 8.95 | 8.9500 | 0.0000 | `report_metrics::segments.2024FY.ev_ai.rev_share_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[1]=7.7` | pct | 7.7 | 7.7000 | 0.0000 | `report_metrics::income_quality.2025Q2_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[2]=5.94` | pct | 5.94 | 5.9400 | 0.0000 | `report_metrics::income_quality.2025Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[3]=2.73` | pct | 2.73 | 2.7300 | 0.0000 | `report_metrics::income_quality.2025Q4_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[4]=2.97` | pct | 2.97 | 2.9700 | 0.0000 | `report_metrics::income_quality.2026Q1_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[5]=2.06` | pct | 2.06 | 2.0600 | 0.0000 | `report_metrics::income_quality.2026Q2_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig2:純經營核心利潤率（%）[6]=1.99` | pct | 1.99 | 1.9900 | 0.0000 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig3:存貨週轉天數（天）[0]=78.9` | days | 78.9 | 78.9000 | 0.0000 | `report_metrics::working_capital_days.2024FY_ending.dio_days` | EXACT_MATCH |
| L0 | `fig3:存貨週轉天數（天）[1]=73.7` | days | 73.7 | 73.7000 | 0.0000 | `report_metrics::working_capital_days.2025FY_avg.dio_days` | EXACT_MATCH |
| L0 | `fig3:存貨週轉天數（天）[2]=91.2` | days | 91.2 | 91.2000 | 0.0000 | `report_metrics::working_capital_days.2026H1_avg.dio_days` | EXACT_MATCH |
| L0 | `fig3:存貨週轉天數（天）[3]=103.8` | days | 103.8 | 103.8000 | 0.0000 | `report_metrics::working_capital_days.2026Q3_standalone_avg.dio_days` | EXACT_MATCH |
| L0 | `fig4:金額（億元人民幣）[1]=1969.0` | amount_yi | 1969 | 1969.0000 | 0.0000 | `report_metrics::cash_and_debt.2026Q3.mda_reported_cash_reserve_k`（千→億） | EXACT_MATCH |
| L0 | `fig5:核心利潤獲現率（倍）[0]=1.47` | pct | 1.47 | 1.4700 | 0.0000 | `report_metrics::income_quality.2025_9M.admin_ratio_pct` | EXACT_MATCH |
| L0 | `fig5:核心利潤獲現率（倍）[1]=1.03` | pct | 1.03 | 1.0300 | 0.0000 | `report_metrics::income_quality.2024FY.sbc_share_of_rev_pct` | EXACT_MATCH |
| L0 | `fig5:核心利潤獲現率（倍）[2]=0.21` | pct | 0.21 | 0.2100 | 0.0000 | `report_metrics::segments.2026Q2_standalone.other_aiot.gm_pct` | EXACT_MATCH |
| L0 | `fig6:年末／現價市賬率（倍）[3]=4.22` | pct | 4.22 | 4.2200 | 0.0000 | `report_metrics::forensic_extras.module_8h_ar_ageing_forensic.2026Q3.over_1y_share_pct` | EXACT_MATCH |
| L0 | `fig6:年末／現價市賬率（倍）[5]=2.0` | pct | 2 | 1.9900 | 0.0100 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_margin_pct` | EXACT_MATCH |
| L0 | `fig6:每股價格／情景目標價（港元）[0]=20.92` | pct | 20.92 | 20.9200 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L7 | `589 億` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L7 | `230.3 億元` | amount_yi | 230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L17 | `5,340.1 億元` | amount_yi | 5340.1 | 5340.1129 | 0.0129 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | ROUNDED_MATCH |
| L17 | `12 億` | amount_yi | 12 | 11.9860 | 0.0140 | `report_metrics::income_quality.2026Q3_standalone.finance_income_k`（千→億） | ROUNDED_MATCH |
| L19 | `230.3 億元` | amount_yi | 230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L19 | `15 億元` | amount_yi | 15 | 14.8978 | 0.1022 | `report_metrics::income_quality.2025Q3_standalone.finance_income_k`（千→億） | ROUNDED_MATCH |
| L24 | `3,153.0 億` | amount_yi | 3153 | 3153.0275 | 0.0275 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L25 | `180.6 億` | amount_yi | 180.6 | 180.6111 | 0.0111 | `report_metrics::income_quality.2026_9M.net_profit_parent_k`（千→億） | ROUNDED_MATCH |
| L25 | `73.3 億` | amount_yi | 73.3 | 73.3267 | 0.0267 | `report_metrics::income_quality.2026_9M.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L26 | `230.3 億` | amount_yi | 230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L26 | `209.8 億` | amount_yi | 209.8 | -209.8427 | 0.0427 | `verified_metrics::periods_verified[2026Q3].scale_yi.ocf` | ROUNDED_MATCH |
| L26 | `589.0 億` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L26 | `53.1%` | pct | 53.1 | 53.0700 | 0.0300 | `verified_metrics::periods_verified[2024FY].ratios.debt_to_asset_pct` | ROUNDED_MATCH |
| L27 | `2,051.6 億` | amount_yi | 2051.6 | 2051.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_and_wm_k`（千→億） | ROUNDED_MATCH |
| L36 | `1.0 倍` | multiple | 1 | 1.0300 | 0.0300 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_cash_realization_x` | ROUNDED_MATCH |
| L45 | `3,153.0 億元` | amount_yi | 3153 | 3153.0275 | 0.0275 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L45 | `650.3 億元` | amount_yi | 650.3 | 650.3355 | 0.0355 | `report_metrics::segments.2026_9M.total.gp_k`（千→億） | ROUNDED_MATCH |
| L49 | `122.6（表列億）` | amount_yi | 122.6 | 122.6149 | 0.0149 | `raw_extracted::periods[2024FY].balance_sheet.loan_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L50 | `831.1（表列億）` | amount_yi | 831.1 | 831.1243 | 0.0243 | `report_metrics::segments.2026_9M.iot.rev_k`（千→億） | ROUNDED_MATCH |
| L50 | `183.8（表列億）` | amount_yi | 183.8 | 183.7796 | 0.0204 | `report_metrics::segments.2026_9M.iot.gp_k`（千→億） | ROUNDED_MATCH |
| L51 | `279.6（表列億）` | amount_yi | 279.6 | 279.6224 | 0.0224 | `report_metrics::segments.2026_9M.internet.rev_k`（千→億） | ROUNDED_MATCH |
| L52 | `686.4（表列億）` | amount_yi | 686.4 | 686.4382 | 0.0382 | `report_metrics::segments.2026_9M.ev_ai.rev_k`（千→億） | ROUNDED_MATCH |
| L53 | `2,466.6（表列億）` | amount_yi | 2466.6 | 2466.5893 | 0.0107 | `report_metrics::segments.2026_9M.phone_aiot.rev_k`（千→億） | ROUNDED_MATCH |
| L53 | `516.6（表列億）` | amount_yi | 516.6 | 516.6264 | 0.0264 | `report_metrics::segments.2026_9M.phone_aiot.gp_k`（千→億） | ROUNDED_MATCH |
| L53 | `36.1 億元` | amount_yi | 36.1 | 36.1361 | 0.0361 | `report_metrics::segments.2026_9M.other_aiot.rev_k`（千→億） | ROUNDED_MATCH |
| L53 | `-0.9 億` | amount_yi | -0.9 | -0.9380 | 0.0380 | `report_metrics::segments.2026_9M.other_aiot.gp_k`（千→億） | ROUNDED_MATCH |
| L61 | `+16.2%` | pct | 16.2 | 16.1700 | 0.0300 | `report_metrics::income_quality.2024FY.effective_tax_rate_pct` | ROUNDED_MATCH |
| L66 | `180.6 億元` | amount_yi | 180.6 | 180.6111 | 0.0111 | `report_metrics::income_quality.2026_9M.net_profit_parent_k`（千→億） | ROUNDED_MATCH |
| L66 | `21.4 億` | amount_yi | 21.4 | 21.3635 | 0.0365 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L79 | `-19.7 億` | amount_yi | -19.7 | -19.7260 | 0.0260 | `report_metrics::income_quality.2026Q3_standalone.net_finance_income_k`（千→億） | ROUNDED_MATCH |
| L89 | `274.3 億元` | amount_yi | 274.3 | 274.2824 | 0.0176 | `raw_extracted::periods[2026Q3].income_statement.rd_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L89 | `370.3 億元` | amount_yi | 370.3 | 370.2598 | 0.0402 | `report_metrics::income_quality.2026Q3_TTM.rd_expenses_k`（千→億） | ROUNDED_MATCH |
| L89 | `105.2 億元` | amount_yi | 105.2 | 105.2326 | 0.0326 | `report_metrics::income_quality.2026Q3_TTM.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L92 | `73.3 億元` | amount_yi | 73.3 | 73.3267 | 0.0267 | `report_metrics::income_quality.2026_9M.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L92 | `227.5 億元` | amount_yi | 227.5 | 227.5476 | 0.0476 | `verified_metrics::periods_verified[2026Q3].scale_yi.operating_profit` | ROUNDED_MATCH |
| L92 | `109.8 億元` | amount_yi | 109.8 | 109.8141 | 0.0141 | `report_metrics::income_quality.2026_9M.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L92 | `38.4 億元` | amount_yi | 38.4 | 38.4220 | 0.0220 | `report_metrics::cash_flow_detail.2026Q2_standalone.ocf_m`（百萬→億） | ROUNDED_MATCH |
| L92 | `-19.7 億元` | amount_yi | -19.7 | -19.7260 | 0.0260 | `report_metrics::income_quality.2026Q3_standalone.net_finance_income_k`（千→億） | ROUNDED_MATCH |
| L93 | `1,012.0 億元` | amount_yi | 1012 | 1012.0221 | 0.0221 | `report_metrics::forensic_extras.module_8d_fv_hierarchy.2026H1.total_fv_assets_l3_k`（千→億） | ROUNDED_MATCH |
| L93 | `7.0 億元` | amount_yi | 7 | 6.9516 | 0.0484 | `report_metrics::income_quality.2026Q2_standalone.net_finance_income_k`（千→億） | ROUNDED_MATCH |
| L93 | `42.3 億元` | amount_yi | 42.3 | 42.3327 | 0.0327 | `raw_extracted::periods[2026Q3].notes.fund_investor_fv_change_non_ifrs_9m_k`（原表×1000→億） | ROUNDED_MATCH |
| L93 | `13 億元` | amount_yi | 13 | 12.8810 | 0.1190 | `report_metrics::income_quality.2026Q2_standalone.finance_income_k`（千→億） | ROUNDED_MATCH |
| L94 | `171.8 億元` | amount_yi | 171.8 | 171.7506 | 0.0494 | `raw_extracted::periods[2026Q3].notes.non_ifrs_adjusted_net_profit_k`（原表×1000→億） | ROUNDED_MATCH |
| L94 | `5%` | pct | 5 | 4.9200 | 0.0800 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.parent_cash_share_pct` | ROUNDED_MATCH |
| L100 | `5,340.1 億元` | amount_yi | 5340.1 | 5340.1129 | 0.0129 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | ROUNDED_MATCH |
| L100 | `341.2 億元` | amount_yi | 341.2 | 341.1537 | 0.0463 | `report_metrics::segments.2024FY.internet.rev_k`（千→億） | ROUNDED_MATCH |
| L100 | `1,083.0 億元` | amount_yi | 1083 | 1083.0406 | 0.0406 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | ROUNDED_MATCH |
| L100 | `466.9 億元` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L103 | `5,340.1 億元` | amount_yi | 5340.1 | 5340.1129 | 0.0129 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | ROUNDED_MATCH |
| L103 | `2,051.6 億元` | amount_yi | 2051.6 | 2051.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_and_wm_k`（千→億） | ROUNDED_MATCH |
| L103 | `17.0 億元` | amount_yi | 17 | 17.0193 | 0.0193 | `raw_extracted::periods[2026H1].notes.ap_ageing_k.over_2y`（原表×1000→億） | ROUNDED_MATCH |
| L103 | `1,083.0 億元` | amount_yi | 1083 | 1083.0406 | 0.0406 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | ROUNDED_MATCH |
| L103 | `466.9 億元` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L123 | `1,083.0 億元` | amount_yi | 1083 | 1083.0406 | 0.0406 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | ROUNDED_MATCH |
| L123 | `239.7 億` | amount_yi | 239.7 | 239.7442 | 0.0442 | `report_metrics::inventory_analysis.2025FY.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L123 | `589.0 億` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L123 | `500.9 億` | amount_yi | 500.9 | 500.9476 | 0.0476 | `report_metrics::inventory_analysis.2025FY.finished_goods_k`（千→億） | ROUNDED_MATCH |
| L123 | `418.8 億` | amount_yi | 418.8 | 418.8343 | 0.0343 | `report_metrics::inventory_analysis.2026Q3.finished_goods_k`（千→億） | ROUNDED_MATCH |
| L123 | `102.7 億元` | amount_yi | 102.7 | 102.6809 | 0.0191 | `raw_extracted::periods[2026Q3].notes.inventory_by_segment_k.新能源汽車及AI等創新業務`（原表×1000→億） | ROUNDED_MATCH |
| L123 | `980.4 億元` | amount_yi | 980.4 | 980.3597 | 0.0403 | `raw_extracted::periods[2026Q3].notes.inventory_by_segment_k.手機×AIoT`（原表×1000→億） | ROUNDED_MATCH |
| L124 | `36.3 億` | amount_yi | 36.3 | 36.3113 | 0.0113 | `raw_extracted::periods[2026Q3].notes.warranty_expense_k`（原表×1000→億） | ROUNDED_MATCH |
| L125 | `589 億元` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L125 | `4 倍` | multiple | 4 | 4.4400 | 0.4400 | `report_metrics::forensic_extras.module_8i_sbc_overhang.buyback_to_new_grant_ratio_h1_x` | ROUNDED_MATCH |
| L128 | `466.9 億元` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L128 | `40.4%` | pct | 40.4 | 40.3800 | 0.0200 | `report_metrics::forensic_extras.module_8g_ppe_age_and_capex_da.2026H1.cip_to_fixed_assets_net_pct` | ROUNDED_MATCH |
| L129 | `466.9 億元` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L130 | `341.7 億元` | amount_yi | 341.7 | 341.6771 | 0.0229 | `raw_extracted::periods[2026H1].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L130 | `87.2 億` | amount_yi | 87.2 | 87.2154 | 0.0154 | `report_metrics::segments.2025Q2_standalone.iot.gp_k`（千→億） | ROUNDED_MATCH |
| L131 | `125 億元` | amount_yi | 125 | 124.8785 | 0.1215 | `report_metrics::segments.2026H1.iot.gp_k`（千→億） | ROUNDED_MATCH |
| L132 | `466.9 億元` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L132 | `30 億元` | amount_yi | 30 | 30.0239 | 0.0239 | `report_metrics::inventory_analysis.2025FY.impairment_provision_k`（千→億） | ROUNDED_MATCH |
| L132 | `35%` | pct | 35 | 35.4200 | 0.4200 | `report_metrics::segments.2025Q3_standalone.region.row_share_pct` | ROUNDED_MATCH |
| L136 | `82.6 億` | amount_yi | 82.6 | 82.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L136 | `42.3 億` | amount_yi | 42.3 | 42.3327 | 0.0327 | `raw_extracted::periods[2026Q3].notes.fund_investor_fv_change_non_ifrs_9m_k`（原表×1000→億） | ROUNDED_MATCH |
| L138 | `82.6 億元` | amount_yi | 82.6 | 82.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L139 | `2,051.6 億元` | amount_yi | 2051.6 | 2051.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_and_wm_k`（千→億） | ROUNDED_MATCH |
| L139 | `384.4 億` | amount_yi | 384.4 | 384.4297 | 0.0297 | `report_metrics::cash_and_debt.2026Q3.cash_and_equivalents_k`（千→億） | ROUNDED_MATCH |
| L139 | `42.3 億` | amount_yi | 42.3 | 42.3327 | 0.0327 | `raw_extracted::periods[2026Q3].notes.fund_investor_fv_change_non_ifrs_9m_k`（原表×1000→億） | ROUNDED_MATCH |
| L139 | `565.4 億` | amount_yi | 565.4 | 565.3745 | 0.0255 | `raw_extracted::periods[2026Q3].balance_sheet.term_bank_deposits_current`（原表×1000→億） | ROUNDED_MATCH |
| L139 | `563.2 億` | amount_yi | 563.2 | 563.2458 | 0.0458 | `report_metrics::cash_and_debt.2026Q3.term_deposits_non_current_k`（千→億） | ROUNDED_MATCH |
| L139 | `123.2 億` | amount_yi | 123.2 | 123.2176 | 0.0176 | `report_metrics::cash_and_debt.2026Q3.short_term_investments_fvtpl_fvoci_k`（千→億） | ROUNDED_MATCH |
| L139 | `175.2 億` | amount_yi | 175.2 | 175.1677 | 0.0323 | `report_metrics::cash_and_debt.2026Q3.amortized_cost_investments_k`（千→億） | ROUNDED_MATCH |
| L139 | `197.9 億` | amount_yi | 197.9 | 197.8707 | 0.0293 | `raw_extracted::periods[2026Q3].notes.fvtpl_lt_breakdown_k.wealth_management`（原表×1000→億） | ROUNDED_MATCH |
| L139 | `82.6 億元` | amount_yi | 82.6 | 82.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L139 | `66.9 億` | amount_yi | 66.9 | 66.8876 | 0.0124 | `report_metrics::cash_and_debt.2025FY.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L139 | `81.7 億` | amount_yi | 81.7 | 81.7114 | 0.0114 | `report_metrics::cash_and_debt.2026H1.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L141 | `2,616.2 億元` | amount_yi | 2616.2 | 2616.1681 | 0.0319 | `raw_extracted::periods[2026Q3].balance_sheet.total_liabilities`（原表×1000→億） | ROUNDED_MATCH |
| L142 | `454.5 億元` | amount_yi | 454.5 | 454.5371 | 0.0371 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | ROUNDED_MATCH |
| L142 | `175.5 億` | amount_yi | 175.5 | 175.4710 | 0.0290 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_st_ibd` | ROUNDED_MATCH |
| L142 | `279.1 億` | amount_yi | 279.1 | 279.0661 | 0.0339 | `report_metrics::cash_and_debt.2026Q3.borrowings_lt_k`（千→億） | ROUNDED_MATCH |
| L142 | `142.3 億` | amount_yi | 142.3 | 142.3216 | 0.0216 | `raw_extracted::periods[2026H1].notes.investor_liabilities_non_current_k`（原表×1000→億） | ROUNDED_MATCH |
| L143 | `1,135.9 億元` | amount_yi | 1135.9 | 1135.8878 | 0.0122 | `report_metrics::balance_sheet_restructure.2026Q3.accounts_payable_k`（千→億） | ROUNDED_MATCH |
| L143 | `181.1 億元` | amount_yi | 181.1 | 181.0778 | 0.0222 | `raw_extracted::periods[2026Q3].balance_sheet.contract_liabilities`（原表×1000→億） | ROUNDED_MATCH |
| L143 | `65%` | pct | 65 | -65.0500 | 0.0500 | `report_metrics::forensic_extras.other_income_forensic.2026Q3_yoy_pct` | ROUNDED_MATCH |
| L144 | `175 億元` | amount_yi | 175 | 175.1677 | 0.1677 | `report_metrics::cash_and_debt.2026Q3.amortized_cost_investments_k`（千→億） | ROUNDED_MATCH |
| L148 | `42.3 億` | amount_yi | 42.3 | 42.3327 | 0.0327 | `raw_extracted::periods[2026Q3].notes.fund_investor_fv_change_non_ifrs_9m_k`（原表×1000→億） | ROUNDED_MATCH |
| L148 | `454.5 億` | amount_yi | 454.5 | 454.5371 | 0.0371 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | ROUNDED_MATCH |
| L153 | `454.5 億` | amount_yi | 454.5 | 454.5371 | 0.0371 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | ROUNDED_MATCH |
| L153 | `30%` | pct | 30 | 29.8700 | 0.1300 | `report_metrics::income_quality.2026Q1_standalone.sbc_share_of_npp_pct` | ROUNDED_MATCH |
| L155 | `17.0 億元` | amount_yi | 17 | 17.0193 | 0.0193 | `raw_extracted::periods[2026H1].notes.ap_ageing_k.over_2y`（原表×1000→億） | ROUNDED_MATCH |
| L156 | `1,083.0 億` | amount_yi | 1083 | 1083.0406 | 0.0406 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | ROUNDED_MATCH |
| L156 | `53.1%` | pct | 53.1 | 53.0700 | 0.0300 | `verified_metrics::periods_verified[2024FY].ratios.debt_to_asset_pct` | ROUNDED_MATCH |
| L157 | `466.9 億` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L157 | `+36.6%` | pct | 36.6 | 36.6400 | 0.0400 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.q3_vs_h1_jump_pct` | ROUNDED_MATCH |
| L157 | `78.7%` | pct | 78.7 | 78.7300 | 0.0300 | `report_metrics::forensic_extras.module_8h_prepayments_other_ar.2026H1_breakdown.associates_vs_fy25_pct` | ROUNDED_MATCH |
| L168 | `230.3 億元` | amount_yi | 230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L170 | `341 億` | amount_yi | 341 | 341.1537 | 0.1537 | `report_metrics::segments.2024FY.internet.rev_k`（千→億） | ROUNDED_MATCH |
| L170 | `230 億` | amount_yi | 230 | 229.6880 | 0.3120 | `verified_metrics::periods_verified[2025H1].scale_yi.free_cash_flow` | ROUNDED_MATCH |
| L174 | `254 億` | amount_yi | 254 | 254.0591 | 0.0591 | `report_metrics::segments.2025Q1_standalone.total.gp_k`（千→億） | ROUNDED_MATCH |
| L179 | `1.0 倍` | multiple | 1 | 1.0300 | 0.0300 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_cash_realization_x` | ROUNDED_MATCH |
| L182 | `-209.8 億` | amount_yi | -209.8 | -209.8427 | 0.0427 | `verified_metrics::periods_verified[2026Q3].scale_yi.ocf` | ROUNDED_MATCH |
| L187 | `482.7 億` | amount_yi | 482.7 | 482.7328 | 0.0328 | `report_metrics::parent_analysis.2025FY.parent_subsidiaries_inv_k`（千→億） | ROUNDED_MATCH |
| L187 | `555.8 億` | amount_yi | 555.8 | 555.8379 | 0.0379 | `report_metrics::parent_analysis.2025FY.parent_prepay_other_rec_k`（千→億） | ROUNDED_MATCH |
| L188 | `1,126.6 億元` | amount_yi | 1126.6 | 1126.6188 | 0.0188 | `raw_extracted::periods[2025FY].notes.mainland_china_cash_controlled_k`（原表×1000→億） | ROUNDED_MATCH |
| L188 | `5%` | pct | 5 | 4.9200 | 0.0800 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.parent_cash_share_pct` | ROUNDED_MATCH |
| L192 | `46.7 億元` | amount_yi | 46.7 | 46.6891 | 0.0109 | `report_metrics::income_quality.2026Q3_TTM.sbc_expense_k`（千→億） | ROUNDED_MATCH |
| L192 | `171.8 億` | amount_yi | 171.8 | 171.7506 | 0.0494 | `raw_extracted::periods[2026Q3].notes.non_ifrs_adjusted_net_profit_k`（原表×1000→億） | ROUNDED_MATCH |
| L192 | `188.6 億元` | amount_yi | 188.6 | 188.6125 | 0.0125 | `report_metrics::income_quality.2026Q1_standalone.total_opex_k`（千→億） | ROUNDED_MATCH |
| L193 | `131.1 億港元` | amount_yi | 131.1 | 131.0613 | 0.0387 | `report_metrics::sbc_and_buyback.2026_9M_to_lpd_buyback_hkd_m`（百萬→億） | ROUNDED_MATCH |
| L193 | `200 億港元` | amount_yi | 200 | 200.0867 | 0.0867 | `report_metrics::five_year.2023.op_k`（千→億） | ROUNDED_MATCH |
| L206 | `46.7 億` | amount_yi | 46.7 | 46.6891 | 0.0109 | `report_metrics::income_quality.2026Q3_TTM.sbc_expense_k`（千→億） | ROUNDED_MATCH |
| L209 | `25%` | pct | 25 | 24.9700 | 0.0300 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | ROUNDED_MATCH |
| L209 | `30%` | pct | 30 | 29.8700 | 0.1300 | `report_metrics::income_quality.2026Q1_standalone.sbc_share_of_npp_pct` | ROUNDED_MATCH |
| L215 | `11%` | pct | 11 | 11.0800 | 0.0800 | `report_metrics::segments.2025Q3_standalone.smartphone.gm_pct` | ROUNDED_MATCH |
| L215 | `15%` | pct | 15 | 15.0400 | 0.0400 | `report_metrics::income_quality.2024FY.opex_ratio_pct` | ROUNDED_MATCH |
| L215 | `18%` | pct | 18 | 17.9600 | 0.0400 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2025FY.roce_accounting_op_pct` | ROUNDED_MATCH |
| L233 | `542 億` | amount_yi | 542 | 541.7498 | 0.2502 | `report_metrics::segments.2025H1.iot.cost_k`（千→億） | ROUNDED_MATCH |
| L233 | `70%` | pct | 70 | 69.9100 | 0.0900 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2024FY.cat2_share_of_liab_pct` | ROUNDED_MATCH |
| L234 | `142.3 億` | amount_yi | 142.3 | 142.3216 | 0.0216 | `raw_extracted::periods[2026H1].notes.investor_liabilities_non_current_k`（原表×1000→億） | ROUNDED_MATCH |
| L235 | `210 億` | amount_yi | 210 | -209.8427 | 0.1573 | `raw_extracted::periods[2026Q3].cash_flow.ocf`（原表×1000→億） | ROUNDED_MATCH |
| L235 | `9%` | pct | 9 | 8.9700 | 0.0300 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.other_income_share_of_op_pct` | ROUNDED_MATCH |
| L235 | `9.5%` | pct | 9.5 | 9.4800 | 0.0200 | `report_metrics::forensic_extras.module_8_roce_rote_rd_restatement.2026Q3_TTM.rote_ex_all_intangibles_pct` | ROUNDED_MATCH |
| L236 | `260 億` | amount_yi | 260 | 260.2866 | 0.2866 | `report_metrics::five_year.2021.op_k`（千→億） | ROUNDED_MATCH |
| L247 | `33%` | pct | 33 | 32.9700 | 0.0300 | `report_metrics::segments.2025H1.region.row_share_pct` | ROUNDED_MATCH |
| L248 | `33%` | pct | 33 | 32.9700 | 0.0300 | `report_metrics::segments.2025H1.region.row_share_pct` | ROUNDED_MATCH |
| L250 | `13%` | pct | 13 | 12.9800 | 0.0200 | `report_metrics::forensic_extras.module_8f_liabilities_3way.2024FY.cat1_broad_share_of_assets_pct` | ROUNDED_MATCH |
| L253 | `82 億` | amount_yi | 82 | 81.7114 | 0.2886 | `report_metrics::cash_and_debt.2026H1.cash_reserve_caliber_diff_k`（千→億） | ROUNDED_MATCH |
| L258 | `200 億` | amount_yi | 200 | 200.0867 | 0.0867 | `report_metrics::five_year.2023.op_k`（千→億） | ROUNDED_MATCH |
| L259 | `5 億美元` | amount_yi | 5 | 5.1246 | 0.1246 | `report_metrics::income_quality.2025Q2_standalone.finance_cost_k`（千→億） | ROUNDED_MATCH |
| L263 | `6.8 億美元` | amount_yi | 6.8 | 6.8416 | 0.0416 | `raw_extracted::periods[2025H1].income_statement.interest_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L272 | `21.4 億元` | amount_yi | 21.4 | 21.3635 | 0.0365 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L272 | `230.3 億元` | amount_yi | 230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L272 | `589.0 億元` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L272 | `466.9 億` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L279 | `-230.3 億` | amount_yi | -230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L279 | `50 億元` | amount_yi | 50 | 50.0543 | 0.0543 | `report_metrics::income_quality.2025_9M.admin_expenses_k`（千→億） | ROUNDED_MATCH |
| L279 | `15%` | pct | 15 | 15.0400 | 0.0400 | `report_metrics::income_quality.2024FY.opex_ratio_pct` | ROUNDED_MATCH |
| L280 | `15 億元` | amount_yi | 15 | 14.8978 | 0.1022 | `report_metrics::income_quality.2025Q3_standalone.finance_income_k`（千→億） | ROUNDED_MATCH |
| L280 | `11%` | pct | 11 | 11.0800 | 0.0800 | `report_metrics::segments.2025Q3_standalone.smartphone.gm_pct` | ROUNDED_MATCH |
| L281 | `30%` | pct | 30 | 29.8700 | 0.1300 | `report_metrics::income_quality.2026Q1_standalone.sbc_share_of_npp_pct` | ROUNDED_MATCH |
| L282 | `589 億` | amount_yi | 589 | 589.0347 | 0.0347 | `report_metrics::inventory_analysis.2026Q3.raw_materials_k`（千→億） | ROUNDED_MATCH |
| L282 | `3.5%` | pct | 3.5 | 3.4800 | 0.0200 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | ROUNDED_MATCH |
| L298 | `2,051.6 億` | amount_yi | 2051.6 | 2051.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_and_wm_k`（千→億） | ROUNDED_MATCH |
| L298 | `1,083.0 億` | amount_yi | 1083 | 1083.0406 | 0.0406 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | ROUNDED_MATCH |
| L298 | `466.9 億` | amount_yi | 466.9 | 466.8630 | 0.0370 | `raw_extracted::periods[2026Q3].balance_sheet.other_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L300 | `-230.3 億` | amount_yi | -230.3 | -230.3440 | 0.0440 | `report_metrics::cash_flow_detail.2026Q3_standalone.ocf_reported_m`（百萬→億） | ROUNDED_MATCH |
| L301 | `12 億` | amount_yi | 12 | 11.9860 | 0.0140 | `report_metrics::income_quality.2026Q3_standalone.finance_income_k`（千→億） | ROUNDED_MATCH |
| L337 | `482.7 億` | amount_yi | 482.7 | 482.7328 | 0.0328 | `report_metrics::parent_analysis.2025FY.parent_subsidiaries_inv_k`（千→億） | ROUNDED_MATCH |
| L337 | `555.8 億` | amount_yi | 555.8 | 555.8379 | 0.0379 | `report_metrics::parent_analysis.2025FY.parent_prepay_other_rec_k`（千→億） | ROUNDED_MATCH |
| L337 | `52.3 億元` | amount_yi | 52.3 | 52.2553 | 0.0447 | `raw_extracted::periods[2025FY].parent_balance_sheet.total_liabilities`（原表×1000→億） | ROUNDED_MATCH |
| L337 | `1,007.5 億元` | amount_yi | 1007.5 | 1007.4522 | 0.0478 | `raw_extracted::periods[2025FY].parent_balance_sheet.total_equity`（原表×1000→億） | ROUNDED_MATCH |
| L357 | `200 億` | amount_yi | 200 | 200.0867 | 0.0867 | `report_metrics::five_year.2023.op_k`（千→億） | ROUNDED_MATCH |
| L357 | `275 億` | amount_yi | 275 | 275.4053 | 0.4053 | `verified_metrics::periods_verified[2025FY].scale_yi.core_profit_int_only` | ROUNDED_MATCH |
| L359 | `109.8 億` | amount_yi | 109.8 | 109.8141 | 0.0141 | `report_metrics::income_quality.2026_9M.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L359 | `11%` | pct | 11 | 11.0800 | 0.0800 | `report_metrics::segments.2025Q3_standalone.smartphone.gm_pct` | ROUNDED_MATCH |
| L359 | `11%` | pct | 11 | 11.0800 | 0.0800 | `report_metrics::segments.2025Q3_standalone.smartphone.gm_pct` | ROUNDED_MATCH |
| L0 | `fig1:收入（億元人民幣）[1]=831.1` | amount_yi | 831.1 | 831.1243 | 0.0243 | `report_metrics::segments.2026_9M.iot.rev_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig1:收入（億元人民幣）[2]=279.6` | amount_yi | 279.6 | 279.6224 | 0.0224 | `report_metrics::segments.2026_9M.internet.rev_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig1:收入（億元人民幣）[3]=686.4` | amount_yi | 686.4 | 686.4382 | 0.0382 | `report_metrics::segments.2026_9M.ev_ai.rev_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig1:毛利（億元人民幣）[0]=122.6` | amount_yi | 122.6 | 122.6149 | 0.0149 | `raw_extracted::periods[2024FY].balance_sheet.loan_receivables`（原表×1000→億） | ROUNDED_MATCH |
| L0 | `fig1:毛利（億元人民幣）[1]=183.8` | amount_yi | 183.8 | 183.7796 | 0.0204 | `report_metrics::segments.2026_9M.iot.gp_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[0]=99.6` | amount_yi | 99.6 | 99.6429 | 0.0429 | `report_metrics::income_quality.2025Q1_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[1]=89.3` | amount_yi | 89.3 | 89.3247 | 0.0247 | `report_metrics::income_quality.2025Q2_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[2]=67.2` | amount_yi | 67.2 | 67.1894 | 0.0106 | `report_metrics::income_quality.2025Q3_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[4]=29.5` | amount_yi | 29.5 | 29.4887 | 0.0113 | `report_metrics::income_quality.2026Q1_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[5]=22.5` | amount_yi | 22.5 | 22.4745 | 0.0255 | `report_metrics::income_quality.2026Q2_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:純經營核心利潤（億元）[6]=21.4` | amount_yi | 21.4 | 21.3635 | 0.0365 | `report_metrics::income_quality.2026Q3_standalone.pure_operating_core_profit_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[0]=28.3` | amount_yi | 28.3 | 28.3272 | 0.0272 | `report_metrics::inventory_analysis.2026H1.impairment_provision_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[1]=33.6` | amount_yi | 33.6 | 33.6350 | 0.0350 | `report_metrics::income_quality.2025Q2_standalone.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[2]=54.8` | amount_yi | 54.8 | 54.8316 | 0.0316 | `report_metrics::income_quality.2025Q3_standalone.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[4]=8.5` | amount_yi | 8.5 | 8.5145 | 0.0145 | `raw_extracted::periods[2024FY].notes.ar_ageing_gross_k.3_6m`（原表×1000→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[5]=64.6` | amount_yi | 64.6 | 64.5766 | 0.0234 | `report_metrics::income_quality.2026Q2_standalone.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig2:投資公允價值變動收益（億元）[6]=36.8` | amount_yi | 36.8 | 36.7524 | 0.0476 | `report_metrics::income_quality.2026Q3_standalone.fv_change_fvtpl_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig4:金額（億元人民幣）[0]=2051.6` | amount_yi | 2051.6 | 2051.6473 | 0.0473 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_and_wm_k`（千→億） | ROUNDED_MATCH |
| L0 | `fig4:金額（億元人民幣）[2]=454.5` | amount_yi | 454.5 | 454.5371 | 0.0371 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | ROUNDED_MATCH |
| L0 | `fig5:經營現金流淨額（億元）[3]=38.4` | pct | 38.4 | 38.4200 | 0.0200 | `report_metrics::cash_and_debt.2026Q3.bs_broad_cash_to_assets_pct` | ROUNDED_MATCH |
| L0 | `fig6:每股價格／情景目標價（港元）[1]=24.7` | pct | 24.7 | 24.6600 | 0.0400 | `report_metrics::balance_sheet_restructure.2026Q3.op_liab_upstream_pct` | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L7 | `1,500 億元` | amount_yi | 1500 | conclusion: 手握逾 1,500 億元淨現金厚底子與 135.7 億港元創紀錄回購托底，且 10–11 月汽車月交付重返 5 萬輛 |
| L7 | `135.7 億港元` | amount_yi | 135.7 | conclusion: 手握逾 1,500 億元淨現金厚底子與 135.7 億港元創紀錄回購托底，且 10–11 月汽車月交付重返 5 萬輛 |
| L13 | `23.14 倍` | multiple | 23.14 | valuation: 現價中性偏穩（市賬率 2.00 倍／經調整市盈率 23.14 倍／純核心市盈率 51.73 倍） |
| L13 | `51.73 倍` | multiple | 51.73 | valuation: 現價中性偏穩（市賬率 2.00 倍／經調整市盈率 23.14 倍／純核心市盈率 51.73 倍） |
| L19 | `1,504.4 億元` | amount_yi | 1504.4 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：歷經年內回撤 37.0% 後，現價 24. |
| L19 | `135.7 億港元` | amount_yi | 135.7 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：歷經年內回撤 37.0% 後，現價 24. |
| L19 | `51.73 倍` | multiple | 51.73 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：歷經年內回撤 37.0% 後，現價 24. |
| L27 | `1,197.9 億` | amount_yi | 1197.9 | \| 綠 \| 家底厚不厚（2026 年 9 月底現金） \| ¥1,969.0 億 \| 管理層現金儲備口徑（報表廣義 2,051.6 億 |
| L28 | `HK$135.7 億` | amount_yi | 135.7 | \| 綠 \| 股東回報（2026 年至 12 月 11 日） \| 回購 HK$135.7 億 \| 零派息純回購，年內回購額創歷史新高（ |
| L29 | `6,358.1 億港元` | amount_yi | 6358.1 | \| 橙 \| 現在貴不貴（12 月 22 日收市） \| 2.00 倍市賬率 \| 修復同股不同權股本後市值 6,358.1 億港元；經調 |
| L29 | `23.14 倍` | multiple | 23.14 | \| 橙 \| 現在貴不貴（12 月 22 日收市） \| 2.00 倍市賬率 \| 修復同股不同權股本後市值 6,358.1 億港元；經調 |
| L45 | `-2.12pp` | pct | -2.12 | **先看大盤結構：「低毛利硬件獲客＋高毛利互聯網變現＋汽車打開第二曲線」。** 2026 年首九個月，小米錄得總收入 **3,153.0 億 |
| L60 | `-3.09pp` | pct | -3.09 | - **手機業務「少賣機、賣貴機，單部毛利反升」**：面對存儲晶片（DRAM 與 NAND）過去一年大幅漲價，小米主動收縮低端走量機型。20 |
| L81 | `32.4 億股` | shares_yi | 32.4 | \| **非國際準則經調整淨利潤** \| 272.3 \| 391.7 \| 328.2 \| **171.8** \| **235.2* |
| L89 | `161.5 億元` | amount_yi | 161.5 | 2026 年首九個月，小米研發開支逆勢同比大增 **+16.55%** 至 **274.3 億元**（佔收入比例由 2025 全年 **7. |
| L93 | `972.6 億元` | amount_yi | 972.6 | - **機理**：穿透 2026 中期報告附註 3.3（第 71–76 頁）與第三季業績公告（第 25、30 頁），小米透過產業基金投資了逾 |
| L93 | `30.8 億元` | amount_yi | 30.8 | - **機理**：穿透 2026 中期報告附註 3.3（第 71–76 頁）與第三季業績公告（第 25、30 頁），小米透過產業基金投資了逾 |
| L94 | `32.1 億元` | amount_yi | 32.1 | - **正反兩解**：正面看，小米早年佈局國產芯片與汽車供應鏈的生態投資確實帶來豐厚回報，且經調整淨利潤（171.8 億元）已主動同時剔除投 |
| L95 | `139.4 億元` | amount_yi | 139.4 | - **下期驗證**：追蹤純經營核心利潤率能否由第三季 **1.99%** 回升至 **4.0%** 以上，以及非國際準則經調整淨利潤在扣除 |
| L103 | `+273.1 億元` | amount_yi | 273.1 | 依張氏資產負債表重構框架，截至 2026 年 9 月底，小米總資產 **5,340.1 億元** 中，純經營資產佔 **46.76%（2,4 |
| L103 | `+129.6 億元` | amount_yi | 129.6 | 依張氏資產負債表重構框架，截至 2026 年 9 月底，小米總資產 **5,340.1 億元** 中，純經營資產佔 **46.76%（2,4 |
| L110 | `60.3 億` | amount_yi | 60.3 | \| 存貨跌價準備覆蓋率 \| 3.81% \| 3.57% \| 3.23% \| **2.29%** \| 首九個月實提 60.3 億（ |
| L114 | `30.5 天` | days | 30.5 | \| **現金循環週期（CCC）** \| **-30.5 天** \| **-21.7 天** \| **-19.5 天** \| **- |
| L114 | `21.7 天` | days | 21.7 | \| **現金循環週期（CCC）** \| **-30.5 天** \| **-21.7 天** \| **-19.5 天** \| **- |
| L114 | `19.5 天` | days | 19.5 | \| **現金循環週期（CCC）** \| **-30.5 天** \| **-21.7 天** \| **-19.5 天** \| **- |
| L114 | `4.1 天` | days | 4.1 | \| **現金循環週期（CCC）** \| **-30.5 天** \| **-21.7 天** \| **-19.5 天** \| **- |
| L123 | `21.7 天` | days | 21.7 | - **現象**：存貨淨額突破千億大關至 **1,083.0 億元**，存貨週轉天數由去年平均 **73.7 天** 拉長至第三季 **10 |
| L123 | `4.1 天` | days | 4.1 | - **現象**：存貨淨額突破千億大關至 **1,083.0 億元**，存貨週轉天數由去年平均 **73.7 天** 拉長至第三季 **10 |
| L124 | `60.3 億元` | amount_yi | 60.3 | - **機理**：存貨跌價準備三路交叉核驗（損益表、資產負債表與現金流對照）顯示，2026 首九個月損益表實際計提存貨跌價 **60.3 億 |
| L124 | `64.9 億元` | amount_yi | 64.9 | - **機理**：存貨跌價準備三路交叉核驗（損益表、資產負債表與現金流對照）顯示，2026 首九個月損益表實際計提存貨跌價 **60.3 億 |
| L124 | `21.9 億` | amount_yi | 21.9 | - **機理**：存貨跌價準備三路交叉核驗（損益表、資產負債表與現金流對照）顯示，2026 首九個月損益表實際計提存貨跌價 **60.3 億 |
| L129 | `+125.2 億元` | amount_yi | 125.2 | - **現象**：預付款項及其他應收款項第三季單季跳升 **+125.2 億元（+36.64%）** 至 **466.9 億元**，佔總資產 |
| L129 | `76.9 億元` | amount_yi | 76.9 | - **現象**：預付款項及其他應收款項第三季單季跳升 **+125.2 億元（+36.64%）** 至 **466.9 億元**，佔總資產 |
| L130 | `112.8 億` | amount_yi | 112.8 | - **機理**：拆解 2026 上半年 341.7 億元明細，前四大項分別為可抵扣增值稅進項 **112.8 億（32.81%）**、外發 |
| L130 | `61.0 億` | amount_yi | 61 | - **機理**：拆解 2026 上半年 341.7 億元明細，前四大項分別為可抵扣增值稅進項 **112.8 億（32.81%）**、外發 |
| L136 | `728.8 億` | amount_yi | 728.8 | > [!TLDR] 本章一句話：這是全份報告最令人安心的底牌——即使把 82.6 億現金口徑差異、42.3 億受限資金（含印度凍結 34.6 |
| L136 | `1,197.9 億元` | amount_yi | 1197.9 | > [!TLDR] 本章一句話：這是全份報告最令人安心的底牌——即使把 82.6 億現金口徑差異、42.3 億受限資金（含印度凍結 34.6 |
| L142 | `728.8 億元` | amount_yi | 728.8 | 1. **第一類・真債務與類債務（估算合計 728.8 億元，佔總資產 13.65%）**：包含帳面銀行借款及可換股債券 **454.5 億 |
| L142 | `30.8 億` | amount_yi | 30.8 | 1. **第一類・真債務與類債務（估算合計 728.8 億元，佔總資產 13.65%）**：包含帳面銀行借款及可換股債券 **454.5 億 |
| L143 | `1,712 億元` | amount_yi | 1712 | 2. **第二類・經營無息負債（約 1,712 億元，佔總負債約 65% 以上）**：以應付供應商貨款 **1,135.9 億元** 與客戶 |
| L144 | `28.5 億元` | amount_yi | 28.5 | 3. **第三類・撥備與遞延負債（約 175 億元）**：涵蓋產品質保準備 **119.7 億元** 與遞延稅項負債 **28.5 億元** |
| L148 | `728.8 億元` | amount_yi | 728.8 | 即便套用最嚴格壓力測試：從保守的管理層現金儲備（**1,969.0 億**）扣除全部受限制現金（**42.3 億**），再一次性清償全部 * |
| L148 | `1,197.9 億元` | amount_yi | 1197.9 | 即便套用最嚴格壓力測試：從保守的管理層現金儲備（**1,969.0 億**）扣除全部受限制現金（**42.3 億**），再一次性清償全部 * |
| L148 | `1,472.1 億元` | amount_yi | 1472.1 | 即便套用最嚴格壓力測試：從保守的管理層現金儲備（**1,969.0 億**）扣除全部受限制現金（**42.3 億**），再一次性清償全部 * |
| L148 | `2,009.3 億` | amount_yi | 2009.3 | 即便套用最嚴格壓力測試：從保守的管理層現金儲備（**1,969.0 億**）扣除全部受限制現金（**42.3 億**），再一次性清償全部 * |
| L148 | `1,504.4 億元` | amount_yi | 1504.4 | 即便套用最嚴格壓力測試：從保守的管理層現金儲備（**1,969.0 億**）扣除全部受限制現金（**42.3 億**），再一次性清償全部 * |
| L158 | `495.2 億` | amount_yi | 495.2 | \| 橙 \| 印度受限制現金凍結敞口 \| ¥34.6 億 \| 佔全部受限現金 81.73%（495.2 億盧比），聽證歷時近五年未結案 |
| L161 | `495.24 億` | amount_yi | 495.24 | - **現象**：截至 2026 年 9 月底，印度執法局（ED）凍結小米印度賬戶結餘折合 **34.6 億元人民幣**（495.24 億印 |
| L168 | `135.7 億港元` | amount_yi | 135.7 | > [!TLDR] 本章一句話：2026 年第三季經營現金流因囤積原材料急轉流出 230.3 億元，現金流肖像由「現金奶牛」短暫逆轉為「贖回 |
| L182 | `-314.6 億元` | amount_yi | -314.6 | （來源：2025 年報第 275 頁；2026 中期報告第 65 頁；2026 年第三季度業績公告第 29、36 頁；workspace/0 |
| L186 | `2,000 億` | amount_yi | 2000 | **母公司報表（2025 年報附註 40，第 404–405 頁）解密：「為什麼手握 2,000 億現金卻一毛息不派？」** |
| L188 | `-107.7 億元` | amount_yi | -107.7 | 更關鍵的是兩道結構鎖：① 截至 2025 年底，**64.43%（1,126.6 億元）** 的銀行現金與定存位於中國大陸境內，受外匯管制約 |
| L188 | `1,019.0 億元` | amount_yi | 1019 | 更關鍵的是兩道結構鎖：① 截至 2025 年底，**64.43%（1,126.6 億元）** 的銀行現金與定存位於中國大陸境內，受外匯管制約 |
| L192 | `7.999 億股` | shares_yi | 7.999 | - **激勵負擔不輕**：2026 年首九個月，小米股份支付開支（SBC）達 **32.4 億元**（近 12 個月 **46.7 億元** |
| L192 | `139.4 億元` | amount_yi | 139.4 | - **激勵負擔不輕**：2026 年首九個月，小米股份支付開支（SBC）達 **32.4 億元**（近 12 個月 **46.7 億元** |
| L192 | `-347.0 億元` | amount_yi | -347 | - **激勵負擔不輕**：2026 年首九個月，小米股份支付開支（SBC）達 **32.4 億元**（近 12 個月 **46.7 億元** |
| L192 | `212.2 億港元` | amount_yi | 212.2 | - **激勵負擔不輕**：2026 年首九個月，小米股份支付開支（SBC）達 **32.4 億元**（近 12 個月 **46.7 億元** |
| L193 | `135.7 億港元` | amount_yi | 135.7 | - **但 2026 年回購力度實質反超稀釋**：2026 年 1 月至 11 月 19 日，小米以均價 **30.37 港元** 回購 * |
| L198 | `23.14 倍` | multiple | 23.14 | > [!TLDR] 本章一句話：修復同股不同權漏算 A 類股的市值陷阱後，現價 24.70 港元對應 2.00 倍市賬率與 23.14 倍經 |
| L198 | `51.73 倍` | multiple | 51.73 | > [!TLDR] 本章一句話：修復同股不同權漏算 A 類股的市值陷阱後，現價 24.70 港元對應 2.00 倍市賬率與 23.14 倍經 |
| L201 | `6,358.1 億港元` | amount_yi | 6358.1 | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026 年 12 月 22  |
| L201 | `5,443.8 億元` | amount_yi | 5443.8 | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026 年 12 月 22  |
| L201 | `811.7 億美元` | amount_yi | 811.7 | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026 年 12 月 22  |
| L201 | `6,491.6 億港元` | amount_yi | 6491.6 | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026 年 12 月 22  |
| L201 | `5,558.2 億元` | amount_yi | 5558.2 | Yahoo Finance 等免費看盤軟體僅抓取港股上市流通的 B 類股份（212.90 億股），若直接乘以 2026 年 12 月 22  |
| L205 | `22.59 倍` | multiple | 22.59 | \| 市盈率（近 12 月 IFRS 歸母淨利） \| **22.12 倍** \| **22.59 倍** \| 5,443.8 ÷ 24 |
| L205 | `18.16 倍` | multiple | 18.16 | \| 市盈率（近 12 月 IFRS 歸母淨利） \| **22.12 倍** \| **22.59 倍** \| 5,443.8 ÷ 24 |
| L206 | `23.14 倍` | multiple | 23.14 | \| 市盈率（近 12 月非國際準則經調整淨利） \| **23.14 倍** \| **23.63 倍** \| 5,443.8 ÷ 23 |
| L206 | `23.63 倍` | multiple | 23.63 | \| 市盈率（近 12 月非國際準則經調整淨利） \| **23.14 倍** \| **23.63 倍** \| 5,443.8 ÷ 23 |
| L208 | `51.73 倍` | multiple | 51.73 | \| **市盈率（近 12 月純經營核心利潤・稅前／稅後）** \| **51.73 倍 / 60.97 倍** \| **52.82 倍  |
| L208 | `60.97 倍` | multiple | 60.97 | \| **市盈率（近 12 月純經營核心利潤・稅前／稅後）** \| **51.73 倍 / 60.97 倍** \| **52.82 倍  |
| L210 | `3,940.7 億` | amount_yi | 3940.7 | \| 企業價值（EV）／營收（廣義非受限現金口徑） \| **0.91 倍** \| — \| EV **3,940.7 億**（已扣 1, |
| L210 | `1,504.4 億` | amount_yi | 1504.4 | \| 企業價值（EV）／營收（廣義非受限現金口徑） \| **0.91 倍** \| — \| EV **3,940.7 億**（已扣 1, |
| L211 | `5,565.5 億` | amount_yi | 5565.5 | \| 企業價值（EV）／稅前純經營核心利潤 \| **37.45 倍** \| — \| 若改採狹義現金口徑（EV 5,565.5 億）則為 |
| L211 | `37.45 倍` | multiple | 37.45 | \| 企業價值（EV）／稅前純經營核心利潤 \| **37.45 倍** \| — \| 若改採狹義現金口徑（EV 5,565.5 億）則為 |
| L221 | `811.7（表列億）` | amount_yi | 811.7 | \| **小米集團（01810.HK）** \| **手機×物聯網＋新能源車** \| **HK$24.70** \| **811.7**  |
| L221 | `17.3 倍` | multiple | 17.3 | \| **小米集團（01810.HK）** \| **手機×物聯網＋新能源車** \| **HK$24.70** \| **811.7**  |
| L222 | `49,702.0（表列億）` | amount_yi | 49702 | \| 蘋果（AAPL.US） \| 全球消費電子軟硬生態 \| US$342.01 \| 49,702.0 \| 37.0 倍 \| 32. |
| L222 | `37.0 倍` | multiple | 37 | \| 蘋果（AAPL.US） \| 全球消費電子軟硬生態 \| US$342.01 \| 49,702.0 \| 37.0 倍 \| 32. |
| L222 | `32.4 倍` | multiple | 32.4 | \| 蘋果（AAPL.US） \| 全球消費電子軟硬生態 \| US$342.01 \| 49,702.0 \| 37.0 倍 \| 32. |
| L222 | `44.34 倍` | multiple | 44.34 | \| 蘋果（AAPL.US） \| 全球消費電子軟硬生態 \| US$342.01 \| 49,702.0 \| 37.0 倍 \| 32. |
| L223 | `304.7（表列億）` | amount_yi | 304.7 | \| 聯想集團（00992.HK） \| 電腦／AI 伺服器與設備 \| HK$18.61 \| 304.7 \| 註 1 \| 6.2 倍 |
| L223 | `6.2 倍` | multiple | 6.2 | \| 聯想集團（00992.HK） \| 電腦／AI 伺服器與設備 \| HK$18.61 \| 304.7 \| 註 1 \| 6.2 倍 |
| L223 | `5.20 倍` | multiple | 5.2 | \| 聯想集團（00992.HK） \| 電腦／AI 伺服器與設備 \| HK$18.61 \| 304.7 \| 註 1 \| 6.2 倍 |
| L223 | `HK$18.61` | amount_unit | 18.61 | \| 聯想集團（00992.HK） \| 電腦／AI 伺服器與設備 \| HK$18.61 \| 304.7 \| 註 1 \| 6.2 倍 |
| L224 | `1,037.8（表列億）` | amount_yi | 1037.8 | \| 美的集團（00300.HK） \| 智能家電與工業科技 \| HK$102.80 \| 1,037.8 \| 14.8 倍 \| 14 |
| L224 | `14.8 倍` | multiple | 14.8 | \| 美的集團（00300.HK） \| 智能家電與工業科技 \| HK$102.80 \| 1,037.8 \| 14.8 倍 \| 14 |
| L224 | `14.5 倍` | multiple | 14.5 | \| 美的集團（00300.HK） \| 智能家電與工業科技 \| HK$102.80 \| 1,037.8 \| 14.8 倍 \| 14 |
| L224 | `3.11 倍` | multiple | 3.11 | \| 美的集團（00300.HK） \| 智能家電與工業科技 \| HK$102.80 \| 1,037.8 \| 14.8 倍 \| 14 |
| L224 | `HK$102.80` | amount_unit | 102.8 | \| 美的集團（00300.HK） \| 智能家電與工業科技 \| HK$102.80 \| 1,037.8 \| 14.8 倍 \| 14 |
| L225 | `660.5（表列億）` | amount_yi | 660.5 | \| 比亞迪（01211.HK） \| 新能源車與動力電池 \| HK$56.75 \| 660.5 \| 15.1 倍 \| 10.5 倍 |
| L225 | `15.1 倍` | multiple | 15.1 | \| 比亞迪（01211.HK） \| 新能源車與動力電池 \| HK$56.75 \| 660.5 \| 15.1 倍 \| 10.5 倍 |
| L225 | `10.5 倍` | multiple | 10.5 | \| 比亞迪（01211.HK） \| 新能源車與動力電池 \| HK$56.75 \| 660.5 \| 15.1 倍 \| 10.5 倍 |
| L225 | `HK$56.75` | amount_unit | 56.75 | \| 比亞迪（01211.HK） \| 新能源車與動力電池 \| HK$56.75 \| 660.5 \| 15.1 倍 \| 10.5 倍 |
| L226 | `118.5（表列億）` | amount_yi | 118.5 | \| 理想汽車（02015.HK） \| 增程與純電新能源車 \| HK$47.54 \| 118.5 \| 虧損 \| 33.8 倍 \| |
| L226 | `33.8 倍` | multiple | 33.8 | \| 理想汽車（02015.HK） \| 增程與純電新能源車 \| HK$47.54 \| 118.5 \| 虧損 \| 33.8 倍 \| |
| L226 | `HK$47.54` | amount_unit | 47.54 | \| 理想汽車（02015.HK） \| 增程與純電新能源車 \| HK$47.54 \| 118.5 \| 虧損 \| 33.8 倍 \| |
| L227 | `15,477.0（表列億）` | amount_yi | 15477 | \| 特斯拉（TSLA.US） \| 電動車＋AI 自動駕駛 \| US$391.54 \| 15,477.0 \| 412.1 倍 \|  |
| L227 | `412.1 倍` | multiple | 412.1 | \| 特斯拉（TSLA.US） \| 電動車＋AI 自動駕駛 \| US$391.54 \| 15,477.0 \| 412.1 倍 \|  |
| L227 | `181.8 倍` | multiple | 181.8 | \| 特斯拉（TSLA.US） \| 電動車＋AI 自動駕駛 \| US$391.54 \| 15,477.0 \| 412.1 倍 \|  |
| L227 | `17.33 倍` | multiple | 17.33 | \| 特斯拉（TSLA.US） \| 電動車＋AI 自動駕駛 \| US$391.54 \| 15,477.0 \| 412.1 倍 \|  |
| L227 | `US$391.54` | amount_unit | 391.54 | \| 特斯拉（TSLA.US） \| 電動車＋AI 自動駕駛 \| US$391.54 \| 15,477.0 \| 412.1 倍 \|  |
| L229 | `2,235.2 億` | amount_yi | 2235.2 | （來源：Yahoo Finance 2026-12-22／美股 12-21；workspace/01810/market_valuation |
| L229 | `6.2 倍` | multiple | 6.2 | （來源：Yahoo Finance 2026-12-22／美股 12-21；workspace/01810/market_valuation |
| L233 | `1,504.4 億` | amount_yi | 1504.4 | **分部加總法（SOTP）三檔情景定價（基本股本 257.41 億股）**：由於小米兼具「現金牛主業＋巨額淨現金＋高成長新能源車」，單一市盈 |
| L233 | `3,552 億元` | amount_yi | 3552 | **分部加總法（SOTP）三檔情景定價（基本股本 257.41 億股）**：由於小米兼具「現金牛主業＋巨額淨現金＋高成長新能源車」，單一市盈 |
| L233 | `50%` | pct | 50 | **分部加總法（SOTP）三檔情景定價（基本股本 257.41 億股）**：由於小米兼具「現金牛主業＋巨額淨現金＋高成長新能源車」，單一市盈 |
| L234 | `160 億` | amount_yi | 160 | - **熊市情景（HK$20.92，較現價 -15.3%；全稀釋 HK$20.49）**：存儲漲價拖累手機×物聯網淨利降至 160 億（給  |
| L234 | `846.9 億` | amount_yi | 846.9 | - **熊市情景（HK$20.92，較現價 -15.3%；全稀釋 HK$20.49）**：存儲漲價拖累手機×物聯網淨利降至 160 億（給  |
| L234 | `4,610.6 億元` | amount_yi | 4610.6 | - **熊市情景（HK$20.92，較現價 -15.3%；全稀釋 HK$20.49）**：存儲漲價拖累手機×物聯網淨利降至 160 億（給  |
| L235 | `1,376.2 億` | amount_yi | 1376.2 | - **基準情景（HK$31.08，較現價 +25.8%；全稀釋 HK$30.44）**：手機毛利企穩於 9%–9.5% 令手機×物聯網恢復 |
| L235 | `6,850.5 億元` | amount_yi | 6850.5 | - **基準情景（HK$31.08，較現價 +25.8%；全稀釋 HK$30.44）**：手機毛利企穩於 9%–9.5% 令手機×物聯網恢復 |
| L236 | `2,117.2 億` | amount_yi | 2117.2 | - **牛市情景（HK$42.54，較現價 +72.2%；全稀釋 HK$41.67）**：存儲反轉、汽車歐洲放量且 AI 商業化突破，手機× |
| L236 | `9,376.5 億元` | amount_yi | 9376.5 | - **牛市情景（HK$42.54，較現價 +72.2%；全稀釋 HK$41.67）**：存儲反轉、汽車歐洲放量且 AI 商業化突破，手機× |
| L248 | `350%` | pct | 350 | - **現象**：面對過去一年上游存儲晶片（DRAM／NAND）價格暴漲 350%–400%，小米繼 10 月調高 17 Ultra 售價後 |
| L248 | `400%` | pct | 400 | - **現象**：面對過去一年上游存儲晶片（DRAM／NAND）價格暴漲 350%–400%，小米繼 10 月調高 17 Ultra 售價後 |
| L252 | `160 億元` | amount_yi | 160 | 3. **160 億元 AI 資本開支藍圖與 12 月大模型獨立融資市場傳聞** |
| L253 | `160 億元` | amount_yi | 160 | - **現象**：財務長林世偉於 11 月 24 日重申 2026 年 AI 研發與資本開支將超過 **160 億元**（前三季已投入逾 8 |
| L253 | `500 億元` | amount_yi | 500 | - **現象**：財務長林世偉於 11 月 24 日重申 2026 年 AI 研發與資本開支將超過 **160 億元**（前三季已投入逾 8 |
| L257 | `135.7 億港元` | amount_yi | 135.7 | 4. **創紀錄 135.7 億港元回購 vs 副董事長林斌 12 月配售套現 37.9 億港元（治理檢視）** |
| L258 | `1.52 億股` | shares_yi | 1.52 | - **現象**：2026 年截至 12 月 11 日公司累計回購逾 **135.7 億港元**（執行進度達 200 億計劃 **67.8% |
| L258 | `135.7 億港元` | amount_yi | 135.7 | - **現象**：2026 年截至 12 月 11 日公司累計回購逾 **135.7 億港元**（執行進度達 200 億計劃 **67.8% |
| L263 | `495.24 億` | amount_yi | 495.24 | - **現象**：12 月中旬部分自媒體轉載「印度法院駁回小米 6.8 億美元解凍申訴」，一度引起市場虛驚；經核查小米 **2026 第三季 |
| L268 | `1,504 億` | amount_yi | 1504 | > [!TLDR] 本章一句話：給予「持有觀察」（財務質地 70 / 100 分）。厚實的 1,504 億淨現金、創紀錄回購與汽車月銷重破五 |
| L271 | `1,197.9 億元` | amount_yi | 1197.9 | 1. **不支持「減持／沽出」的三道底牌**：① 資產負債表堪稱科技製造業堡壘——極端壓力測試後仍有 **1,197.9 億元** 自由淨現 |
| L271 | `135.7 億港元` | amount_yi | 135.7 | 1. **不支持「減持／沽出」的三道底牌**：① 資產負債表堪稱科技製造業堡壘——極端壓力測試後仍有 **1,197.9 億元** 自由淨現 |
| L272 | `160 億` | amount_yi | 160 | 2. **暫不升級「買入」的三個硬傷**：① 純經營核心利潤連跌七季至單季 **21.4 億元（1.99%）**，近半帳面經營利潤靠缺乏流動 |
| L283 | `60 億元` | amount_yi | 60 | \| **純經營核心利潤與關聯方預付惡化** \| 第三季純核心利潤率 1.99%／關聯預付 46.0 億 \| 純經營核心利潤連續兩季低於 |
| L292 | `60.25 億` | amount_yi | 60.25 | - **已啟用選配 A13（收入五警號＋準備三路）**：預設排雷清單自動執行。存貨跌價準備（首九個月計提 60.25 億、出售轉出 64.8 |
| L292 | `64.86 億` | amount_yi | 64.86 | - **已啟用選配 A13（收入五警號＋準備三路）**：預設排雷清單自動執行。存貨跌價準備（首九個月計提 60.25 億、出售轉出 64.8 |
| L292 | `21.85 億` | amount_yi | 21.85 | - **已啟用選配 A13（收入五警號＋準備三路）**：預設排雷清單自動執行。存貨跌價準備（首九個月計提 60.25 億、出售轉出 64.8 |
| L293 | `7.999 億股` | shares_yi | 7.999 | - **已啟用選配 A14（股份支付稀釋）**：**自動觸發命中**（科技／新經濟企業且 2026 首九個月股份支付開支 32.39 億元佔 |
| L293 | `212.19 億港元` | amount_yi | 212.19 | - **已啟用選配 A14（股份支付稀釋）**：**自動觸發命中**（科技／新經濟企業且 2026 首九個月股份支付開支 32.39 億元佔 |
| L293 | `139.36 億` | amount_yi | 139.36 | - **已啟用選配 A14（股份支付稀釋）**：**自動觸發命中**（科技／新經濟企業且 2026 首九個月股份支付開支 32.39 億元佔 |
| L293 | `-346.99 億` | amount_yi | -346.99 | - **已啟用選配 A14（股份支付稀釋）**：**自動觸發命中**（科技／新經濟企業且 2026 首九個月股份支付開支 32.39 億元佔 |
| L298 | `1,197.9 億` | amount_yi | 1197.9 | \| 1. 資產與資本結構（底子） \| 25.0 \| **21.0** \| 報表廣義現金理財 2,051.6 億（管理層口徑 1,96 |
| L300 | `340 億` | amount_yi | 340 | \| 3. 現金流與營運效率（日子） \| 20.0 \| **10.5** \| 過去兩年年度造血逾 340 億且應付賬期 124.6 天 |
| L300 | `21.7 天` | days | 21.7 | \| 3. 現金流與營運效率（日子） \| 20.0 \| **10.5** \| 過去兩年年度造血逾 340 億且應付賬期 124.6 天 |
| L300 | `4.1 天` | days | 4.1 | \| 3. 現金流與營運效率（日子） \| 20.0 \| **10.5** \| 過去兩年年度造血逾 340 億且應付賬期 124.6 天 |
| L301 | `135.7 億港元` | amount_yi | 135.7 | \| 4. 護城河與雙引擎協同（格局） \| 20.0 \| **16.5** \| 「人車家全生態」逾 12 億物聯網設備、汽車單車毛利穩 |
| L337 | `1,019.0 億` | amount_yi | 1019 | - **開曼母公司（小米集團本公司，2025 年報附註 40 第 404–405 頁）**：2025 年底母公司總資產 **1,059.7  |
| L337 | `-107.7 億` | amount_yi | -107.7 | - **開曼母公司（小米集團本公司，2025 年報附註 40 第 404–405 頁）**：2025 年底母公司總資產 **1,059.7  |
| L354 | `1,504.4 億` | amount_yi | 1504.4 | \| 分部 3：淨現金（1,504.4 億）及戰略投資（774.7 億）折讓後扣基金負債淨值 \| 1,523.7 \| 1,904.3 \ |
| L357 | `380 億` | amount_yi | 380 | \| 遠期綜合市盈率交叉驗證（常態淨利／倍數／隱含港元價） \| 200 億 / 20 倍 / **18.15** \| 275 億 / 2 |
| L0 | `fig3:原材料（億元）[0]=143.2` | days | 143.2 | charts_v1.json fig3 (原材料（億元）) |
| L0 | `fig3:原材料（億元）[1]=239.7` | days | 239.7 | charts_v1.json fig3 (原材料（億元）) |
| L0 | `fig3:原材料（億元）[2]=452.6` | days | 452.6 | charts_v1.json fig3 (原材料（億元）) |
| L0 | `fig3:原材料（億元）[3]=589.0` | days | 589 | charts_v1.json fig3 (原材料（億元）) |
| L0 | `fig3:製成品（億元）[0]=408.4` | days | 408.4 | charts_v1.json fig3 (製成品（億元）) |
| L0 | `fig3:製成品（億元）[1]=500.9` | days | 500.9 | charts_v1.json fig3 (製成品（億元）) |
| L0 | `fig3:製成品（億元）[2]=331.7` | days | 331.7 | charts_v1.json fig3 (製成品（億元）) |
| L0 | `fig3:製成品（億元）[3]=418.8` | days | 418.8 | charts_v1.json fig3 (製成品（億元）) |
| L0 | `fig4:金額（億元人民幣）[3]=728.8` | amount_yi | 728.8 | charts_v1.json fig4 (金額（億元人民幣）) |
| L0 | `fig4:金額（億元人民幣）[4]=1197.9` | amount_yi | 1197.9 | charts_v1.json fig4 (金額（億元人民幣）) |
| L0 | `fig5:經營現金流淨額（億元）[0]=393.0` | pct | 393 | charts_v1.json fig5 (經營現金流淨額（億元）) |
| L0 | `fig5:經營現金流淨額（億元）[1]=341.4` | pct | 341.4 | charts_v1.json fig5 (經營現金流淨額（億元）) |
| L0 | `fig5:經營現金流淨額（億元）[2]=-17.9` | pct | -17.9 | charts_v1.json fig5 (經營現金流淨額（億元）) |
| L0 | `fig5:經營現金流淨額（億元）[4]=-230.3` | pct | -230.3 | charts_v1.json fig5 (經營現金流淨額（億元）) |
| L0 | `fig5:核心利潤獲現率（倍）[3]=-2.04` | pct | -2.04 | charts_v1.json fig5 (核心利潤獲現率（倍）) |
| L0 | `fig6:每股價格／情景目標價（港元）[3]=34.0` | pct | 34 | charts_v1.json fig6 (每股價格／情景目標價（港元）) |
