# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/00005/report_v1.md` |
| 對照底稿 | `workspace/00005/verified_metrics.json`, `workspace/00005/report_metrics.json`, `workspace/00005/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 647 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 461 |
| `ROUNDED_MATCH`（報告取整吻合） | 93 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 15 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 78 |
| JSON 自動命中率 | 85.6% (554/647) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L19 | `13.5%` | pct | 13.5 | 13.5600 | 0.0600 | `report_metrics::forensic_extras.cap_extras.at1_share_of_tier1_2025FY_pct` | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：核心賺錢能力強勁（年化 |
| L86 | `3.6%` | pct | 3.6 | 3.6700 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 依張氏銀行法證的「資產回報率（ROA）× 槓桿倍數」雙重分解，滙豐普通股股東回報率（ROE）由 2025 全年 **12 |
| L91 | `28.5%` | pct | 28.5 | 28.5700 | 0.0700 | `report_metrics::capital_8a.2026H1.hybrid_share_of_total_pct` | - **正反兩解**：正面看，扣除該筆 71.5 億美元錯配後，純做市交易淨收益僅佔總收入約 **14.7%**，且交易 |
| L102 | `+10.7%` | pct | 10.7 | 10.6100 | 0.0900 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.revenue` | \| 客戶貸款總額 \| 9,403.7 \| 9,990.9 \| 10,338.5 \| **10,412.1**  |
| L141 | `4.25%` | pct | 4.25 | 4.1500 | 0.1000 | `report_metrics::forensic_extras.notable_8e.notable_drag_pct_of_ex_notable_pbt_9M26` | \| 綠 \| 英國監管槓桿率 \| 4.9% \| 高出英國 4.25% 最低要求及緩衝 0.65pp，資產負債表安全 |
| L150 | `7.625%` | pct | 7.625 | 7.6700 | 0.0450 | `report_metrics::credit_stages.2026Q3.stage2_pct` | - **資本純度過關，但永續債票息負擔上行**：2026 中期監管調整前 CET1 為 1,679.6 億美元，監管扣減 |
| L163 | `1.48 倍` | multiple | 1.48 | 1.5100 | 0.0300 | `report_metrics::market_and_valuation.pb_x` | \| 全年普通股現金派息總額 \| **US$115.8 億** \| 附屬上繳股息覆蓋普通股派息達 **2.06 倍* |
| L165 | `2.22 倍` | multiple | 2.22 | 2.2500 | 0.0300 | `report_metrics::market_and_valuation.scenarios_hkd.bull_mult_x` | \| **母公司可供分派儲備（期末）** \| **US$462.0 億** \| 較 2024 年底（283.0 億） |
| L184 | `HK$14.84` | amount_unit | 14.84 | 14.8000 | 0.0400 | `report_metrics::bocom_8d.viu_range_2026H1_low_bn` | \| **預測市盈率（2027 一致預期）** \| 共識預測每股盈利約 HK$14.84 \| **8.06 倍**  |
| L225 | `56.0 億美元` | amount_yi | 56 | 55.9300 | 0.0700 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_2026Q3_m` | - **現象與影響**：經資產負債表、現金流與附註三路交叉對賬，滙豐 2026 上半年準備撥回僅佔期初不足 **3.8% |
| L229 | `4.25%` | pct | 4.25 | 4.1500 | 0.1000 | `report_metrics::forensic_extras.notable_8e.notable_drag_pct_of_ex_notable_pbt_9M26` | - 並非單一基本面崩壞，而是**六重公開事件共振**：① 8 月高點 2.30 倍市賬率估值透支，10 月 27 日三季 |
| L245 | `13.5%` | pct | 13.5 | 13.5600 | 0.0600 | `report_metrics::forensic_extras.cap_extras.at1_share_of_tier1_2025FY_pct` | \| **應急本錢下破警戒線** \| 13.9% \| 跌破 **13.5%**，或巴塞爾 3.1 紅利不及預期致無法 |
| L258 | `0.64%` | pct | 0.64 | 0.6600 | 0.0200 | `report_metrics::forensic_extras.roe_dual.2025FY.roa_ord_np_pct` | - **未命中選配 A14（股份支付稀釋）**：銀行業非高股權激勵科技股，2025 全年股份支付僅 6.21 億美元，2 |
| L309 | `HK$69.79` | amount_unit | 69.79 | 69.7700 | 0.0200 | `report_metrics::market_and_valuation.proforma_tnav_hkd` | - **情景定價（錨定 2027 元旦交行改制後備考每股有形淨資產 US$8.91 / HK$69.77，採進位後 US |
| L341 | `0.04%` | pct | 0.04 | 0.0000 | 0.0400 | `verified_metrics::periods_verified[2021FY].ratios.other_income_share_of_op_pct` | \| 購入或源生的已發生信貸減值資產（POCI） \| 銀行購入或初始確認時即已存在信貸減值的特殊貸款組合（滙豐佔總貸款 |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L6 | `HK$119.60` | amount_unit | 119.6 | 119.6000 | 0.0000 | `report_metrics::market_and_valuation.price_hkd`（每股/單價） | EXACT_MATCH |
| L7 | `18%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L7 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L12 | `16%` | pct | 16 | 16.0000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2024FY` | EXACT_MATCH |
| L13 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L13 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L13 | `8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L19 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L19 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L19 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L19 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L19 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L19 | `78%` | pct | 78 | -78.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_drop_2026_vs_2025_pct` | EXACT_MATCH |
| L19 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L25 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L25 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L26 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L26 | `34.3%` | pct | 34.3 | 34.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026Q3.stage3_pct` | EXACT_MATCH |
| L26 | `19.34%` | pct | 19.34 | 19.3400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026Q3` | EXACT_MATCH |
| L26 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L27 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L27 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L27 | `0.1pp` | pct | 0.1 | 0.1000 | 0.0000 | `report_metrics::stage_coverage_reported.2024FY.stage1_pct` | EXACT_MATCH |
| L28 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L28 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L28 | `-78%` | pct | -78 | -78.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_drop_2026_vs_2025_pct` | EXACT_MATCH |
| L28 | `US$0.75` | amount_unit | 0.75 | 0.7500 | 0.0000 | `report_metrics::share_metrics.2025FY.dps_declared_usd` | EXACT_MATCH |
| L29 | `1.62 倍` | multiple | 1.62 | 1.6200 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_reported_x` | EXACT_MATCH |
| L29 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L29 | `8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L36 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L45 | `34,448.2 億美元` | amount_yi | 34448.2 | 34448.2000 | 0.0000 | `report_metrics::bs_structure.2026Q3.total_assets_bn`（十億→億） | EXACT_MATCH |
| L45 | `18,368.0 億美元` | amount_yi | 18368 | 18368.0000 | 0.0000 | `report_metrics::bs_structure.2026Q3.customer_deposits_bn`（十億→億） | EXACT_MATCH |
| L45 | `10,298.6 億美元` | amount_yi | 10298.6 | 10298.6000 | 0.0000 | `report_metrics::bs_structure.2026Q3.customer_loans_bn`（十億→億） | EXACT_MATCH |
| L45 | `56.07%` | pct | 56.07 | 56.0700 | 0.0000 | `report_metrics::bs_structure.2026Q3.ldr_pct` | EXACT_MATCH |
| L45 | `132%` | pct | 132 | 132.0000 | 0.0000 | `report_metrics::capital_8a.2026Q3.lcr_pct` | EXACT_MATCH |
| L51 | `21.51%` | pct | 21.51 | 21.5100 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.rev_share_ex_cc_pct` | EXACT_MATCH |
| L51 | `28.04%` | pct | 28.04 | 28.0400 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.HK.pbt_share_ex_cc_pct` | EXACT_MATCH |
| L51 | `30.56%` | pct | 30.56 | 30.5600 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.cir_pct` | EXACT_MATCH |
| L51 | `43.3%` | pct | 43.3 | 43.3000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.HK.rote_pct` | EXACT_MATCH |
| L51 | `42.57%` | pct | 42.57 | 42.5700 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.ldr_pct` | EXACT_MATCH |
| L52 | `40.77%` | pct | 40.77 | 40.7700 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.CIB.rev_share_ex_cc_pct` | EXACT_MATCH |
| L52 | `39.51%` | pct | 39.51 | 39.5100 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.pbt_share_ex_cc_pct` | EXACT_MATCH |
| L52 | `48.38%` | pct | 48.38 | 48.3800 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.CIB.cir_pct` | EXACT_MATCH |
| L52 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L52 | `51.98%` | pct | 51.98 | 51.9800 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.CIB.ldr_pct` | EXACT_MATCH |
| L53 | `17.50%` | pct | 17.5 | 17.5000 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.rev_share_ex_cc_pct` | EXACT_MATCH |
| L53 | `18.83%` | pct | 18.83 | 18.8300 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.UK.pbt_share_ex_cc_pct` | EXACT_MATCH |
| L53 | `41.09%` | pct | 41.09 | 41.0900 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.cir_pct` | EXACT_MATCH |
| L53 | `21.3%` | pct | 21.3 | 21.3000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.UK.rote_pct` | EXACT_MATCH |
| L53 | `90.02%` | pct | 90.02 | 90.0200 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.ldr_pct` | EXACT_MATCH |
| L54 | `20.21%` | pct | 20.21 | 20.2100 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.IWPB.rev_share_ex_cc_pct` | EXACT_MATCH |
| L54 | `13.62%` | pct | 13.62 | 13.6200 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.IWPB.pbt_share_ex_cc_pct` | EXACT_MATCH |
| L54 | `62.49%` | pct | 62.49 | 62.4900 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.IWPB.cir_pct` | EXACT_MATCH |
| L54 | `23.4%` | pct | 23.4 | 23.4000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.IWPB.rote_pct` | EXACT_MATCH |
| L54 | `50.20%` | pct | 50.2 | 50.2000 | 0.0000 | `report_metrics::income_quality.2024FY.cost_efficiency_pct` | EXACT_MATCH |
| L61 | `81.5 億美元` | amount_yi | 81.5 | 81.5000 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_fee_other_m`（百萬→億） | EXACT_MATCH |
| L61 | `+12.52%` | pct | 12.52 | 12.5200 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_fee_other_yoy_pct` | EXACT_MATCH |
| L62 | `+7.80%` | pct | 7.8 | 7.8000 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wtb_fee_other_yoy_pct` | EXACT_MATCH |
| L62 | `30.02%` | pct | 30.02 | 30.0200 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.combined_fee_engines_share_pct` | EXACT_MATCH |
| L66 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L79 | `1.56%` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::income_quality.2024FY.nim_pct` | EXACT_MATCH |
| L79 | `1.59%` | pct | 1.59 | 1.5900 | 0.0000 | `report_metrics::income_quality.2025FY.nim_pct` | EXACT_MATCH |
| L79 | `1.60%` | pct | 1.6 | 1.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.nim_pct` | EXACT_MATCH |
| L79 | `1.61%` | pct | 1.61 | 1.6100 | 0.0000 | `report_metrics::income_quality.2026H1.nim_pct` | EXACT_MATCH |
| L80 | `50.2%` | pct | 50.2 | 50.2000 | 0.0000 | `report_metrics::income_quality.2024FY.cost_efficiency_pct` | EXACT_MATCH |
| L80 | `53.4%` | pct | 53.4 | 53.4000 | 0.0000 | `report_metrics::income_quality.2025FY.cost_efficiency_pct` | EXACT_MATCH |
| L80 | `46.6%` | pct | 46.6 | 46.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.cost_efficiency_pct` | EXACT_MATCH |
| L81 | `13.3%` | pct | 13.3 | 13.3000 | 0.0000 | `report_metrics::roe_decomposition_2025FY.rote_pct` | EXACT_MATCH |
| L81 | `17.2%` | pct | 17.2 | 17.2000 | 0.0000 | `report_metrics::capital_8a.2024FY.tier1_pct` | EXACT_MATCH |
| L81 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L81 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L81 | `17%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L86 | `4 億美元` | amount_yi | 4 | 4.0000 | 0.0000 | `report_metrics::bs_structure.2026Q3.minority_equity_m`（百萬→億） | EXACT_MATCH |
| L86 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L86 | `12.3%` | pct | 12.3 | 12.3000 | 0.0000 | `report_metrics::roe_decomposition_2025FY.roe_ordinary_pct` | EXACT_MATCH |
| L86 | `16.6%` | pct | 16.6 | 16.6000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.roe_ordinary_ann_pct` | EXACT_MATCH |
| L86 | `13.3%` | pct | 13.3 | 13.3000 | 0.0000 | `report_metrics::roe_decomposition_2025FY.rote_pct` | EXACT_MATCH |
| L86 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L86 | `0.66%` | pct | 0.66 | 0.6600 | 0.0000 | `report_metrics::forensic_extras.roe_dual.2025FY.roa_ord_np_pct` | EXACT_MATCH |
| L86 | `0.86%` | pct | 0.86 | 0.8600 | 0.0000 | `report_metrics::forensic_extras.roe_dual.9M2026_ann.roa_ord_ann_pct` | EXACT_MATCH |
| L86 | `1.60%` | pct | 1.6 | 1.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.nim_pct` | EXACT_MATCH |
| L86 | `95.0%` | pct | 95 | 95.0000 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.simplify_progress_pct` | EXACT_MATCH |
| L86 | `46.6%` | pct | 46.6 | 46.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.cost_efficiency_pct` | EXACT_MATCH |
| L86 | `18.64 倍` | multiple | 18.64 | 18.6400 | 0.0000 | `report_metrics::forensic_extras.roe_dual.2025FY.lev_assets_to_ord_eq_x` | EXACT_MATCH |
| L86 | `19.31 倍` | multiple | 19.31 | 19.3100 | 0.0000 | `report_metrics::forensic_extras.roe_dual.9M2026_ann.lev_assets_to_ord_eq_x` | EXACT_MATCH |
| L88 | `27.61%` | pct | 27.61 | 27.6100 | 0.0000 | `report_metrics::income_quality.2026Q3_TTM.trading_fv_share_pct` | EXACT_MATCH |
| L89 | `200.8 億美元` | amount_yi | 200.8 | 200.8000 | 0.0000 | `report_metrics::summary_ttm_m.trading_fv_m`（百萬→億） | EXACT_MATCH |
| L89 | `154.6 億美元` | amount_yi | 154.6 | 154.5900 | 0.0100 | `report_metrics::income_quality.2026_9M.trading_fv_m`（百萬→億） | EXACT_MATCH |
| L89 | `27.61%` | pct | 27.61 | 27.6100 | 0.0000 | `report_metrics::income_quality.2026Q3_TTM.trading_fv_share_pct` | EXACT_MATCH |
| L90 | `71.5 億美元` | amount_yi | 71.5 | 71.5000 | 0.0000 | `report_metrics::forensic_extras.cap_extras.funding_cost_trading_9m26_m`（百萬→億） | EXACT_MATCH |
| L90 | `46.25%` | pct | 46.25 | 46.2500 | 0.0000 | `report_metrics::forensic_extras.cap_extras.funding_cost_share_of_trading_fv_9m26_pct` | EXACT_MATCH |
| L91 | `71.5 億美元` | amount_yi | 71.5 | 71.5000 | 0.0000 | `report_metrics::forensic_extras.cap_extras.funding_cost_trading_9m26_m`（百萬→億） | EXACT_MATCH |
| L96 | `5 億美元` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L96 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L96 | `19.34%` | pct | 19.34 | 19.3400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026Q3` | EXACT_MATCH |
| L96 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L103 | `87.67%` | pct | 87.67 | 87.6700 | 0.0000 | `report_metrics::credit_stages.2024FY.stage1_pct` | EXACT_MATCH |
| L103 | `89.42%` | pct | 89.42 | 89.4200 | 0.0000 | `report_metrics::credit_stages.2025FY.stage1_pct` | EXACT_MATCH |
| L103 | `89.36%` | pct | 89.36 | 89.3600 | 0.0000 | `report_metrics::credit_stages.2026H1.stage1_pct` | EXACT_MATCH |
| L103 | `90.15%` | pct | 90.15 | 90.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage1_pct` | EXACT_MATCH |
| L104 | `9.92%` | pct | 9.92 | 9.9200 | 0.0000 | `report_metrics::credit_stages.2024FY.stage2_pct` | EXACT_MATCH |
| L104 | `8.10%` | pct | 8.1 | 8.1000 | 0.0000 | `report_metrics::credit_stages.2025FY.stage2_pct` | EXACT_MATCH |
| L104 | `8.29%` | pct | 8.29 | 8.2900 | 0.0000 | `report_metrics::credit_stages.2026H1.stage2_pct` | EXACT_MATCH |
| L104 | `7.67%` | pct | 7.67 | 7.6700 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage2_pct` | EXACT_MATCH |
| L105 | `223.4 億` | amount_yi | 223.4 | 223.3900 | 0.0100 | `raw_extracted::periods[2026Q3].notes.stage3_loans`（原表×1000000→億） | EXACT_MATCH |
| L105 | `2.40%` | pct | 2.4 | 2.4000 | 0.0000 | `report_metrics::credit_stages.2024FY.stage3_pct` | EXACT_MATCH |
| L105 | `2.44%` | pct | 2.44 | 2.4400 | 0.0000 | `report_metrics::credit_stages.2025FY.stage3_pct` | EXACT_MATCH |
| L105 | `2.32%` | pct | 2.32 | 2.3200 | 0.0000 | `report_metrics::credit_stages.2026H1.stage3_pct` | EXACT_MATCH |
| L105 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L106 | `1.09%` | pct | 1.09 | 1.0900 | 0.0000 | `report_metrics::credit_stages.2026Q3.ecl_to_gross_loans_pct` | EXACT_MATCH |
| L107 | `26.7%` | pct | 26.7 | 26.7000 | 0.0000 | `report_metrics::stage_coverage_reported.2024FY.stage3_pct` | EXACT_MATCH |
| L107 | `29.1%` | pct | 29.1 | 29.1000 | 0.0000 | `report_metrics::stage_coverage_reported.2025FY.stage3_pct` | EXACT_MATCH |
| L107 | `33.3%` | pct | 33.3 | 33.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026H1.stage3_pct` | EXACT_MATCH |
| L107 | `34.3%` | pct | 34.3 | 34.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026Q3.stage3_pct` | EXACT_MATCH |
| L108 | `42.96%` | pct | 42.96 | 42.9600 | 0.0000 | `report_metrics::credit_stages.2024FY.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L108 | `43.84%` | pct | 43.84 | 43.8400 | 0.0000 | `report_metrics::credit_stages.2025FY.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L108 | `48.91%` | pct | 48.91 | 48.9100 | 0.0000 | `report_metrics::credit_stages.2026H1.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L108 | `50.81%` | pct | 50.81 | 50.8100 | 0.0000 | `report_metrics::credit_stages.2026Q3.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L112 | `72.6 億美元` | amount_yi | 72.6 | 72.5900 | 0.0100 | `report_metrics::cre_metrics.ml_cre_2024FY_m`（百萬→億） | EXACT_MATCH |
| L112 | `50.9 億美元` | amount_yi | 50.9 | 50.9100 | 0.0100 | `report_metrics::cre_metrics.ml_cre_2026H1_m`（百萬→億） | EXACT_MATCH |
| L112 | `-29.87%` | pct | -29.87 | -29.8700 | 0.0000 | `report_metrics::forensic_extras.cre_extras.ml_cre_drop_24_to_26h1_pct` | EXACT_MATCH |
| L112 | `18.6%` | pct | 18.6 | 18.6000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2026H1` | EXACT_MATCH |
| L112 | `42.4%` | pct | 42.4 | 42.4000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_hk_booked_cov_pct_2026H1` | EXACT_MATCH |
| L112 | `1.10 倍` | multiple | 1.1 | 1.1000 | 0.0000 | `report_metrics::provisions_writeoffs.2025FY.ecl_to_writeoff_x` | EXACT_MATCH |
| L112 | `1.63 倍` | multiple | 1.63 | 1.6300 | 0.0000 | `report_metrics::provisions_writeoffs.2026H1.ecl_to_writeoff_x` | EXACT_MATCH |
| L112 | `1.14 倍` | multiple | 1.14 | 1.1400 | 0.0000 | `report_metrics::provisions_writeoffs.2026_9M.ecl_to_writeoff_x` | EXACT_MATCH |
| L119 | `332.0 億美元` | amount_yi | 332 | 332.0100 | 0.0100 | `report_metrics::cre_metrics.hk_cre_ex_ml_2024FY_m`（百萬→億） | EXACT_MATCH |
| L119 | `2.78%` | pct | 2.78 | 2.7800 | 0.0000 | `report_metrics::forensic_extras.cre_extras.hk_cre_ex_ml_to_gross_loans_2026Q3_pct` | EXACT_MATCH |
| L119 | `19.34%` | pct | 19.34 | 19.3400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026Q3` | EXACT_MATCH |
| L119 | `58%` | pct | 58 | 58.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2024FY_pct` | EXACT_MATCH |
| L119 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L119 | `4.86%` | pct | 4.86 | 4.8600 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_cov_pct_2026Q3` | EXACT_MATCH |
| L119 | `25.12%` | pct | 25.12 | 25.1200 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_ecl_vs_s3_pct_2026Q3` | EXACT_MATCH |
| L119 | `48.59%` | pct | 48.59 | 48.5900 | 0.0000 | `report_metrics::forensic_extras.cre_extras.hk_cre_maturity_lt1y_2026H1_pct` | EXACT_MATCH |
| L120 | `95%` | pct | 95 | 95.0000 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.simplify_progress_pct` | EXACT_MATCH |
| L120 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L120 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025Q1_vs_2025FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L120 | `54.98%` | pct | 54.98 | 54.9800 | 0.0000 | `report_metrics::forensic_extras.cre_extras.hang_seng_share_of_hk_cre_s3_2025FY_pct` | EXACT_MATCH |
| L120 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025Q1_vs_2025FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L121 | `3 億美元` | amount_yi | 3 | 3.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L121 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L121 | `2.78%` | pct | 2.78 | 2.7800 | 0.0000 | `report_metrics::forensic_extras.cre_extras.hk_cre_ex_ml_to_gross_loans_2026Q3_pct` | EXACT_MATCH |
| L124 | `5 億美元` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L125 | `5.0 億美元` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L125 | `4 億` | amount_yi | 4 | 4.0000 | 0.0000 | `report_metrics::bs_structure.2026Q3.minority_equity_m`（百萬→億） | EXACT_MATCH |
| L125 | `15.70%` | pct | 15.7 | 15.7000 | 0.0000 | `report_metrics::forensic_extras.cre_extras.uk_cib_500m_share_of_9m26_ecl_pct` | EXACT_MATCH |
| L132 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L132 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L139 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L139 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L139 | `0.1pp` | pct | 0.1 | 0.1000 | 0.0000 | `report_metrics::stage_coverage_reported.2024FY.stage1_pct` | EXACT_MATCH |
| L140 | `132%` | pct | 132 | 132.0000 | 0.0000 | `report_metrics::capital_8a.2026Q3.lcr_pct` | EXACT_MATCH |
| L141 | `4.9%` | pct | 4.9 | 4.9000 | 0.0000 | `report_metrics::capital_8a.2026H1.leverage_pct` | EXACT_MATCH |
| L141 | `0.65pp` | pct | 0.65 | 0.6600 | 0.0100 | `report_metrics::forensic_extras.roe_dual.2025FY.roa_ord_np_pct` | EXACT_MATCH |
| L142 | `56.07%` | pct | 56.07 | 56.0700 | 0.0000 | `report_metrics::bs_structure.2026Q3.ldr_pct` | EXACT_MATCH |
| L142 | `42.57%` | pct | 42.57 | 42.5700 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.ldr_pct` | EXACT_MATCH |
| L143 | `241.4 億` | amount_yi | 241.4 | 241.4100 | 0.0100 | `report_metrics::bocom_8d.carrying_2026H1_m`（百萬→億） | EXACT_MATCH |
| L143 | `121.5 億` | amount_yi | 121.5 | 121.4900 | 0.0100 | `raw_extracted::periods[2026H1].notes.bocom_fair_value`（原表×1000000→億） | EXACT_MATCH |
| L144 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L144 | `19.34%` | pct | 19.34 | 19.3400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026Q3` | EXACT_MATCH |
| L144 | `4.86%` | pct | 4.86 | 4.8600 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_cov_pct_2026Q3` | EXACT_MATCH |
| L149 | `14.9%` | pct | 14.9 | 14.9000 | 0.0000 | `report_metrics::capital_8a.2024FY.cet1_pct` | EXACT_MATCH |
| L149 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L149 | `10.04%` | pct | 10.04 | 10.0400 | 0.0000 | `report_metrics::forensic_extras.cap_extras.rwa_growth_2024_to_2026Q3_pct` | EXACT_MATCH |
| L149 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L149 | `63.90%` | pct | 63.9 | 63.9000 | 0.0000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.fvoci_share_pct` | EXACT_MATCH |
| L149 | `19.90%` | pct | 19.9 | 19.9000 | 0.0000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_growth_h1_pct` | EXACT_MATCH |
| L149 | `36.10%` | pct | 36.1 | 36.1000 | 0.0000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_share_pct` | EXACT_MATCH |
| L150 | `224.0 億` | amount_yi | 224 | 224.0000 | 0.0000 | `report_metrics::capital_8a.2026Q3.at1_m`（百萬→億） | EXACT_MATCH |
| L150 | `263.0 億` | amount_yi | 263 | 263.0000 | 0.0000 | `report_metrics::capital_8a.2026Q3.tier2_m`（百萬→億） | EXACT_MATCH |
| L150 | `13.2 億美元` | amount_yi | 13.2 | 13.2000 | 0.0000 | `report_metrics::summary_ttm_m.at1_coupons_m`（百萬→億） | EXACT_MATCH |
| L150 | `23.97%` | pct | 23.97 | 23.9700 | 0.0000 | `report_metrics::capital_8a.2026H1.cet1_deduction_pct` | EXACT_MATCH |
| L150 | `27.55%` | pct | 27.55 | 27.5500 | 0.0000 | `report_metrics::capital_8a.2026Q3.hybrid_share_of_total_pct` | EXACT_MATCH |
| L150 | `5.89%` | pct | 5.89 | 5.8900 | 0.0000 | `report_metrics::forensic_extras.cap_extras.at1_implied_coupon_rate_ttm_pct` | EXACT_MATCH |
| L150 | `4.70%` | pct | 4.7 | 4.7000 | 0.0000 | `report_metrics::forensic_extras.cap_extras.at1_coupon_share_of_net_profit_ttm_pct` | EXACT_MATCH |
| L155 | `462 億美元` | amount_yi | 462 | 462.0000 | 0.0000 | `report_metrics::parent_metrics.2025FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L155 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L155 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L163 | `2.06 倍` | multiple | 2.06 | 2.0600 | 0.0000 | `report_metrics::parent_metrics.2025FY.parent_div_cover_of_ordinary_div_x` | EXACT_MATCH |
| L165 | `US$462.0 億` | amount_yi | 462 | 462.0000 | 0.0000 | `report_metrics::parent_metrics.2025FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L165 | `283.0 億` | amount_yi | 283 | 283.0000 | 0.0000 | `report_metrics::parent_metrics.2024FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L170 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L171 | `171.1 億股` | shares_yi | 171.1 | 171.1100 | 0.0100 | `report_metrics::share_metrics.2026Q3.shares_end_m`（百萬股→億股） | EXACT_MATCH |
| L171 | `113.5 億` | amount_yi | 113.5 | 113.5100 | 0.0100 | `report_metrics::credit_stages.2026Q3.ecl_allowance_m`（百萬→億） | EXACT_MATCH |
| L171 | `90.9 億美元` | amount_yi | 90.9 | 90.9100 | 0.0100 | `report_metrics::share_metrics.2025FY.buyback_cash_m`（百萬→億） | EXACT_MATCH |
| L171 | `10 億美元` | amount_yi | 10 | 10.0000 | 0.0000 | `report_metrics::bocom_8d.viu_impairment_2025_m`（百萬→億） | EXACT_MATCH |
| L171 | `20.0 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L171 | `10 億美元` | amount_yi | 10 | 10.0000 | 0.0000 | `report_metrics::bocom_8d.viu_impairment_2025_m`（百萬→億） | EXACT_MATCH |
| L171 | `5.94 億美元` | amount_yi | 5.94 | 5.9360 | 0.0040 | `report_metrics::market_and_valuation.post_period_buyback.spent_usd_m`（百萬→億） | EXACT_MATCH |
| L171 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L171 | `10 億美元` | amount_yi | 10 | 10.0000 | 0.0000 | `report_metrics::bocom_8d.viu_impairment_2025_m`（百萬→億） | EXACT_MATCH |
| L171 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L171 | `78%` | pct | 78 | -78.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_drop_2026_vs_2025_pct` | EXACT_MATCH |
| L171 | `-9.97%` | pct | -9.97 | -9.9700 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.shares_reduction_2023_to_2026Q3_pct` | EXACT_MATCH |
| L171 | `-78.0%` | pct | -78 | -78.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_drop_2026_vs_2025_pct` | EXACT_MATCH |
| L171 | `59.4%` | pct | 59.4 | 59.4000 | 0.0000 | `report_metrics::market_and_valuation.post_period_buyback.completion_pct` | EXACT_MATCH |
| L171 | `+0.77%` | pct | 0.77 | 0.7700 | 0.0000 | `report_metrics::market_and_valuation.buyback_2026_yield_pct` | EXACT_MATCH |
| L171 | `5.68%` | pct | 5.68 | 5.6800 | 0.0000 | `report_metrics::market_and_valuation.tsr_2026_pct` | EXACT_MATCH |
| L171 | `6.44%` | pct | 6.44 | 6.4400 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.ecl_to_rev_pct` | EXACT_MATCH |
| L171 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_low_pct` | EXACT_MATCH |
| L175 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L175 | `8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L177 | `HK$20,454.6 億` | amount_yi | 20454.6 | 20454.6000 | 0.0000 | `report_metrics::market_and_valuation.mcap_hkd_bn`（十億→億） | EXACT_MATCH |
| L177 | `US$2,612.1 億` | amount_yi | 2612.1 | 2612.1000 | 0.0000 | `report_metrics::market_and_valuation.mcap_usd_bn`（十億→億） | EXACT_MATCH |
| L177 | `HK$119.60` | amount_unit | 119.6 | 119.6000 | 0.0000 | `report_metrics::market_and_valuation.price_hkd`（每股/單價） | EXACT_MATCH |
| L181 | `99.7%` | pct | 99.7 | 99.7000 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_ptbv_pct_rank` | EXACT_MATCH |
| L181 | `1.62 倍` | multiple | 1.62 | 1.6200 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_reported_x` | EXACT_MATCH |
| L181 | `0.92 倍` | multiple | 0.92 | 0.9200 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_ptbv_median_x` | EXACT_MATCH |
| L181 | `US$9.41` | amount_unit | 9.41 | 9.4100 | 0.0000 | `report_metrics::share_metrics.2026Q3.tnav_per_share_usd`（每股/單價） | EXACT_MATCH |
| L181 | `HK$73.69` | amount_unit | 73.69 | 73.6900 | 0.0000 | `report_metrics::market_and_valuation.tnav_hkd` | EXACT_MATCH |
| L182 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L182 | `US$8.91` | amount_unit | 8.91 | 8.9100 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_usd` | EXACT_MATCH |
| L182 | `HK$69.77` | amount_unit | 69.77 | 69.7700 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_hkd` | EXACT_MATCH |
| L183 | `84.4%` | pct | 84.4 | 84.4000 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_pe_pct_rank` | EXACT_MATCH |
| L183 | `9.85 倍` | multiple | 9.85 | 9.8500 | 0.0000 | `report_metrics::market_and_valuation.pe_ttm_reported_x` | EXACT_MATCH |
| L183 | `9.14 倍` | multiple | 9.14 | 9.1400 | 0.0000 | `report_metrics::market_and_valuation.pe_ttm_ex_notable_x` | EXACT_MATCH |
| L183 | `8.49 倍` | multiple | 8.49 | 8.4900 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_pe_median_x` | EXACT_MATCH |
| L183 | `US$1.55` | amount_unit | 1.55 | 1.5500 | 0.0000 | `report_metrics::share_metrics.2026Q3_TTM.eps_ttm_usd`（每股/單價） | EXACT_MATCH |
| L183 | `US$1.67` | amount_unit | 1.67 | 1.6700 | 0.0000 | `report_metrics::market_and_valuation.eps_ttm_ex_notable_usd`（每股/單價） | EXACT_MATCH |
| L184 | `8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L184 | `13.91 倍` | multiple | 13.91 | 13.9100 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.fwd_pe_x` | EXACT_MATCH |
| L184 | `9.78 倍` | multiple | 9.78 | 9.7800 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.fwd_pe_x` | EXACT_MATCH |
| L185 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L185 | `5.68%` | pct | 5.68 | 5.6800 | 0.0000 | `report_metrics::market_and_valuation.tsr_2026_pct` | EXACT_MATCH |
| L185 | `5.40%` | pct | 5.4 | 5.4000 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_dy_median_pct` | EXACT_MATCH |
| L185 | `42.5%` | pct | 42.5 | 42.5000 | 0.0000 | `report_metrics::market_and_valuation.hist_5y_dy_pct_rank` | EXACT_MATCH |
| L185 | `US$0.75` | amount_unit | 0.75 | 0.7500 | 0.0000 | `report_metrics::share_metrics.2025FY.dps_declared_usd` | EXACT_MATCH |
| L185 | `HK$5.87` | amount_unit | 5.87 | 5.8700 | 0.0000 | `report_metrics::market_and_valuation.dps_ttm_hkd` | EXACT_MATCH |
| L187 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_mid_pct` | EXACT_MATCH |
| L187 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_low_pct` | EXACT_MATCH |
| L187 | `11%` | pct | 11 | 11.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_high_pct` | EXACT_MATCH |
| L187 | `17.0%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L187 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_low_pct` | EXACT_MATCH |
| L187 | `11%` | pct | 11 | 11.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_high_pct` | EXACT_MATCH |
| L187 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L187 | `17.0%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L187 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_mid_pct` | EXACT_MATCH |
| L187 | `1.62 倍` | multiple | 1.62 | 1.6200 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_reported_x` | EXACT_MATCH |
| L187 | `1.70 倍` | multiple | 1.7 | 1.7000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.fair_ptbv_target_high_x` | EXACT_MATCH |
| L187 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L187 | `1.00 倍` | multiple | 1 | 1.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.growth_premium_reported_x` | EXACT_MATCH |
| L187 | `1.06 倍` | multiple | 1.06 | 1.0600 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.growth_premium_proforma_x` | EXACT_MATCH |
| L187 | `2.30 倍` | multiple | 2.3 | 2.3000 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_at_52w_high_x` | EXACT_MATCH |
| L193 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L193 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L193 | `1.60%` | pct | 1.6 | 1.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.nim_pct` | EXACT_MATCH |
| L193 | `46.6%` | pct | 46.6 | 46.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.cost_efficiency_pct` | EXACT_MATCH |
| L193 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L193 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L193 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L193 | `1.62 倍` | multiple | 1.62 | 1.6200 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_reported_x` | EXACT_MATCH |
| L193 | `8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L193 | `HK$119.60` | amount_unit | 119.6 | 119.6000 | 0.0000 | `report_metrics::market_and_valuation.price_hkd`（每股/單價） | EXACT_MATCH |
| L194 | `18.6%` | pct | 18.6 | 18.6000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2026H1` | EXACT_MATCH |
| L194 | `1.88%` | pct | 1.88 | 1.8800 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.nim_pct` | EXACT_MATCH |
| L194 | `39.3%` | pct | 39.3 | 39.3000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cir_pct` | EXACT_MATCH |
| L194 | `15.9%` | pct | 15.9 | 15.9000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_pct` | EXACT_MATCH |
| L194 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L194 | `0.90%` | pct | 0.9 | 0.9000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.npl_pct` | EXACT_MATCH |
| L194 | `4.36%` | pct | 4.36 | 4.3600 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.dy_pct` | EXACT_MATCH |
| L194 | `2.72 倍` | multiple | 2.72 | 2.7200 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.p_tbv_x` | EXACT_MATCH |
| L194 | `13.91 倍` | multiple | 13.91 | 13.9100 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.fwd_pe_x` | EXACT_MATCH |
| L195 | `17.0%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L195 | `2.04%` | pct | 2.04 | 2.0400 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.nim_pct` | EXACT_MATCH |
| L195 | `56.1%` | pct | 56.1 | 56.1000 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.cir_pct` | EXACT_MATCH |
| L195 | `13.8%` | pct | 13.8 | 13.8000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_chg_pct` | EXACT_MATCH |
| L195 | `1.85%` | pct | 1.85 | 1.8500 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.npl_pct` | EXACT_MATCH |
| L195 | `2.89%` | pct | 2.89 | 2.8900 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.dy_pct` | EXACT_MATCH |
| L195 | `1.38 倍` | multiple | 1.38 | 1.3800 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.p_tbv_x` | EXACT_MATCH |
| L195 | `8.45 倍` | multiple | 8.45 | 8.4500 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.fwd_pe_x` | EXACT_MATCH |
| L196 | `13.18%` | pct | 13.18 | 13.1800 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.roe_pct` | EXACT_MATCH |
| L196 | `1.55%` | pct | 1.55 | 1.5500 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.nim_pct` | EXACT_MATCH |
| L196 | `23.22%` | pct | 23.22 | 23.2200 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.cir_pct` | EXACT_MATCH |
| L196 | `23.80%` | pct | 23.8 | 23.8000 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.cet1_pct` | EXACT_MATCH |
| L196 | `0.93%` | pct | 0.93 | 0.9300 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.npl_pct` | EXACT_MATCH |
| L196 | `4.90%` | pct | 4.9 | 4.9000 | 0.0000 | `report_metrics::capital_8a.2026H1.leverage_pct` | EXACT_MATCH |
| L196 | `1.28 倍` | multiple | 1.28 | 1.2800 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.p_tbv_x` | EXACT_MATCH |
| L196 | `9.78 倍` | multiple | 9.78 | 9.7800 | 0.0000 | `report_metrics::market_and_valuation.peers.bochk_02388.fwd_pe_x` | EXACT_MATCH |
| L197 | `13.8%` | pct | 13.8 | 13.8000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_chg_pct` | EXACT_MATCH |
| L197 | `3.69%` | pct | 3.69 | 3.6900 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.nim_pct` | EXACT_MATCH |
| L197 | `57.0%` | pct | 57 | 57.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.cir_pct` | EXACT_MATCH |
| L197 | `14.2%` | pct | 14.2 | 14.2000 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.cet1_pct` | EXACT_MATCH |
| L197 | `2.00%` | pct | 2 | 2.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.npl_pct` | EXACT_MATCH |
| L197 | `2.86%` | pct | 2.86 | 2.8600 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.dy_pct` | EXACT_MATCH |
| L197 | `0.98 倍` | multiple | 0.98 | 0.9800 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.p_tbv_x` | EXACT_MATCH |
| L197 | `6.45 倍` | multiple | 6.45 | 6.4500 | 0.0000 | `report_metrics::market_and_valuation.peers.barc_l.fwd_pe_x` | EXACT_MATCH |
| L201 | `18.6%` | pct | 18.6 | 18.6000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2026H1` | EXACT_MATCH |
| L201 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L201 | `4.36%` | pct | 4.36 | 4.3600 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.dy_pct` | EXACT_MATCH |
| L201 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L201 | `0.90%` | pct | 0.9 | 0.9000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.npl_pct` | EXACT_MATCH |
| L201 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L201 | `2.72 倍` | multiple | 2.72 | 2.7200 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.p_tbv_x` | EXACT_MATCH |
| L209 | `16%` | pct | 16 | 16.0000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2024FY` | EXACT_MATCH |
| L210 | `21.0 億美元` | amount_yi | 21 | 21.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.liab_8f_2025FY.dtl_m`（百萬→億） | EXACT_MATCH |
| L210 | `241.4 億美元` | amount_yi | 241.4 | 241.4100 | 0.0100 | `report_metrics::bocom_8d.carrying_2026H1_m`（百萬→億） | EXACT_MATCH |
| L210 | `121.5 億美元` | amount_yi | 121.5 | 121.4900 | 0.0100 | `raw_extracted::periods[2026H1].notes.bocom_fair_value`（原表×1000000→億） | EXACT_MATCH |
| L210 | `19.03%` | pct | 19.03 | 19.0300 | 0.0000 | `report_metrics::bocom_8d.share_pct_before_jun2025` | EXACT_MATCH |
| L210 | `16.00%` | pct | 16 | 16.0000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2024FY` | EXACT_MATCH |
| L210 | `7.46%` | pct | 7.46 | 7.4600 | 0.0000 | `report_metrics::bocom_8d.gap_pct_of_2026H1_tangible_equity` | EXACT_MATCH |
| L210 | `9.39%` | pct | 9.39 | 9.3900 | 0.0000 | `report_metrics::bocom_8d.gap_pct_of_2026H1_cet1` | EXACT_MATCH |
| L210 | `16%` | pct | 16 | 16.0000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2024FY` | EXACT_MATCH |
| L210 | `1.99 倍` | multiple | 1.99 | 1.9900 | 0.0000 | `report_metrics::bocom_8d.carrying_to_fv_2026H1_x` | EXACT_MATCH |
| L211 | `34.9%` | pct | 34.9 | 34.9000 | 0.0000 | `report_metrics::bocom_8d.div_cash_payout_2025_pct` | EXACT_MATCH |
| L212 | `462 億美元` | amount_yi | 462 | 462.0000 | 0.0000 | `report_metrics::parent_metrics.2025FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L212 | `US$9.41` | amount_unit | 9.41 | 9.4100 | 0.0000 | `report_metrics::share_metrics.2026Q3.tnav_per_share_usd`（每股/單價） | EXACT_MATCH |
| L212 | `US$8.91` | amount_unit | 8.91 | 8.9100 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_usd` | EXACT_MATCH |
| L212 | `HK$69.77` | amount_unit | 69.77 | 69.7700 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_hkd` | EXACT_MATCH |
| L216 | `70.0 億美元` | amount_yi | 70 | 70.0100 | 0.0100 | `raw_extracted::periods[2025FY].notes.hang_seng_nci_carrying`（原表×1000000→億） | EXACT_MATCH |
| L216 | `74.4 億` | amount_yi | 74.4 | 74.4100 | 0.0100 | `report_metrics::bs_structure.2025FY.minority_equity_m`（百萬→億） | EXACT_MATCH |
| L216 | `4.0 億美元` | amount_yi | 4 | 4.0000 | 0.0000 | `report_metrics::bs_structure.2026Q3.minority_equity_m`（百萬→億） | EXACT_MATCH |
| L216 | `1.95 倍` | multiple | 1.95 | 1.9500 | 0.0000 | `report_metrics::forensic_extras.cap_extras.hang_seng_price_to_nci_x` | EXACT_MATCH |
| L217 | `3 億美元` | amount_yi | 3 | 3.0000 | 0.0000 | `verified_metrics::verification_summary.derived_ttm_periods` | EXACT_MATCH |
| L217 | `5 億美元` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L217 | `54.98%` | pct | 54.98 | 54.9800 | 0.0000 | `report_metrics::forensic_extras.cre_extras.hang_seng_share_of_hk_cre_s3_2025FY_pct` | EXACT_MATCH |
| L217 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025Q1_vs_2025FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L217 | `43.3%` | pct | 43.3 | 43.3000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.HK.rote_pct` | EXACT_MATCH |
| L217 | `US$9.64` | amount_unit | 9.64 | 9.6400 | 0.0000 | `report_metrics::share_metrics.2025FY.tnav_per_share_usd`（每股/單價） | EXACT_MATCH |
| L217 | `US$9.41` | amount_unit | 9.41 | 9.4100 | 0.0000 | `report_metrics::share_metrics.2026Q3.tnav_per_share_usd`（每股/單價） | EXACT_MATCH |
| L221 | `-67.1 億` | amount_yi | -67.1 | -67.1000 | 0.0000 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_2025FY_m`（百萬→億） | EXACT_MATCH |
| L221 | `7.81%` | pct | 7.81 | 7.8100 | 0.0000 | `report_metrics::forensic_extras.notable_8e.notable_drag_pct_of_ex_notable_pbt_TTM` | EXACT_MATCH |
| L221 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L225 | `11.0 億美元` | amount_yi | 11 | 11.0100 | 0.0100 | `raw_extracted::periods[2023FY].income_statement.other_equity_holders_profit`（原表×1000000→億） | EXACT_MATCH |
| L225 | `3.8%` | pct | 3.8 | 3.8000 | 0.0000 | `report_metrics::forensic_extras.cap_extras.rwa_growth_2025_to_2026Q3_pct` | EXACT_MATCH |
| L228 | `HK$169.70` | amount_unit | 169.7 | 169.7000 | 0.0000 | `report_metrics::market_and_valuation.high_52w_hkd` | EXACT_MATCH |
| L229 | `30 億` | amount_yi | 30 | -30.0000 | 0.0000 | `raw_extracted::periods[2023FY].income_statement.associate_impairment`（原表×1000000→億） | EXACT_MATCH |
| L229 | `10 億美元` | amount_yi | 10 | 10.0000 | 0.0000 | `report_metrics::bocom_8d.viu_impairment_2025_m`（百萬→億） | EXACT_MATCH |
| L229 | `+3%` | pct | 3 | 3.0000 | 0.0000 | `report_metrics::stage_coverage_reported.2026Q3.stage2_pct` | EXACT_MATCH |
| L229 | `2.30 倍` | multiple | 2.3 | 2.3000 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_at_52w_high_x` | EXACT_MATCH |
| L236 | `462 億美元` | amount_yi | 462 | 462.0000 | 0.0000 | `report_metrics::parent_metrics.2025FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L236 | `56.1%` | pct | 56.1 | 56.1000 | 0.0000 | `report_metrics::market_and_valuation.peers.sc_02888.cir_pct` | EXACT_MATCH |
| L236 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L236 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L236 | `4.91%` | pct | 4.91 | 4.9100 | 0.0000 | `report_metrics::market_and_valuation.cash_dividend_yield_pct` | EXACT_MATCH |
| L236 | `＋8.06 倍` | multiple | 8.06 | 8.0600 | 0.0000 | `report_metrics::market_and_valuation.pe_forward_x` | EXACT_MATCH |
| L237 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L237 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L237 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L237 | `-24.2%` | pct | -24.2 | -24.2000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bear_chg_pct` | EXACT_MATCH |
| L237 | `+13.8%` | pct | 13.8 | 13.8000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_chg_pct` | EXACT_MATCH |
| L244 | `10 億美元` | amount_yi | 10 | 10.0000 | 0.0000 | `report_metrics::bocom_8d.viu_impairment_2025_m`（百萬→億） | EXACT_MATCH |
| L244 | `20 億美元` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L244 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L244 | `17%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L244 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_mid_pct` | EXACT_MATCH |
| L245 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L245 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L246 | `5 億美元` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L246 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L246 | `4.86%` | pct | 4.86 | 4.8600 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_cov_pct_2026Q3` | EXACT_MATCH |
| L247 | `5.3%` | pct | 5.3 | 5.3000 | 0.0000 | `report_metrics::capital_8a.2025FY.leverage_pct` | EXACT_MATCH |
| L247 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L247 | `1.55 倍` | multiple | 1.55 | 1.5500 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.fair_ptbv_target_low_x` | EXACT_MATCH |
| L247 | `HK$119.60` | amount_unit | 119.6 | 119.6000 | 0.0000 | `report_metrics::market_and_valuation.price_hkd`（每股/單價） | EXACT_MATCH |
| L248 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L255 | `94.30%` | pct | 94.3 | 94.3000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L257 | `3.8%` | pct | 3.8 | 3.8000 | 0.0000 | `report_metrics::forensic_extras.cap_extras.rwa_growth_2025_to_2026Q3_pct` | EXACT_MATCH |
| L258 | `172.20 億股` | shares_yi | 172.2 | 172.2000 | 0.0000 | `report_metrics::share_metrics.2026Q3.shares_diluted_end_m`（百萬股→億股） | EXACT_MATCH |
| L258 | `171.11 億股` | shares_yi | 171.11 | 171.1100 | 0.0000 | `report_metrics::share_metrics.2026Q3.shares_end_m`（百萬股→億股） | EXACT_MATCH |
| L263 | `18,368 億美元` | amount_yi | 18368 | 18368.0000 | 0.0000 | `report_metrics::bs_structure.2026Q3.customer_deposits_bn`（十億→億） | EXACT_MATCH |
| L263 | `56.07%` | pct | 56.07 | 56.0700 | 0.0000 | `report_metrics::bs_structure.2026Q3.ldr_pct` | EXACT_MATCH |
| L263 | `42.57%` | pct | 42.57 | 42.5700 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.HK.ldr_pct` | EXACT_MATCH |
| L263 | `132%` | pct | 132 | 132.0000 | 0.0000 | `report_metrics::capital_8a.2026Q3.lcr_pct` | EXACT_MATCH |
| L264 | `5 億` | amount_yi | 5 | 5.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L264 | `2.15%` | pct | 2.15 | 2.1500 | 0.0000 | `report_metrics::credit_stages.2026Q3.stage3_pct` | EXACT_MATCH |
| L264 | `34.3%` | pct | 34.3 | 34.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026Q3.stage3_pct` | EXACT_MATCH |
| L264 | `83%` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L264 | `4.86%` | pct | 4.86 | 4.8600 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_cov_pct_2026Q3` | EXACT_MATCH |
| L265 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L265 | `18.8%` | pct | 18.8 | 18.8000 | 0.0000 | `report_metrics::roe_decomposition_9M2026.rote_ex_notable_ann_pct` | EXACT_MATCH |
| L265 | `0.66%` | pct | 0.66 | 0.6600 | 0.0000 | `report_metrics::forensic_extras.roe_dual.2025FY.roa_ord_np_pct` | EXACT_MATCH |
| L265 | `0.86%` | pct | 0.86 | 0.8600 | 0.0000 | `report_metrics::forensic_extras.roe_dual.9M2026_ann.roa_ord_ann_pct` | EXACT_MATCH |
| L265 | `1.60%` | pct | 1.6 | 1.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.nim_pct` | EXACT_MATCH |
| L265 | `30.02%` | pct | 30.02 | 30.0200 | 0.0000 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.combined_fee_engines_share_pct` | EXACT_MATCH |
| L265 | `46.6%` | pct | 46.6 | 46.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.cost_efficiency_pct` | EXACT_MATCH |
| L266 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L266 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L266 | `16%` | pct | 16 | 16.0000 | 0.0000 | `report_metrics::cre_metrics.ml_cre_cov_pct_2024FY` | EXACT_MATCH |
| L267 | `462 億美元` | amount_yi | 462 | 462.0000 | 0.0000 | `report_metrics::parent_metrics.2025FY.distributable_reserves_m`（百萬→億） | EXACT_MATCH |
| L267 | `3.99 倍` | multiple | 3.99 | 3.9900 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.distributable_reserves_vs_ord_div_x` | EXACT_MATCH |
| L267 | `2.06 倍` | multiple | 2.06 | 2.0600 | 0.0000 | `report_metrics::parent_metrics.2025FY.parent_div_cover_of_ordinary_div_x` | EXACT_MATCH |
| L284 | `8.3%` | pct | 8.3 | 8.2900 | 0.0100 | `report_metrics::credit_stages.2026H1.stage2_pct` | EXACT_MATCH |
| L284 | `10.0%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_low_pct` | EXACT_MATCH |
| L284 | `13.3%` | pct | 13.3 | 13.3000 | 0.0000 | `report_metrics::roe_decomposition_2025FY.rote_pct` | EXACT_MATCH |
| L284 | `18.0%` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L296 | `14.9%` | pct | 14.9 | 14.9000 | 0.0000 | `report_metrics::capital_8a.2024FY.cet1_pct` | EXACT_MATCH |
| L296 | `17.2%` | pct | 17.2 | 17.2000 | 0.0000 | `report_metrics::capital_8a.2024FY.tier1_pct` | EXACT_MATCH |
| L296 | `20.6%` | pct | 20.6 | 20.6000 | 0.0000 | `report_metrics::capital_8a.2024FY.total_cap_pct` | EXACT_MATCH |
| L296 | `14.9%` | pct | 14.9 | 14.9000 | 0.0000 | `report_metrics::capital_8a.2024FY.cet1_pct` | EXACT_MATCH |
| L296 | `17.3%` | pct | 17.3 | 17.3000 | 0.0000 | `report_metrics::capital_8a.2025FY.tier1_pct` | EXACT_MATCH |
| L296 | `20.5%` | pct | 20.5 | 20.5000 | 0.0000 | `report_metrics::capital_8a.2025FY.total_cap_pct` | EXACT_MATCH |
| L296 | `14.1%` | pct | 14.1 | 14.1000 | 0.0000 | `report_metrics::capital_8a.2026H1.cet1_pct` | EXACT_MATCH |
| L296 | `16.7%` | pct | 16.7 | 16.7000 | 0.0000 | `report_metrics::capital_8a.2026H1.tier1_pct` | EXACT_MATCH |
| L296 | `19.7%` | pct | 19.7 | 19.7000 | 0.0000 | `report_metrics::capital_8a.2026H1.total_cap_pct` | EXACT_MATCH |
| L296 | `13.9%` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L296 | `16.3%` | pct | 16.3 | 16.3000 | 0.0000 | `report_metrics::capital_8a.2026Q3.tier1_pct` | EXACT_MATCH |
| L296 | `19.2%` | pct | 19.2 | 19.2000 | 0.0000 | `report_metrics::capital_8a.2026Q3.total_cap_pct` | EXACT_MATCH |
| L298 | `33.2 億美元` | amount_yi | 33.2 | 33.2000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.liab_8f_2025FY.lease_liab_m`（百萬→億） | EXACT_MATCH |
| L298 | `375.8 億美元` | amount_yi | 375.8 | 375.8100 | 0.0100 | `report_metrics::forensic_extras.parent_and_8f.liab_8f_2025FY.subordinated_liab_total_m`（百萬→億） | EXACT_MATCH |
| L298 | `0.11%` | pct | 0.11 | 0.1000 | 0.0100 | `report_metrics::stage_coverage_reported.2024FY.stage1_pct` | EXACT_MATCH |
| L298 | `6.02%` | pct | 6.02 | 6.0200 | 0.0000 | `report_metrics::forensic_extras.cap_extras.dta_to_cet1_2026H1_pct` | EXACT_MATCH |
| L299 | `2,930.2 億美元` | amount_yi | 2930.2 | 2930.2000 | 0.0000 | `report_metrics::parent_metrics.2025FY.total_assets_m`（百萬→億） | EXACT_MATCH |
| L299 | `11.03 倍` | multiple | 11.03 | 11.0300 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.cons_to_parent_assets_x` | EXACT_MATCH |
| L299 | `19.64 倍` | multiple | 19.64 | 19.6400 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.control_investment_pure_leverage_x` | EXACT_MATCH |
| L309 | `1.71 倍` | multiple | 1.71 | 1.7100 | 0.0000 | `report_metrics::market_and_valuation.p_tbv_proforma_x` | EXACT_MATCH |
| L309 | `US$8.91` | amount_unit | 8.91 | 8.9100 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_usd` | EXACT_MATCH |
| L309 | `HK$69.77` | amount_unit | 69.77 | 69.7700 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_hkd` | EXACT_MATCH |
| L309 | `US$8.91` | amount_unit | 8.91 | 8.9100 | 0.0000 | `report_metrics::market_and_valuation.proforma_tnav_usd` | EXACT_MATCH |
| L310 | `-24.2%` | pct | -24.2 | -24.2000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bear_chg_pct` | EXACT_MATCH |
| L310 | `14.0%` | pct | 14 | 14.0000 | 0.0000 | `report_metrics::market_and_valuation.peers.dbs_si.cet1_full_pct` | EXACT_MATCH |
| L310 | `11.0%` | pct | 11 | 11.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_high_pct` | EXACT_MATCH |
| L310 | `1.30 倍` | multiple | 1.3 | 1.3000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bear_mult_x` | EXACT_MATCH |
| L310 | `HK$90.7` | amount_unit | 90.7 | 90.7000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bear_price_hkd`（每股/單價） | EXACT_MATCH |
| L311 | `+13.8%` | pct | 13.8 | 13.8000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_chg_pct` | EXACT_MATCH |
| L311 | `+18.7%` | pct | 18.7 | 18.7000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_total_return_pct` | EXACT_MATCH |
| L311 | `17.5%` | pct | 17.5 | 17.5000 | 0.0000 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.rev_share_ex_cc_pct` | EXACT_MATCH |
| L311 | `10.0%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_low_pct` | EXACT_MATCH |
| L311 | `1.95 倍` | multiple | 1.95 | 1.9500 | 0.0000 | `report_metrics::forensic_extras.cap_extras.hang_seng_price_to_nci_x` | EXACT_MATCH |
| L311 | `HK$136.1` | amount_unit | 136.1 | 136.1000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.base_price_hkd`（每股/單價） | EXACT_MATCH |
| L312 | `+31.3%` | pct | 31.3 | 31.3000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bull_chg_pct` | EXACT_MATCH |
| L312 | `18.5%` | pct | 18.5 | 18.5000 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.operating_profit` | EXACT_MATCH |
| L312 | `2.25 倍` | multiple | 2.25 | 2.2500 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bull_mult_x` | EXACT_MATCH |
| L312 | `HK$157.0` | amount_unit | 157 | 157.0000 | 0.0000 | `report_metrics::market_and_valuation.scenarios_hkd.bull_price_hkd`（每股/單價） | EXACT_MATCH |
| L313 | `30 億美元` | amount_yi | 30 | -30.0000 | 0.0000 | `raw_extracted::periods[2023FY].income_statement.associate_impairment`（原表×1000000→億） | EXACT_MATCH |
| L313 | `17%` | pct | 17 | 17.0000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.rote_target_pct` | EXACT_MATCH |
| L313 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::market_and_valuation.economic_profit_anchor.k_mid_pct` | EXACT_MATCH |
| L331 | `7%` | pct | 7 | 6.9900 | 0.0100 | `report_metrics::bs_structure.2021FY.equity_to_assets_pct` | EXACT_MATCH |
| L333 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025Q1_vs_2025FY_BS.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig1:年化有形股本回報率（%）[0]=43.3` | pct | 43.3 | 43.3000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.HK.rote_pct` | EXACT_MATCH |
| L0 | `fig1:年化有形股本回報率（%）[1]=21.3` | pct | 21.3 | 21.3000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.UK.rote_pct` | EXACT_MATCH |
| L0 | `fig1:年化有形股本回報率（%）[2]=18.0` | pct | 18 | 18.0000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.CIB.rote_pct` | EXACT_MATCH |
| L0 | `fig1:年化有形股本回報率（%）[3]=23.4` | pct | 23.4 | 23.4000 | 0.0000 | `report_metrics::segments_const_fx.2026_9M.IWPB.rote_pct` | EXACT_MATCH |
| L0 | `fig2:列賬除稅前利潤（億美元）[0]=323.1` | amount_yi | 323.1 | 323.0900 | 0.0100 | `raw_extracted::periods[2024FY].income_statement.profit_before_tax`（原表×1000000→億） | EXACT_MATCH |
| L0 | `fig2:淨息差（%）[0]=1.56` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::income_quality.2024FY.nim_pct` | EXACT_MATCH |
| L0 | `fig2:淨息差（%）[1]=1.59` | pct | 1.59 | 1.5900 | 0.0000 | `report_metrics::income_quality.2025FY.nim_pct` | EXACT_MATCH |
| L0 | `fig2:淨息差（%）[2]=1.61` | pct | 1.61 | 1.6100 | 0.0000 | `report_metrics::income_quality.2026H1.nim_pct` | EXACT_MATCH |
| L0 | `fig2:淨息差（%）[3]=1.6` | pct | 1.6 | 1.6000 | 0.0000 | `report_metrics::income_quality.2026_9M.nim_pct` | EXACT_MATCH |
| L0 | `fig3:第三階段專屬覆蓋率（%）[0]=26.7` | pct | 26.7 | 26.7000 | 0.0000 | `report_metrics::stage_coverage_reported.2024FY.stage3_pct` | EXACT_MATCH |
| L0 | `fig3:第三階段專屬覆蓋率（%）[1]=29.1` | pct | 29.1 | 29.1000 | 0.0000 | `report_metrics::stage_coverage_reported.2025FY.stage3_pct` | EXACT_MATCH |
| L0 | `fig3:第三階段專屬覆蓋率（%）[2]=33.3` | pct | 33.3 | 33.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026H1.stage3_pct` | EXACT_MATCH |
| L0 | `fig3:第三階段專屬覆蓋率（%）[3]=34.3` | pct | 34.3 | 34.3000 | 0.0000 | `report_metrics::stage_coverage_reported.2026Q3.stage3_pct` | EXACT_MATCH |
| L0 | `fig3:全行總撥備／不良貸款（%）[0]=42.96` | pct | 42.96 | 42.9600 | 0.0000 | `report_metrics::credit_stages.2024FY.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L0 | `fig3:全行總撥備／不良貸款（%）[1]=43.84` | pct | 43.84 | 43.8400 | 0.0000 | `report_metrics::credit_stages.2025FY.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L0 | `fig3:全行總撥備／不良貸款（%）[2]=48.91` | pct | 48.91 | 48.9100 | 0.0000 | `report_metrics::credit_stages.2026H1.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L0 | `fig3:全行總撥備／不良貸款（%）[3]=50.81` | pct | 50.81 | 50.8100 | 0.0000 | `report_metrics::credit_stages.2026Q3.ecl_to_stage3_all_pct` | EXACT_MATCH |
| L0 | `fig3:香港商廈減值平均按揭成數（%）[0]=58.0` | pct | 58 | 58.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2024FY_pct` | EXACT_MATCH |
| L0 | `fig3:香港商廈減值平均按揭成數（%）[1]=71.0` | pct | 71 | 71.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2025FY_pct` | EXACT_MATCH |
| L0 | `fig3:香港商廈減值平均按揭成數（%）[2]=82.0` | pct | 82 | 82.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026H1_pct` | EXACT_MATCH |
| L0 | `fig3:香港商廈減值平均按揭成數（%）[3]=83.0` | pct | 83 | 83.0000 | 0.0000 | `report_metrics::cre_metrics.hk_cre_impaired_ltv_2026Q3_pct` | EXACT_MATCH |
| L0 | `fig3:香港商廈第三階段不良佔比（%）[0]=13.72` | pct | 13.72 | 13.7200 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2024FY` | EXACT_MATCH |
| L0 | `fig3:香港商廈第三階段不良佔比（%）[1]=20.59` | pct | 20.59 | 20.5900 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2025FY` | EXACT_MATCH |
| L0 | `fig3:香港商廈第三階段不良佔比（%）[2]=20.44` | pct | 20.44 | 20.4400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026H1` | EXACT_MATCH |
| L0 | `fig3:香港商廈第三階段不良佔比（%）[3]=19.34` | pct | 19.34 | 19.3400 | 0.0000 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_pct_2026Q3` | EXACT_MATCH |
| L0 | `fig4:普通股權一級資本比率（%）[0]=14.9` | pct | 14.9 | 14.9000 | 0.0000 | `report_metrics::capital_8a.2024FY.cet1_pct` | EXACT_MATCH |
| L0 | `fig4:普通股權一級資本比率（%）[1]=14.9` | pct | 14.9 | 14.9000 | 0.0000 | `report_metrics::capital_8a.2024FY.cet1_pct` | EXACT_MATCH |
| L0 | `fig4:普通股權一級資本比率（%）[2]=14.1` | pct | 14.1 | 14.1000 | 0.0000 | `report_metrics::capital_8a.2026H1.cet1_pct` | EXACT_MATCH |
| L0 | `fig4:普通股權一級資本比率（%）[3]=13.9` | pct | 13.9 | 13.9000 | 0.0000 | `report_metrics::capital_8a.2026Q3.cet1_pct` | EXACT_MATCH |
| L0 | `fig5:股份回購規模（億美元）[0]=113.5` | amount_yi | 113.5 | 113.5100 | 0.0100 | `report_metrics::credit_stages.2026Q3.ecl_allowance_m`（百萬→億） | EXACT_MATCH |
| L0 | `fig5:股份回購規模（億美元）[1]=90.9` | amount_yi | 90.9 | 90.9100 | 0.0100 | `report_metrics::share_metrics.2025FY.buyback_cash_m`（百萬→億） | EXACT_MATCH |
| L0 | `fig5:股份回購規模（億美元）[2]=20.0` | amount_yi | 20 | 20.0000 | 0.0000 | `report_metrics::forensic_extras.parent_and_8f.parent_2025FY.buyback_2026_announced_m`（百萬→億） | EXACT_MATCH |
| L7 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L19 | `24%` | pct | 24 | 23.9700 | 0.0300 | `report_metrics::capital_8a.2026H1.cet1_deduction_pct` | ROUNDED_MATCH |
| L19 | `14.3%` | pct | 14.3 | 14.3400 | 0.0400 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_share_of_rev_ex_notable_pct` | ROUNDED_MATCH |
| L19 | `90%` | pct | 90 | 90.0200 | 0.0200 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.ldr_pct` | ROUNDED_MATCH |
| L24 | `US$563.6 億` | amount_yi | 563.6 | 563.6200 | 0.0200 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L24 | `345.5 億` | amount_yi | 345.5 | 345.5200 | 0.0200 | `report_metrics::income_quality.2026_9M.banking_nii_m`（百萬→億） | ROUNDED_MATCH |
| L24 | `+8.6%` | pct | 8.6 | 8.5800 | 0.0200 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | ROUNDED_MATCH |
| L25 | `US$291.5 億` | amount_yi | 291.5 | 291.5400 | 0.0400 | `raw_extracted::periods[2026Q3].income_statement.profit_before_tax`（原表×1000000→億） | ROUNDED_MATCH |
| L45 | `7,193.8 億美元` | amount_yi | 7193.8 | 7193.7600 | 0.0400 | `report_metrics::capital_8a.2026Q3.hqla_m`（百萬→億） | ROUNDED_MATCH |
| L61 | `1,050 億美元` | amount_yi | 1050 | 1050.2700 | 0.2700 | `verified_metrics::periods_verified[2026H1].scale_yi.true_ibd_incl_lease` | ROUNDED_MATCH |
| L62 | `89.2 億美元` | amount_yi | 89.2 | 89.1600 | 0.0400 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wtb_fee_other_m`（百萬→億） | ROUNDED_MATCH |
| L66 | `291.5 億美元` | amount_yi | 291.5 | 291.5400 | 0.0400 | `raw_extracted::periods[2026Q3].income_statement.profit_before_tax`（原表×1000000→億） | ROUNDED_MATCH |
| L81 | `15.6%` | pct | 15.6 | 15.6300 | 0.0300 | `report_metrics::forensic_extras.cap_extras.at1_share_of_tier1_2026H1_pct` | ROUNDED_MATCH |
| L86 | `30 億美元` | amount_yi | 30 | 30.3700 | 0.3700 | `raw_extracted::periods[2025FY].balance_sheet.current_tax_liabilities`（原表×1000000→億） | ROUNDED_MATCH |
| L107 | `+7.6pp` | pct | 7.6 | 7.5800 | 0.0200 | `report_metrics::forensic_extras.cap_extras.goodwill_intang_to_cet1_pre_2025FY_pct` | ROUNDED_MATCH |
| L112 | `0.5%` | pct | 0.5 | -0.5200 | 0.0200 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2022FY_vs_2021FY_BS.true_ibd_incl_lease` | ROUNDED_MATCH |
| L119 | `289.2 億美元` | amount_yi | 289.2 | 289.2400 | 0.0400 | `report_metrics::cre_metrics.hk_cre_ex_ml_2026Q3_m`（百萬→億） | ROUNDED_MATCH |
| L119 | `55.9 億美元` | amount_yi | 55.9 | 55.9300 | 0.0300 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_2026Q3_m`（百萬→億） | ROUNDED_MATCH |
| L119 | `14.1 億美元` | amount_yi | 14.1 | 14.0500 | 0.0500 | `report_metrics::cre_metrics.hk_cre_ex_ml_ecl_2026Q3_m`（百萬→億） | ROUNDED_MATCH |
| L120 | `15%` | pct | 15 | 14.9000 | 0.1000 | `report_metrics::capital_8a.2024FY.cet1_pct` | ROUNDED_MATCH |
| L120 | `20%` | pct | 20 | 19.9000 | 0.1000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_growth_h1_pct` | ROUNDED_MATCH |
| L121 | `7 億美元` | amount_yi | 7 | 6.9000 | 0.1000 | `raw_extracted::periods[2022FY].income_statement.minority_profit`（原表×1000000→億） | ROUNDED_MATCH |
| L122 | `55 億美元` | amount_yi | 55 | -54.5600 | 0.4400 | `raw_extracted::periods[2026H1].cash_flow.fx_effect_on_cash`（原表×1000000→億） | ROUNDED_MATCH |
| L122 | `90%` | pct | 90 | 90.0200 | 0.0200 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.ldr_pct` | ROUNDED_MATCH |
| L125 | `1 億` | amount_yi | 1 | -1.0700 | 0.0700 | `report_metrics::forensic_extras.notable_8e.provisions_3way_2026H1.bs_ex_commitments_release_m`（百萬→億） | ROUNDED_MATCH |
| L125 | `31.9 億美元` | amount_yi | 31.9 | 31.8500 | 0.0500 | `report_metrics::provisions_writeoffs.2026_9M.total_ecl_pnl_m`（百萬→億） | ROUNDED_MATCH |
| L127 | `8 億美元` | amount_yi | 8 | -8.0300 | 0.0300 | `report_metrics::forensic_extras.notable_8e.provisions_3way_2026H1.bs_ex_commitments_used_m`（百萬→億） | ROUNDED_MATCH |
| L140 | `7,193.8 億美元` | amount_yi | 7193.8 | 7193.7600 | 0.0400 | `report_metrics::capital_8a.2026Q3.hqla_m`（百萬→億） | ROUNDED_MATCH |
| L140 | `100%` | pct | 100 | 99.7000 | 0.3000 | `report_metrics::market_and_valuation.hist_5y_ptbv_pct_rank` | ROUNDED_MATCH |
| L143 | `US$119.9 億` | amount_yi | 119.9 | 119.9200 | 0.0200 | `report_metrics::bocom_8d.gap_2026H1_m`（百萬→億） | ROUNDED_MATCH |
| L149 | `9,223.9 億美元` | amount_yi | 9223.9 | 9223.9400 | 0.0400 | `report_metrics::capital_8a.2026Q3.rwa_m`（百萬→億） | ROUNDED_MATCH |
| L149 | `10.4 億美元` | amount_yi | 10.4 | 10.3600 | 0.0400 | `report_metrics::forensic_extras.notable_8e.provisions_3way_2025FY.bs_ex_commitments_open_m`（百萬→億） | ROUNDED_MATCH |
| L150 | `1,679.6 億美元` | amount_yi | 1679.6 | 1679.5800 | 0.0200 | `report_metrics::capital_8a.2026H1.cet1_pre_adj_m`（百萬→億） | ROUNDED_MATCH |
| L150 | `127.3 億` | amount_yi | 127.3 | 127.2800 | 0.0200 | `raw_extracted::periods[2026H1].balance_sheet.goodwill_and_intangibles`（原表×1000000→億） | ROUNDED_MATCH |
| L150 | `76.9 億` | amount_yi | 76.9 | 76.8800 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q2_standalone].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L150 | `15 億美元` | amount_yi | 15 | 14.6200 | 0.3800 | `raw_extracted::periods[2026H1].notes.write_offs_loans`（原表×1000000→億） | ROUNDED_MATCH |
| L151 | `46.1 億美元` | amount_yi | 46.1 | 46.1200 | 0.0200 | `report_metrics::forensic_extras.cap_extras.basel_3_1_cet1_equiv_high_m`（百萬→億） | ROUNDED_MATCH |
| L151 | `18 億美元` | amount_yi | 18 | -18.1300 | 0.1300 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_2024FY_m`（百萬→億） | ROUNDED_MATCH |
| L151 | `14.3%` | pct | 14.3 | 14.3400 | 0.0400 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_share_of_rev_ex_notable_pct` | ROUNDED_MATCH |
| L162 | `US$238.2 億` | amount_yi | 238.2 | 238.1600 | 0.0400 | `report_metrics::parent_metrics.2025FY.subsidiary_dividends_m`（百萬→億） | ROUNDED_MATCH |
| L164 | `US$165.7 億` | amount_yi | 165.7 | 165.6500 | 0.0500 | `report_metrics::parent_metrics.2025FY.capital_reduction_reclass_m`（百萬→億） | ROUNDED_MATCH |
| L170 | `50%` | pct | 50 | 50.2000 | 0.2000 | `report_metrics::income_quality.2024FY.cost_efficiency_pct` | ROUNDED_MATCH |
| L171 | `190.1 億股` | shares_yi | 190.1 | 190.0600 | 0.0400 | `report_metrics::share_metrics.2023FY.shares_end_m`（百萬股→億股） | ROUNDED_MATCH |
| L171 | `8%` | pct | 8 | -7.9200 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | ROUNDED_MATCH |
| L175 | `25%` | pct | 25 | -24.9200 | 0.0800 | `report_metrics::market_and_valuation.ret_3m_pct` | ROUNDED_MATCH |
| L182 | `85 億` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L201 | `37%` | pct | 37 | 37.2500 | 0.2500 | `verified_metrics::periods_verified[2026Q1].ratios.net_margin_parent_pct` | ROUNDED_MATCH |
| L201 | `42%` | pct | 42 | 42.1000 | 0.1000 | `report_metrics::market_and_valuation.scenarios_hkd.consensus_upside_pct` | ROUNDED_MATCH |
| L207 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L207 | `25%` | pct | 25 | -24.9200 | 0.0800 | `report_metrics::market_and_valuation.ret_3m_pct` | ROUNDED_MATCH |
| L209 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L210 | `119.9 億美元` | amount_yi | 119.9 | 119.9200 | 0.0200 | `report_metrics::bocom_8d.gap_2026H1_m`（百萬→億） | ROUNDED_MATCH |
| L210 | `20%` | pct | 20 | 19.9000 | 0.1000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_growth_h1_pct` | ROUNDED_MATCH |
| L211 | `21.3 億` | amount_yi | 21.3 | 21.3200 | 0.0200 | `report_metrics::bocom_8d.profit_share_2025FY_m`（百萬→億） | ROUNDED_MATCH |
| L211 | `7.4 億` | amount_yi | 7.4 | 7.4400 | 0.0400 | `report_metrics::bocom_8d.div_received_2025FY_m`（百萬→億） | ROUNDED_MATCH |
| L211 | `20%` | pct | 20 | 19.9000 | 0.1000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_growth_h1_pct` | ROUNDED_MATCH |
| L212 | `50%` | pct | 50 | 50.2000 | 0.2000 | `report_metrics::income_quality.2024FY.cost_efficiency_pct` | ROUNDED_MATCH |
| L217 | `9 億美元` | amount_yi | 9 | -8.7600 | 0.2400 | `raw_extracted::periods[2025Q1].income_statement.ecl_charge`（原表×1000000→億） | ROUNDED_MATCH |
| L221 | `-18.1 億` | amount_yi | -18.1 | -18.1300 | 0.0300 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_2024FY_m`（百萬→億） | ROUNDED_MATCH |
| L221 | `-12.6 億美元` | amount_yi | -12.6 | -12.6200 | 0.0200 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_9M26_m`（百萬→億） | ROUNDED_MATCH |
| L221 | `-30.5 億美元` | amount_yi | -30.5 | -30.4600 | 0.0400 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_TTM_m`（百萬→億） | ROUNDED_MATCH |
| L221 | `-3 億` | amount_yi | -3 | -2.5700 | 0.4300 | `report_metrics::forensic_extras.notable_8e.provisions_3way_2025FY.bs_ex_commitments_release_m`（百萬→億） | ROUNDED_MATCH |
| L221 | `16 億` | amount_yi | 16 | 15.5900 | 0.4100 | `raw_extracted::periods[2026H1].income_statement.investment_income`（原表×1000000→億） | ROUNDED_MATCH |
| L221 | `18 億` | amount_yi | 18 | -18.1300 | 0.1300 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_2024FY_m`（百萬→億） | ROUNDED_MATCH |
| L222 | `7 億美元` | amount_yi | 7 | 6.9000 | 0.1000 | `raw_extracted::periods[2022FY].income_statement.minority_profit`（原表×1000000→億） | ROUNDED_MATCH |
| L228 | `24.9%` | pct | 24.9 | -24.9200 | 0.0200 | `report_metrics::market_and_valuation.ret_3m_pct` | ROUNDED_MATCH |
| L228 | `29.5%` | pct | 29.5 | -29.5200 | 0.0200 | `report_metrics::market_and_valuation.drawdown_from_high_pct` | ROUNDED_MATCH |
| L229 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L229 | `12%` | pct | 12 | 12.3000 | 0.3000 | `report_metrics::roe_decomposition_2025FY.roe_ordinary_pct` | ROUNDED_MATCH |
| L229 | `22%` | pct | 22 | 22.3700 | 0.3700 | `report_metrics::forensic_extras.seg_analysis.2025FY.segments.HK.rev_share_ex_cc_pct` | ROUNDED_MATCH |
| L236 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L244 | `14.3%` | pct | 14.3 | 14.3400 | 0.0400 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_share_of_rev_ex_notable_pct` | ROUNDED_MATCH |
| L246 | `90%` | pct | 90 | 90.0200 | 0.0200 | `report_metrics::forensic_extras.seg_analysis.2026_9M.segments.UK.ldr_pct` | ROUNDED_MATCH |
| L263 | `7,193.8 億` | amount_yi | 7193.8 | 7193.7600 | 0.0400 | `report_metrics::capital_8a.2026Q3.hqla_m`（百萬→億） | ROUNDED_MATCH |
| L266 | `85 億美元` | amount_yi | 85 | 85.2700 | 0.2700 | `report_metrics::bs_structure.2021FY.minority_equity_m`（百萬→億） | ROUNDED_MATCH |
| L267 | `-30.5 億` | amount_yi | -30.5 | -30.4600 | 0.0400 | `report_metrics::forensic_extras.notable_8e.pbt_notable_net_drag_TTM_m`（百萬→億） | ROUNDED_MATCH |
| L267 | `56 億` | amount_yi | 56 | 55.9300 | 0.0700 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_2026Q3_m`（百萬→億） | ROUNDED_MATCH |
| L298 | `28.1 億美元` | amount_yi | 28.1 | 28.0700 | 0.0300 | `raw_extracted::periods[2023FY].income_statement.investment_income`（原表×1000000→億） | ROUNDED_MATCH |
| L298 | `8.0 億美元` | amount_yi | 8 | -8.0300 | 0.0300 | `report_metrics::forensic_extras.notable_8e.provisions_3way_2026H1.bs_ex_commitments_used_m`（百萬→億） | ROUNDED_MATCH |
| L298 | `+71.8 億美元` | amount_yi | 71.8 | 71.7500 | 0.0500 | `report_metrics::forensic_extras.parent_and_8f.liab_8f_2025FY.net_pension_surplus_m`（百萬→億） | ROUNDED_MATCH |
| L298 | `72.4 億美元` | amount_yi | 72.4 | 72.3500 | 0.0500 | `raw_extracted::periods[2025FY].balance_sheet.deferred_tax_assets`（原表×1000000→億） | ROUNDED_MATCH |
| L298 | `76.9 億` | amount_yi | 76.9 | 76.8800 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q2_standalone].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L299 | `1,577.3 億美元` | amount_yi | 1577.3 | 1577.2800 | 0.0200 | `report_metrics::parent_metrics.2025FY.investments_in_subsidiaries_m`（百萬→億） | ROUNDED_MATCH |
| L299 | `1,480.5 億美元` | amount_yi | 1480.5 | 1480.4500 | 0.0500 | `report_metrics::parent_metrics.2025FY.debt_and_sub_liab_m`（百萬→億） | ROUNDED_MATCH |
| L311 | `60 億美元` | amount_yi | 60 | 59.8900 | 0.1100 | `report_metrics::cre_metrics.hk_cre_ex_ml_stage3_2026H1_m`（百萬→億） | ROUNDED_MATCH |
| L311 | `14.3%` | pct | 14.3 | 14.3400 | 0.0400 | `report_metrics::forensic_extras.roe_dual.wealth_and_wtb_9M26.wealth_share_of_rev_ex_notable_pct` | ROUNDED_MATCH |
| L328 | `100%` | pct | 100 | 99.7000 | 0.3000 | `report_metrics::market_and_valuation.hist_5y_ptbv_pct_rank` | ROUNDED_MATCH |
| L338 | `20%` | pct | 20 | 19.9000 | 0.1000 | `report_metrics::forensic_extras.fi_breakdown.2026H1.ac_growth_h1_pct` | ROUNDED_MATCH |
| L0 | `fig2:列賬除稅前利潤（億美元）[1]=299.1` | amount_yi | 299.1 | 299.0700 | 0.0300 | `raw_extracted::periods[2025FY].income_statement.profit_before_tax`（原表×1000000→億） | ROUNDED_MATCH |
| L0 | `fig2:列賬除稅前利潤（億美元）[2]=291.5` | amount_yi | 291.5 | 291.5400 | 0.0400 | `raw_extracted::periods[2026Q3].income_statement.profit_before_tax`（原表×1000000→億） | ROUNDED_MATCH |
| L0 | `fig2:列賬除稅前利潤（億美元）[3]=359.6` | amount_yi | 359.6 | 359.5600 | 0.0400 | `report_metrics::summary_ttm_m.pbt_m`（百萬→億） | ROUNDED_MATCH |
| L0 | `fig2:不計須予注意項目（億美元）[0]=341.2` | amount_yi | 341.2 | 341.2200 | 0.0200 | `verified_metrics::periods_verified[2025H1].scale_yi.revenue` | ROUNDED_MATCH |
| L0 | `fig2:不計須予注意項目（億美元）[3]=390.0` | amount_yi | 390 | 390.0200 | 0.0200 | `report_metrics::summary_ttm_m.pbt_ex_notable_m`（百萬→億） | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L24 | `460 億` | amount_yi | 460 | \| 綠 \| 賺多少錢（2026 首九個月收入） \| US$563.6 億 \| 同比 +8.6%；銀行業務淨利息收益 345.5 億， |
| L25 | `+26.2%` | pct | 26.2 | \| 綠 \| 利潤與回報（2026 首九個月） \| US$291.5 億 \| 除稅前利潤同比 +26.2%；年化有形股本回報率 18. |
| L27 | `0.5pp` | pct | 0.5 | \| 橙 \| 本錢夠不夠（應急資本比率） \| 13.9% \| 較管理層 14.0% 目標低 0.1pp；2027 元旦巴塞爾新規預計回 |
| L29 | `29.5%` | pct | 29.5 | \| 橙 \| 現在貴不貴（12 月 21 日） \| 1.62 倍市賬率 \| 交行改制備考市賬率 1.71 倍、預測市盈率 8.06 倍 |
| L36 | `14.5%` | pct | 14.5 | - **普通股權一級資本比率（CET1）**：銀行最核心的「應急本錢」佔風險資產的比例，越高越安全；滙豐自訂目標為 14.0%–14.5%。 |
| L45 | `8,069.4 億美元` | amount_yi | 8069.4 | **銀行先看負債端：誰能便宜吸到錢，誰就贏了一半。** 截至 2026 年 9 月底，滙豐總資產達 **34,448.2 億美元**（約 3 |
| L51 | `122.3（表列億）` | amount_yi | 122.3 | \| **香港業務（含恒生）** \| 122.3 \| 21.51% \| 77.0 \| **28.04%** \| **30.56%* |
| L51 | `77.0（表列億）` | amount_yi | 77 | \| **香港業務（含恒生）** \| 122.3 \| 21.51% \| 77.0 \| **28.04%** \| **30.56%* |
| L52 | `231.8（表列億）` | amount_yi | 231.8 | \| **企業及機構理財（CIB）** \| 231.8 \| **40.77%** \| 108.6 \| **39.51%** \| 4 |
| L52 | `108.6（表列億）` | amount_yi | 108.6 | \| **企業及機構理財（CIB）** \| 231.8 \| **40.77%** \| 108.6 \| **39.51%** \| 4 |
| L53 | `99.5（表列億）` | amount_yi | 99.5 | \| **英國業務（UK）** \| 99.5 \| 17.50% \| 51.7 \| 18.83% \| 41.09% \| 21.3% |
| L53 | `51.7（表列億）` | amount_yi | 51.7 | \| **英國業務（UK）** \| 99.5 \| 17.50% \| 51.7 \| 18.83% \| 41.09% \| 21.3% |
| L54 | `114.9（表列億）` | amount_yi | 114.9 | \| **國際財富及卓越理財（IWPB）** \| 114.9 \| 20.21% \| 37.4 \| 13.62% \| 62.49%  |
| L54 | `37.4（表列億）` | amount_yi | 37.4 | \| **國際財富及卓越理財（IWPB）** \| 114.9 \| 20.21% \| 37.4 \| 13.62% \| 62.49%  |
| L56 | `-4.8 億美元` | amount_yi | -4.8 | （來源：2026 年第三季盈利公布第 16–30 頁；workspace/00005/report_metrics.json。企業中心 20 |
| L56 | `+16.8 億美元` | amount_yi | 16.8 | （來源：2026 年第三季盈利公布第 16–30 頁；workspace/00005/report_metrics.json。企業中心 20 |
| L61 | `950 億美元` | amount_yi | 950 | - **財富管理（Wealth）**：2026 年首九個月費用及其他收益達 **81.5 億美元**（同比 **+12.52%**），首九個 |
| L61 | `16,040 億美元` | amount_yi | 16040 | - **財富管理（Wealth）**：2026 年首九個月費用及其他收益達 **81.5 億美元**（同比 **+12.52%**），首九個 |
| L66 | `26.2%` | pct | 26.2 | > [!TLDR] 本章一句話：2026 年首九個月列賬除稅前利潤大增 26.2% 至 291.5 億美元，且 18.0% 的高回報超過八成 |
| L81 | `14.6%` | pct | 14.6 | \| 年化有形股本回報率（列賬／剔除項目） \| 14.6% / 15.6% \| 13.3% / 17.2% \| **18.0% / 1 |
| L86 | `19 億美元` | amount_yi | 19 | 依張氏銀行法證的「資產回報率（ROA）× 槓桿倍數」雙重分解，滙豐普通股股東回報率（ROE）由 2025 全年 **12.3%** 躍升至  |
| L90 | `2,720 億美元` | amount_yi | 2720 | - **機理**：翻查 2026 第三季盈利公布第 11–12 頁對賬表，滙豐將 **2,720 億美元** 存款內部撥給交易與財資部門做外 |
| L91 | `350 億美元` | amount_yi | 350 | - **正反兩解**：正面看，扣除該筆 71.5 億美元錯配後，純做市交易淨收益僅佔總收入約 **14.7%**，且交易賬 10 日風險值（ |
| L91 | `14.7%` | pct | 14.7 | - **正反兩解**：正面看，扣除該筆 71.5 億美元錯配後，純做市交易淨收益僅佔總收入約 **14.7%**，且交易賬 10 日風險值（ |
| L92 | `2,720 億美元` | amount_yi | 2720 | - **下期驗證**：追蹤交易賬內部配置資金（2,720 億美元）及風險值是否穩守 6,000 萬美元以下。 |
| L110 | `200%` | pct | 200 | （來源：2025 年報 p.112–113；2026 中期報告 p.48–49；2026 第三季盈利公布 p.45。註：滙豐貸款以高抵押按揭 |
| L110 | `400%` | pct | 400 | （來源：2025 年報 p.112–113；2026 中期報告 p.48–49；2026 第三季盈利公布 p.45。註：滙豐貸款以高抵押按揭 |
| L110 | `95.9%` | pct | 95.9 | （來源：2025 年報 p.112–113；2026 中期報告 p.48–49；2026 第三季盈利公布 p.45。註：滙豐貸款以高抵押按揭 |
| L119 | `149.9 億美元` | amount_yi | 149.9 | - **現象**：敞口已由 2024 年底 **332.0 億美元** 壓降至 2026 年 9 月底 **289.2 億美元**（僅佔總貸 |
| L120 | `36.57%` | pct | 36.57 | - **機理**：香港不良商廈貸款有 **95%** 具備物業抵押，只要評估樓價仍高於貸款額，模型計提撥備就偏低；但一旦非核心區商廈租金與估 |
| L122 | `85%` | pct | 85 | - **下期驗證**：盯緊香港商廈減值平均按揭成數會否升破 **85%–90%**、不良餘額能否降回 **55 億美元** 以下，以及 1  |
| L127 | `43.7 億美元` | amount_yi | 43.7 | - **正反兩解**：正面看，屬單一欺詐個案且第三季全行信貸損失已回落至 8 億美元；反面看，2026 上半年第二階段非銀金融機構（NBFI |
| L127 | `81%` | pct | 81 | - **正反兩解**：正面看，屬單一欺詐個案且第三季全行信貸損失已回落至 8 億美元；反面看，2026 上半年第二階段非銀金融機構（NBFI |
| L139 | `14.5%` | pct | 14.5 | \| 橙 \| 應急本錢比率（CET1） \| 13.9% \| 暫低於 14.0%–14.5% 目標下限 0.1pp；2027 元旦新規預 |
| L139 | `0.5pp` | pct | 0.5 | \| 橙 \| 應急本錢比率（CET1） \| 13.9% \| 暫低於 14.0%–14.5% 目標下限 0.1pp；2027 元旦新規預 |
| L149 | `3,864.4 億美元` | amount_yi | 3864.4 | - **為什麼從 14.9% 掉到 13.9%？** 三股力量同時作用：① 2026 年 1 月現金私有化恒生銀行一次性扣減 **110 個 |
| L149 | `2,183.2 億美元` | amount_yi | 2183.2 | - **為什麼從 14.9% 掉到 13.9%？** 三股力量同時作用：① 2026 年 1 月現金私有化恒生銀行一次性扣減 **110 個 |
| L151 | `14.5%` | pct | 14.5 | - **2027 年元旦迎資本順風**：滙豐僅 2026 第三季單季扣除股息後的留存利潤就內生創造 **+40 個基點** CET1；更關鍵 |
| L155 | `136.4 億美元` | amount_yi | 136.4 | > [!TLDR] 本章一句話：普通股現金股息非常穩（近 12 個月派 0.75 美元，息率 4.91%，控股母公司儲備高達 462 億美元 |
| L155 | `78%` | pct | 78 | > [!TLDR] 本章一句話：普通股現金股息非常穩（近 12 個月派 0.75 美元，息率 4.91%，控股母公司儲備高達 462 億美元 |
| L163 | `US$115.8 億` | amount_yi | 115.8 | \| 全年普通股現金派息總額 \| **US$115.8 億** \| 附屬上繳股息覆蓋普通股派息達 **2.06 倍**（扣母公司債息與  |
| L165 | `63%` | pct | 63 | \| **母公司可供分派儲備（期末）** \| **US$462.0 億** \| 較 2024 年底（283.0 億）暴增 63%，足以單 |
| L171 | `136.4 億美元` | amount_yi | 136.4 | - **回購驟降 78% 如何影響你的口袋？** 2024、2025 兩年滙豐實際現金回購高達 **113.5 億** 與 **90.9 億 |
| L171 | `40 億美元` | amount_yi | 40 | - **回購驟降 78% 如何影響你的口袋？** 2024、2025 兩年滙豐實際現金回購高達 **113.5 億** 與 **90.9 億 |
| L195 | `HK$187.00` | amount_unit | 187 | \| **渣打集團 (02888.HK)** \| HK$187.00 \| 17.0% \| 2.04% \| 56.1% \| 13.8 |
| L196 | `HK$43.36` | amount_unit | 43.36 | \| **中銀香港 (02388.HK)** \| HK$43.36 \| 13.18%（ROE） \| 1.55% \| 23.22% \ |
| L199 | `11.8%` | pct | 11.8 | （來源：workspace/00005/market_context.md 及各行 2026 三季報／中報。同業 3 個月亦普跌 11.8% |
| L199 | `22.0%` | pct | 22 | （來源：workspace/00005/market_context.md 及各行 2026 三季報／中報。同業 3 個月亦普跌 11.8% |
| L210 | `3,547.1 億美元` | amount_yi | 3547.1 | - **現象**：2025 年 6 月交通銀行定增令滙豐持股由 **19.03%** 稀釋至 **16.00%**（跌破 20% 紅線），當 |
| L210 | `3,251.2 億美元` | amount_yi | 3251.2 | - **現象**：2025 年 6 月交通銀行定增令滙豐持股由 **19.03%** 稀釋至 **16.00%**（跌破 20% 紅線），當 |
| L210 | `85.0 億美元` | amount_yi | 85 | - **現象**：2025 年 6 月交通銀行定增令滙豐持股由 **19.03%** 稀釋至 **16.00%**（跌破 20% 紅線），當 |
| L210 | `665.6 億港元` | amount_yi | 665.6 | - **現象**：2025 年 6 月交通銀行定增令滙豐持股由 **19.03%** 稀釋至 **16.00%**（跌破 20% 紅線），當 |
| L215 | `1,060 億港元` | amount_yi | 1060 | **② 2026 年 1 月：斥資 1,060 億港元（136.4 億美元）全資私有化恒生銀行** |
| L215 | `136.4 億美元` | amount_yi | 136.4 | **② 2026 年 1 月：斥資 1,060 億港元（136.4 億美元）全資私有化恒生銀行** |
| L216 | `36.57%` | pct | 36.57 | - **現象**：2026 年 1 月 26 日協議生效並於 1 月 27 日退市，以現金買斷 36.57% 少數股權，撤銷非控股權益 ** |
| L221 | `-2 億` | amount_yi | -2 | - **現象與機理**：2024、2025 與 2026 首九個月，滙豐的「須予注意項目」分別淨拖累除稅前利潤 **-18.1 億**、** |
| L222 | `18.0 億美元` | amount_yi | 18 | - **影響與定性**：好消息是 2027 年已簽約待交割管線將由負轉正——出售新加坡壽險預計大賺 **18.0 億美元**、印尼及埃及零售 |
| L247 | `HK$105` | amount_unit | 105 | \| **股價安全邊際（備考市賬率）** \| HK$119.60（1.71 倍） \| 基本面未變下回調至 **HK$105–110**（ |
| L248 | `460 億` | amount_yi | 460 | \| **核心盈利回報與銀行業務淨利息收益** \| 18.8%／全年指引 ≥460 億 \| 2027 年指引銀行業務淨利息收益跌破 ** |
| L248 | `430 億美元` | amount_yi | 430 | \| **核心盈利回報與銀行業務淨利息收益** \| 18.8%／全年指引 ≥460 億 \| 2027 年指引銀行業務淨利息收益跌破 ** |
| L248 | `15.5%` | pct | 15.5 | \| **核心盈利回報與銀行業務淨利息收益** \| 18.8%／全年指引 ≥460 億 \| 2027 年指引銀行業務淨利息收益跌破 ** |
| L258 | `6.21 億美元` | amount_yi | 6.21 | - **未命中選配 A14（股份支付稀釋）**：銀行業非高股權激勵科技股，2025 全年股份支付僅 6.21 億美元，2026 年 9 月底 |
| L266 | `78%` | pct | 78 | \| 4. 監管資本與聯營排雷（8A＋8D） \| 20 \| **13** \| 資本純度高、2027 元旦巴塞爾 3.1 預計 +40– |
| L284 | `14.6%` | pct | 14.6 | \| 有形股本回報率（列賬） \| 8.3% \| 10.0% \| 14.6% \| 14.6% \| 13.3% \| 18.0% \| |
| L284 | `14.6%` | pct | 14.6 | \| 有形股本回報率（列賬） \| 8.3% \| 10.0% \| 14.6% \| 14.6% \| 13.3% \| 18.0% \| |
| L299 | `1,077.2 億美元` | amount_yi | 1077.2 | - **母公司（HSBC Holdings plc，2025 年底）**：總資產 2,930.2 億美元（合併總資產為母公司 11.03 倍 |
| L311 | `14.5%` | pct | 14.5 | - **基準情景（HK$136.1，較現價 +13.8%，含息總回報 +18.7%）**：1.95 倍備考市賬率（假設 2027 年巴塞爾  |
| L335 | `99%` | pct | 99 | \| 風險值（VaR） \| 交易賬簿於特定置信區間（99%）與天數（10 日）內估計可能面臨的最大市價虧損參考值 \| |
| L0 | `fig1:收入（億美元）[0]=122.3` | amount_yi | 122.3 | charts_v1.json fig1 (收入（億美元）) |
| L0 | `fig1:收入（億美元）[1]=99.5` | amount_yi | 99.5 | charts_v1.json fig1 (收入（億美元）) |
| L0 | `fig1:收入（億美元）[2]=231.8` | amount_yi | 231.8 | charts_v1.json fig1 (收入（億美元）) |
| L0 | `fig1:收入（億美元）[3]=114.9` | amount_yi | 114.9 | charts_v1.json fig1 (收入（億美元）) |
| L0 | `fig1:除稅前利潤（億美元）[0]=77.0` | amount_yi | 77 | charts_v1.json fig1 (除稅前利潤（億美元）) |
| L0 | `fig1:除稅前利潤（億美元）[1]=51.7` | amount_yi | 51.7 | charts_v1.json fig1 (除稅前利潤（億美元）) |
| L0 | `fig1:除稅前利潤（億美元）[2]=108.6` | amount_yi | 108.6 | charts_v1.json fig1 (除稅前利潤（億美元）) |
| L0 | `fig1:除稅前利潤（億美元）[3]=37.4` | amount_yi | 37.4 | charts_v1.json fig1 (除稅前利潤（億美元）) |
| L0 | `fig2:不計須予注意項目（億美元）[1]=366.2` | amount_yi | 366.2 | charts_v1.json fig2 (不計須予注意項目（億美元）) |
| L0 | `fig2:不計須予注意項目（億美元）[2]=304.2` | amount_yi | 304.2 | charts_v1.json fig2 (不計須予注意項目（億美元）) |
