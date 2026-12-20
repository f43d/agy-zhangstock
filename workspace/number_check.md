# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/report_v1.md` |
| 對照底稿 | `workspace/verified_metrics.json`, `workspace/report_metrics.json`, `workspace/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 444 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 133 |
| `ROUNDED_MATCH`（報告取整吻合） | 125 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 46 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 140 |
| JSON 自動命中率 | 58.1% (258/444) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L22 | `1.0 倍` | multiple | 1 | 0.91 | 0.0900 | `report_metrics::cash_quality.TTM_ocf_over_adj` | > [!VERDICT] **持有觀察**　① 一句話理由：經調整盈利確實躍升（半年 US$24.4 億、同比 +170 |
| L93 | `US$1.24 億` | amount_yi | 1.24 | 1.215 | 0.0249 | `raw_extracted::periods[2027H1].balance_sheet.notes_receivable` | 2. **投資公允值收益 US$1.24 億**：本期是收益，上期也是收益。這類「戰略投資重估」不穩定，本報告一律不計入 |
| L94 | `US$3.92 億` | amount_yi | 3.92 | 3.904 | 0.0156 | `raw_extracted::periods[2026FY].balance_sheet.tax_recoverable` | 3. **無形資產攤銷 US$3.92 億（其中「併購所產生」部分 US$0.32 億）**：攤銷來自商標、客戶關係、專 |
| L95 | `US$0.29 億` | amount_yi | 0.29 | 0.3222 | 0.0322 | `raw_extracted::periods[2026Q1].income_statement.minority_profit` | 4. **減值 US$0.29 億**（無形資產 0.28 億、物業廠房 0.005 億）：金額不大，但連續兩年都有，屬 |
| L95 | `0.28 億` | amount_yi | 0.28 | 0.3222 | 0.0422 | `raw_extracted::periods[2026Q1].income_statement.minority_profit` | 4. **減值 US$0.29 億**（無形資產 0.28 億、物業廠房 0.005 億）：金額不大，但連續兩年都有，屬 |
| L101 | `1.66 億` | amount_yi | 1.66 | 1.617 | 0.0433 | `raw_extracted::periods[2027H1].balance_sheet.bank_deposits` | 再扣「經常性其他經營收支」-5.45 億（主要是淨匯兌虧損 1.66 億＋應收撥備淨增 1.75 億＋索賠撥備），得 3 |
| L123 | `+52.8 億` | amount_yi | 52.8 | 52.87 | 0.0700 | `raw_extracted::periods[2027H1].balance_sheet.goodwill` | \| 應收貿易賬款（US$ 億） \| 102.6 \| 141.3 \| **194.1** \| +37%（+52. |
| L135 | `US$3.32 億` | amount_yi | 3.32 | 3.403 | 0.0828 | `verified_metrics::standalone_quarters_verified[2026Q2_standalone].scale_yi.net_profit_parent` | - **較嚴厲的一層**：存貨天數由 60.9 升到 88.6 天；原材料及在製品由 70.4 億增至 128.3 億（ |
| L150 | `11.15%` | pct | 11.15 | 11.22 | 0.0700 | `verified_metrics::periods_verified[2026Q1].ratios.other_income_share_of_op_pct` | - 但 **截至 2025 年 3 月底（2025 全年），商譽單項就佔總資產 11.15%（4,933÷44,231） |
| L150 | `6.9%` | pct | 6.9 | 7 | 0.1000 | `report_metrics::receivables_ageing.overdue_share_of_ar_pct.2026-09-30` | - 但 **截至 2025 年 3 月底（2025 全年），商譽單項就佔總資產 11.15%（4,933÷44,231） |
| L154 | `US$72.6 億` | amount_yi | 72.6 | 72.66 | 0.0649 | `raw_extracted::periods[2027H1].balance_sheet.total_equity` | **另一條張氏紅線：其他應收款佔總資產 12.4%**（US$94.6 億）。細看附註 11：主要是「向分包商交付原材料 |
| L154 | `US$21.7 億` | amount_yi | 21.7 | 21.65 | 0.0527 | `verified_metrics::periods_verified[2026FY].scale_yi.free_cash_flow` | **另一條張氏紅線：其他應收款佔總資產 12.4%**（US$94.6 億）。細看附註 11：主要是「向分包商交付原材料 |
| L173 | `US$2.54 億` | amount_yi | 2.54 | 2.48 | 0.0604 | `raw_extracted::periods[2026FY].income_statement.minority_profit` | \| 利息保障（核心 EBIT／含保理成本之利息） \| — \| **7.9 倍** \| 分母 US$4.27 億含 |
| L174 | `+2.4 億` | amount_yi | 2.4 | 2.48 | 0.0796 | `raw_extracted::periods[2026FY].income_statement.minority_profit` | \| 公司口徑「淨現金」 \| +2.4 億 \| **+5.3 億** \| 現金 62.9 − 貸款 57.6 \| |
| L176 | `4.15 億` | amount_yi | 4.15 | 4.188 | 0.0377 | `raw_extracted::periods[2027H1].balance_sheet.tax_recoverable` | \| 再加租賃負債 \| -2.7 億 \| **-35.4 億** \| 2026-03-31 租賃負債 4.15 億 |
| L184 | `US$4.94 億` | amount_yi | 4.94 | 4.85 | 0.0897 | `raw_extracted::periods[2027H1].balance_sheet.cip` | - 2033 年 6 月到期的零息可換股債券 US$20 億（轉換價 HK$35.74，**6 年後才可轉換**）。會計 |
| L185 | `3.42%` | pct | 3.42 | 3.36 | 0.0600 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.monetary_funds` | - 票據 US$20.5 億（2030／2028／2032 到期，息率 3.42%–6.54%），無抵押。 |
| L189 | `US$66.5 億` | amount_yi | 66.5 | 66.6 | 0.0992 | `report_metrics::five_year.net_assets.FY2025` | 值得一提：母公司**應付附屬公司賬款 US$176.9 億 > 應收附屬 US$110.4 億，即淨欠子公司 US$66 |
| L191 | `US$2.98 億` | amount_yi | 2.98 | 3.054 | 0.0740 | `raw_extracted::periods[2026FY].balance_sheet.lease_liabilities` | **少數股東的「不對稱」**：其他非控制性權益 US$14.2 億，佔母公司權益加少數權益的 18.2%，但半年只分到損 |
| L193 | `US$6.13 億` | amount_yi | 6.13 | 6.174 | 0.0436 | `raw_extracted::periods[2027H1].balance_sheet.rou_assets` | **派息能力的底線**：母公司可供分派儲備 US$19.9 億（年報「董事會報告—可供分派儲備」節），2026 全年已付 |
| L193 | `3.2 倍` | multiple | 3.2 | 3.27 | 0.0700 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | **派息能力的底線**：母公司可供分派儲備 US$19.9 億（年報「董事會報告—可供分派儲備」節），2026 全年已付 |
| L219 | `2.54 億` | amount_yi | 2.54 | 2.48 | 0.0604 | `raw_extracted::periods[2026FY].income_statement.minority_profit` | 管理層的回應是「客戶預付款＋第三方融資控制信用風險」、「與金融機構合作支持客戶融資需求」。這是行業常規做法，但**第三方 |
| L227 | `US$19.8 億` | amount_yi | 19.8 | 19.88 | 0.0784 | `raw_extracted::periods[2026FY].balance_sheet.deferred_income_current` | \| 2026 年 4–9 月 \| + \| − \| + \| 蠻牛型 \| 表面靠發債；**剔除 2033 可換股 |
| L227 | `8.6 億` | amount_yi | 8.6 | 8.652 | 0.0519 | `raw_extracted::periods[2026H1].cash_flow.capex_cash_paid` | \| 2026 年 4–9 月 \| + \| − \| + \| 蠻牛型 \| 表面靠發債；**剔除 2033 可換股 |
| L239 | `0.95%` | pct | 0.95 | 0.92 | 0.0300 | `verified_metrics::periods_verified[2026FY].parent_vs_consolidated.parent_cash_share_pct` | \| 現價息率 \| — \| 2.23% \| 0.95%（年化） \| |
| L241 | `8.41 億美元` | amount_yi | 8.41 | 8.456 | 0.0461 | `raw_extracted::periods[2026H1].income_statement.net_profit_parent` | 回購規模很小：半年只由員工信託在市場買入 4,958.6 萬股（用於激勵計劃歸屬），沒有公司層面的回購。2033 債券所 |
| L292 | `HK$16.45 億` | amount_yi | 16.45 | 16.49 | 0.0437 | `verified_metrics::periods_verified[2027Q1].scale_yi.core_profit_full_fin` | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億） |
| L295 | `0.38 億` | amount_yi | 0.38 | 0.345 | 0.0350 | `raw_extracted::periods[2027H1].cash_flow.fx_effect_on_cash` | - **定性**：不是造假，是股本性交易的正確會計反映。但它令「列賬利潤」與「股東實得」長期分離，也解釋了為什麼 11- |
| L298 | `4.50 億美元` | amount_yi | 4.5 | 4.403 | 0.0965 | `raw_extracted::periods[2027H1].income_statement.finance_expenses` | - 期內 4.50 億美元本金按 HK$8.37 轉股，發行 4.214 億股（+3.29%），2029 債券已於 9  |
| L298 | `+3.29%` | pct | 3.29 | 3.36 | 0.0700 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.monetary_funds` | - 期內 4.50 億美元本金按 HK$8.37 轉股，發行 4.214 億股（+3.29%），2029 債券已於 9  |
| L298 | `HK$8.37` | amount_unit | 8.37 | 8.41 | 0.0400 | `report_metrics::five_year.eps_basic_us_c.FY2024` | - 期內 4.50 億美元本金按 HK$8.37 轉股，發行 4.214 億股（+3.29%），2029 債券已於 9  |
| L299 | `2.25 億美元` | amount_yi | 2.25 | 2.179 | 0.0705 | `raw_extracted::periods[2027Q1].income_statement.finance_expenses` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L299 | `2.25 億美元` | amount_yi | 2.25 | 2.179 | 0.0705 | `raw_extracted::periods[2027Q1].income_statement.finance_expenses` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L299 | `US$6.69 億` | amount_yi | 6.69 | 6.771 | 0.0812 | `raw_extracted::periods[2026Q1].income_statement.admin_expenses` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L299 | `US$4.35 億` | amount_yi | 4.35 | -4.363 | 0.0132 | `raw_extracted::periods[2027Q1].income_statement.other_income` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L299 | `HK$8.37` | amount_unit | 8.37 | 8.41 | 0.0400 | `report_metrics::five_year.eps_basic_us_c.FY2024` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L299 | `HK$8.37` | amount_unit | 8.37 | 8.41 | 0.0400 | `report_metrics::five_year.eps_basic_us_c.FY2024` | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價  |
| L300 | `1.6%` | pct | 1.6 | 1.66 | 0.0600 | `verified_metrics::standalone_quarters_verified[2026Q2_standalone].ratios.net_margin_parent_pct` | - **定性（不下結論）**：現金回購價實質反映深度價內轉換權的市場公允價值，以現金換取減少約 2.10 億股攤薄（約  |
| L303 | `US$4.10 億` | amount_yi | 4.1 | 4.188 | 0.0877 | `raw_extracted::periods[2027H1].balance_sheet.tax_recoverable` | - 2026-04-09 收購 Infinidat（企業級高端存儲）現金對價 US$4.10 億；04-27 收購 Ph |
| L304 | `US$1.28 億` | amount_yi | 1.28 | 1.31 | 0.0301 | `raw_extracted::periods[2027Q1].income_statement.minority_profit` | - 半年貢獻：Infinidat 收入 US$1.28 億、稅前溢利 US$0.119 億；Phoenix 稅前虧損 U |
| L304 | `US$0.119 億` | amount_yi | 0.119 | 0.192 | 0.0730 | `verified_metrics::periods_verified[2027Q1].scale_yi.operating_profit` | - 半年貢獻：Infinidat 收入 US$1.28 億、稅前溢利 US$0.119 億；Phoenix 稅前虧損 U |
| L305 | `US$4.60 億` | amount_yi | 4.6 | 4.636 | 0.0363 | `raw_extracted::periods[2027H1].cash_flow.fcf` | - **定性**：規模不大（兩宗收購對價合共 US$4.60 億，約佔總資產 0.6%），但說明公司用現金買能力而非自建 |
| L313 | `6.2%` | pct | 6.2 | 6.14 | 0.0600 | `verified_metrics::periods_verified[2027Q1].ratios.core_profit_margin_int_only_pct` | - 聯想控股系（含一致行動人士）持股 44.78%；沙特 PIF 系（Alat）12.16%（透過 2028 債券）；楊 |
| L332 | `4.2 倍` | multiple | 4.2 | 4.14 | 0.0600 | `verified_metrics::periods_verified[2026H1].ratios.interest_coverage_ebit_x` | \| PC 份額 24.4% 創新高、服務業務利潤率 25%，有防守力 \| 存貨 88.6 天、90 天以上應收 +1 |
| L345 | `1.0 倍` | multiple | 1 | 0.91 | 0.0900 | `report_metrics::cash_quality.TTM_ocf_over_adj` | \| 核心利潤獲現率（半年） \| 0.68 倍 \| 回升 >1.0 倍 **且** 基建利潤率 ≥9% \| 由「持 |
| L462 | `US$6.69 億` | amount_yi | 6.69 | 6.771 | 0.0812 | `raw_extracted::periods[2026Q1].income_statement.admin_expenses` | **待核事項**：2029 可換股債券以 US$659,823 千現金回購本金 US$225,042 千（2.93 倍本 |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L9 | `8.65%` | pct | 8.65 | 8.6500 | 0.0000 | `report_metrics::per_share_and_valuation.goodwill_pct_of_assets` | EXACT_MATCH |
| L9 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L20 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L22 | `US$24.9 億` | amount_yi | 24.9 | 24.9040 | 0.0040 | `raw_extracted::periods[2026FY].income_statement.rd_expenses`（原表×1000→億） | EXACT_MATCH |
| L22 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L22 | `60.9 天` | days | 60.9 | 60.9000 | 0.0000 | `report_metrics::working_capital_days.FY2026.inventory_days` | EXACT_MATCH |
| L22 | `88.6 天` | days | 88.6 | 88.6000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.inventory_days` | EXACT_MATCH |
| L31 | `-US$1.82 億` | amount_yi | -1.82 | -1.8210 | 0.0010 | `report_metrics::per_share_and_valuation.reported_ttm_parent_usd_m`（百萬→億） | EXACT_MATCH |
| L32 | `88.6 天` | days | 88.6 | 88.6000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.inventory_days` | EXACT_MATCH |
| L32 | `60.9 天` | days | 60.9 | 60.9000 | 0.0000 | `report_metrics::working_capital_days.FY2026.inventory_days` | EXACT_MATCH |
| L33 | `7.9%` | pct | 7.9 | 7.8900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L35 | `7.3 倍` | multiple | 7.3 | 7.3100 | 0.0100 | `report_metrics::per_share_and_valuation.ev_over_adj_ebit_ttm_x` | EXACT_MATCH |
| L45 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L59 | `9.4%` | pct | 9.4 | 9.4100 | 0.0100 | `report_metrics::extra.isg_margin_h1_pct` | EXACT_MATCH |
| L84 | `-12.48（表列億）` | amount_yi | -12.48 | -12.4846 | 0.0046 | `raw_extracted::periods[2027H1].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L85 | `24.36（表列億）` | amount_yi | 24.36 | 24.3569 | 0.0031 | `report_metrics::adjusted_profit_reported.H1FY2027`（千→億） | EXACT_MATCH |
| L86 | `29.33（表列億）` | amount_yi | 29.33 | 29.3321 | 0.0021 | `report_metrics::extra.core_after_finance_usd_k`（千→億） | EXACT_MATCH |
| L94 | `US$0.32 億` | amount_yi | 0.32 | 0.3222 | 0.0022 | `raw_extracted::periods[2026Q1].income_statement.minority_profit`（原表×1000→億） | EXACT_MATCH |
| L94 | `US$0.32 億` | amount_yi | 0.32 | 0.3222 | 0.0022 | `raw_extracted::periods[2026Q1].income_statement.minority_profit`（原表×1000→億） | EXACT_MATCH |
| L94 | `1.31 倍` | multiple | 1.31 | 1.3100 | 0.0000 | `report_metrics::cash_quality.TTM_capex_over_dna` | EXACT_MATCH |
| L95 | `0.005 億` | amount_yi | 0.005 | 0.0014 | 0.0036 | `raw_extracted::periods[2026FY].parent_balance_sheet.fixed_assets`（原表×1000→億） | EXACT_MATCH |
| L100 | `14.8 億` | amount_yi | 14.8 | 14.8087 | 0.0087 | `report_metrics::five_year.pbt.FY2025`（千→億） | EXACT_MATCH |
| L101 | `-5.45 億` | amount_yi | -5.45 | -5.4513 | 0.0013 | `raw_extracted::periods[2027H1].income_statement.other_income`（原表×1000→億） | EXACT_MATCH |
| L101 | `1.75 億` | amount_yi | 1.75 | 1.7492 | 0.0008 | `raw_extracted::periods[2026FY].balance_sheet.derivative_financial_assets`（原表×1000→億） | EXACT_MATCH |
| L101 | `4.40 億` | amount_yi | 4.4 | 4.4035 | 0.0035 | `raw_extracted::periods[2027H1].income_statement.finance_expenses`（原表×1000→億） | EXACT_MATCH |
| L105 | `6.18 億` | amount_yi | 6.18 | 6.1736 | 0.0064 | `raw_extracted::periods[2027H1].balance_sheet.rou_assets`（原表×1000→億） | EXACT_MATCH |
| L105 | `6.18 億` | amount_yi | 6.18 | 6.1736 | 0.0064 | `raw_extracted::periods[2027H1].balance_sheet.rou_assets`（原表×1000→億） | EXACT_MATCH |
| L105 | `20.2%` | pct | 20.2 | 20.1900 | 0.0100 | `report_metrics::extra.tax_rate_on_adj_pretax_h1_pct` | EXACT_MATCH |
| L107 | `US$43.1 億` | amount_yi | 43.1 | 43.0997 | 0.0003 | `raw_extracted::periods[2027H1].balance_sheet.deferred_tax_assets`（原表×1000→億） | EXACT_MATCH |
| L115 | `24.9 億美元` | amount_yi | 24.9 | 24.9040 | 0.0040 | `raw_extracted::periods[2026FY].income_statement.rd_expenses`（原表×1000→億） | EXACT_MATCH |
| L115 | `37.5 天` | days | 37.5 | 37.5000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.cash_conversion_cycle_days` | EXACT_MATCH |
| L122 | `+88.7 億` | amount_yi | 88.7 | 88.7040 | 0.0040 | `report_metrics::working_capital_cash_drag_h1fy2027.inventory_change_usd_m`（百萬→億） | EXACT_MATCH |
| L123 | `+37%` | pct | 37 | 37.0100 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L134 | `US$21.5 億` | amount_yi | 21.5 | 21.5090 | 0.0090 | `report_metrics::working_capital_cash_drag_h1fy2027.net_wc_cash_absorbed_usd_m`（百萬→億） | EXACT_MATCH |
| L135 | `0.79 億` | amount_yi | 0.79 | 0.7997 | 0.0097 | `raw_extracted::periods[2026FY].notes.restricted_deposits`（原表×1000→億） | EXACT_MATCH |
| L135 | `88.6 天` | days | 88.6 | 88.6000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.inventory_days` | EXACT_MATCH |
| L143 | `4.18%` | pct | 4.18 | 4.1800 | 0.0000 | `report_metrics::receivables_ageing.overdue_share_of_ar_pct.2026-03-31` | EXACT_MATCH |
| L143 | `7.00%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::receivables_ageing.overdue_share_of_ar_pct.2026-09-30` | EXACT_MATCH |
| L149 | `8.65%` | pct | 8.65 | 8.6500 | 0.0000 | `report_metrics::per_share_and_valuation.goodwill_pct_of_assets` | EXACT_MATCH |
| L154 | `US$94.6 億` | amount_yi | 94.6 | 94.6015 | 0.0015 | `raw_extracted::periods[2027H1].balance_sheet.other_receivables`（原表×1000→億） | EXACT_MATCH |
| L162 | `5.3 億` | amount_yi | 5.3 | 5.3020 | 0.0020 | `report_metrics::extra.net_cash_company_usd_m`（百萬→億） | EXACT_MATCH |
| L162 | `7.9%` | pct | 7.9 | 7.8900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L171 | `7.9%` | pct | 7.9 | 7.8900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L172 | `17.8 倍` | multiple | 17.8 | 17.7900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L173 | `US$4.27 億` | amount_yi | 4.27 | 4.2727 | 0.0027 | `raw_extracted::periods[2027H1].income_statement.interest_expenses`（原表×1000→億） | EXACT_MATCH |
| L173 | `US$1.74 億` | amount_yi | 1.74 | 1.7492 | 0.0092 | `raw_extracted::periods[2026FY].balance_sheet.derivative_financial_assets`（原表×1000→億） | EXACT_MATCH |
| L174 | `+5.3 億` | amount_yi | 5.3 | 5.3020 | 0.0020 | `report_metrics::extra.net_cash_company_usd_m`（百萬→億） | EXACT_MATCH |
| L175 | `+1.5 億` | amount_yi | 1.5 | 1.4959 | 0.0041 | `raw_extracted::periods[2027H1].balance_sheet.derivative_financial_assets`（原表×1000→億） | EXACT_MATCH |
| L175 | `0.97 億` | amount_yi | 0.97 | 0.9637 | 0.0063 | `raw_extracted::periods[2026FY].balance_sheet.bank_deposits`（原表×1000→億） | EXACT_MATCH |
| L176 | `3.78 億` | amount_yi | 3.78 | 3.7835 | 0.0035 | `raw_extracted::periods[2026FY].balance_sheet.other_non_current_assets`（原表×1000→億） | EXACT_MATCH |
| L180 | `5.3 億` | amount_yi | 5.3 | 5.3020 | 0.0020 | `report_metrics::extra.net_cash_company_usd_m`（百萬→億） | EXACT_MATCH |
| L187 | `51.0 億` | amount_yi | 51 | 51.0011 | 0.0011 | `raw_extracted::periods[2026FY].parent_balance_sheet.equity_parent`（原表×1000→億） | EXACT_MATCH |
| L187 | `0.45 億` | amount_yi | 0.45 | 0.4513 | 0.0013 | `raw_extracted::periods[2026FY].parent_balance_sheet.monetary_funds`（原表×1000→億） | EXACT_MATCH |
| L187 | `2.81 倍` | multiple | 2.81 | 2.8100 | 0.0000 | `verified_metrics::periods_verified[2026FY].parent_vs_consolidated.control_investment_pure_leverage_x` | EXACT_MATCH |
| L191 | `US$0.58 億` | amount_yi | 0.58 | 0.5812 | 0.0012 | `raw_extracted::periods[2027H1].income_statement.minority_profit`（原表×1000→億） | EXACT_MATCH |
| L191 | `US$5.47 億` | amount_yi | 5.47 | -5.4735 | 0.0035 | `raw_extracted::periods[2025FY].balance_sheet.put_option_equity`（原表×1000→億） | EXACT_MATCH |
| L193 | `US$19.9 億` | amount_yi | 19.9 | 19.9007 | 0.0007 | `raw_extracted::periods[2027H1].cash_flow.ocf`（原表×1000→億） | EXACT_MATCH |
| L200 | `21.6 億` | amount_yi | 21.6 | 21.5991 | 0.0009 | `raw_extracted::periods[2026FY].income_statement.net_profit`（原表×1000→億） | EXACT_MATCH |
| L200 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L200 | `1.96 倍` | multiple | 1.96 | 1.9600 | 0.0000 | `report_metrics::cash_quality.FY2026_ocf_over_adj` | EXACT_MATCH |
| L200 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L200 | `0.82 倍` | multiple | 0.82 | 0.8200 | 0.0000 | `verified_metrics::ttm_verified[2027H1_TTM].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L217 | `21.6 億` | amount_yi | 21.6 | 21.5991 | 0.0009 | `raw_extracted::periods[2026FY].income_statement.net_profit`（原表×1000→億） | EXACT_MATCH |
| L217 | `US$21.5 億` | amount_yi | 21.5 | 21.5090 | 0.0090 | `report_metrics::working_capital_cash_drag_h1fy2027.net_wc_cash_absorbed_usd_m`（百萬→億） | EXACT_MATCH |
| L217 | `19.9 億` | amount_yi | 19.9 | 19.9007 | 0.0007 | `raw_extracted::periods[2027H1].cash_flow.ocf`（原表×1000→億） | EXACT_MATCH |
| L217 | `2.00 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L217 | `1.96 倍` | multiple | 1.96 | 1.9600 | 0.0000 | `report_metrics::cash_quality.FY2026_ocf_over_adj` | EXACT_MATCH |
| L217 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L217 | `1.96 倍` | multiple | 1.96 | 1.9600 | 0.0000 | `report_metrics::cash_quality.FY2026_ocf_over_adj` | EXACT_MATCH |
| L217 | `0.82 倍` | multiple | 0.82 | 0.8200 | 0.0000 | `verified_metrics::ttm_verified[2027H1_TTM].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L217 | `0.91 倍` | multiple | 0.91 | 0.9100 | 0.0000 | `report_metrics::cash_quality.TTM_ocf_over_adj` | EXACT_MATCH |
| L238 | `32.8%` | pct | 32.8 | 32.8000 | 0.0000 | `report_metrics::extra.payout_ratio_fy26_pct` | EXACT_MATCH |
| L239 | `2.23%` | pct | 2.23 | 2.2300 | 0.0000 | `report_metrics::extra.div_yield_fy26_pct` | EXACT_MATCH |
| L241 | `11.38 億美元` | amount_yi | 11.38 | 11.3828 | 0.0028 | `raw_extracted::periods[2025FY].balance_sheet.minority_equity`（原表×1000→億） | EXACT_MATCH |
| L249 | `7.3 倍` | multiple | 7.3 | 7.3100 | 0.0100 | `report_metrics::per_share_and_valuation.ev_over_adj_ebit_ttm_x` | EXACT_MATCH |
| L256 | `128.26 億股` | shares_yi | 128.26 | 128.2604 | 0.0004 | `report_metrics::per_share_and_valuation.shares_outstanding`（股→億股） | EXACT_MATCH |
| L259 | `HK$3.89` | amount_unit | 3.89 | 3.8870 | 0.0030 | `report_metrics::per_share_and_valuation.bvps_hkd`（每股/單價） | EXACT_MATCH |
| L261 | `US$380 億` | amount_yi | 380 | 380.0000 | 0.0000 | `report_metrics::per_share_and_valuation.ev_usd_bn_fully_diluted`（十億→億） | EXACT_MATCH |
| L261 | `51.96 億` | amount_yi | 51.96 | 51.9630 | 0.0030 | `report_metrics::extra.adj_op_ttm_usd_m`（百萬→億） | EXACT_MATCH |
| L261 | `7.3 倍` | multiple | 7.3 | 7.3100 | 0.0100 | `report_metrics::per_share_and_valuation.ev_over_adj_ebit_ttm_x` | EXACT_MATCH |
| L262 | `21.1 倍` | multiple | 21.1 | 21.1000 | 0.0000 | `report_metrics::per_share_and_valuation.p_fcf_ttm_x` | EXACT_MATCH |
| L267 | `7.3 倍` | multiple | 7.3 | 7.3100 | 0.0100 | `report_metrics::per_share_and_valuation.ev_over_adj_ebit_ttm_x` | EXACT_MATCH |
| L268 | `US$380 億` | amount_yi | 380 | 380.0000 | 0.0000 | `report_metrics::per_share_and_valuation.ev_usd_bn_fully_diluted`（十億→億） | EXACT_MATCH |
| L268 | `3.8 億` | amount_yi | 3.8 | 3.7959 | 0.0041 | `raw_extracted::periods[2025FY].balance_sheet.tax_recoverable`（原表×1000→億） | EXACT_MATCH |
| L268 | `7.3 倍` | multiple | 7.3 | 7.3100 | 0.0100 | `report_metrics::per_share_and_valuation.ev_over_adj_ebit_ttm_x` | EXACT_MATCH |
| L269 | `0.65 億` | amount_yi | 0.65 | -0.6514 | 0.0014 | `raw_extracted::periods[2025FY].cash_flow.fx_effect_on_cash`（原表×1000→億） | EXACT_MATCH |
| L269 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L269 | `21.1 倍` | multiple | 21.1 | 21.1000 | 0.0000 | `report_metrics::per_share_and_valuation.p_fcf_ttm_x` | EXACT_MATCH |
| L270 | `35.5%` | pct | 35.5 | 35.5000 | 0.0000 | `report_metrics::per_share_and_valuation.roe_adj_ttm_ex_warrant_liab_pct` | EXACT_MATCH |
| L270 | `2 倍` | multiple | 2 | 2.0000 | 0.0000 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L276 | `HK$9.9` | amount_unit | 9.9 | 9.9000 | 0.0000 | `report_metrics::scenarios.bear.price_hkd`（每股/單價） | EXACT_MATCH |
| L277 | `HK$21.4` | amount_unit | 21.4 | 21.4000 | 0.0000 | `report_metrics::scenarios.base.price_hkd`（每股/單價） | EXACT_MATCH |
| L278 | `HK$34.7` | amount_unit | 34.7 | 34.7000 | 0.0000 | `report_metrics::scenarios.bull.price_hkd`（每股/單價） | EXACT_MATCH |
| L280 | `+16%` | pct | 16 | 16.0100 | 0.0100 | `verified_metrics::standalone_quarters_verified[2027Q2_standalone].ratios.gross_margin_pct` | EXACT_MATCH |
| L288 | `2.93 倍` | multiple | 2.93 | 2.9300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.interest_coverage_ebit_x` | EXACT_MATCH |
| L295 | `6.40 億` | amount_yi | 6.4 | -6.3986 | 0.0014 | `verified_metrics::standalone_quarters_verified[2027Q2_standalone].scale_yi.net_profit_parent` | EXACT_MATCH |
| L303 | `US$0.50 億` | amount_yi | 0.5 | 0.5031 | 0.0031 | `raw_extracted::periods[2026H1].cash_flow.fx_effect_on_cash`（原表×1000→億） | EXACT_MATCH |
| L303 | `US$3.15 億` | amount_yi | 3.15 | 3.1570 | 0.0070 | `raw_extracted::periods[2025FY].balance_sheet.associates`（原表×1000→億） | EXACT_MATCH |
| L304 | `US$0.009 億` | amount_yi | 0.009 | 0.0100 | 0.0010 | `raw_extracted::periods[2024FY].unit_multiplier`（原表×1000→億） | EXACT_MATCH |
| L330 | `9.4%` | pct | 9.4 | 9.4100 | 0.0100 | `report_metrics::extra.isg_margin_h1_pct` | EXACT_MATCH |
| L330 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L331 | `7.9%` | pct | 7.9 | 7.8900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L331 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L331 | `17.8 倍` | multiple | 17.8 | 17.7900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L332 | `88.6 天` | days | 88.6 | 88.6000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.inventory_days` | EXACT_MATCH |
| L333 | `24.9 億` | amount_yi | 24.9 | 24.9040 | 0.0040 | `raw_extracted::periods[2026FY].income_statement.rd_expenses`（原表×1000→億） | EXACT_MATCH |
| L333 | `8.65%` | pct | 8.65 | 8.6500 | 0.0000 | `report_metrics::per_share_and_valuation.goodwill_pct_of_assets` | EXACT_MATCH |
| L334 | `32.8%` | pct | 32.8 | 32.8000 | 0.0000 | `report_metrics::extra.payout_ratio_fy26_pct` | EXACT_MATCH |
| L343 | `88.6 天` | days | 88.6 | 88.6000 | 0.0000 | `report_metrics::working_capital_days.TTM_to_2026H1.inventory_days` | EXACT_MATCH |
| L344 | `7.0%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::receivables_ageing.overdue_share_of_ar_pct.2026-09-30` | EXACT_MATCH |
| L345 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L346 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L358 | `8.65%` | pct | 8.65 | 8.6500 | 0.0000 | `report_metrics::per_share_and_valuation.goodwill_pct_of_assets` | EXACT_MATCH |
| L359 | `7.9%` | pct | 7.9 | 7.8900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L359 | `17.8 倍` | multiple | 17.8 | 17.7900 | 0.0100 | `verified_metrics::periods_verified[2027H1].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L360 | `43.1 億` | amount_yi | 43.1 | 43.0997 | 0.0003 | `raw_extracted::periods[2027H1].balance_sheet.deferred_tax_assets`（原表×1000→億） | EXACT_MATCH |
| L360 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L362 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L375 | `16.07%` | pct | 16.07 | 16.0700 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L375 | `15.42%` | pct | 15.42 | 15.4200 | 0.0000 | `verified_metrics::periods_verified[2026FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L375 | `15.07%` | pct | 15.07 | 15.0700 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.gross_margin_pct` | EXACT_MATCH |
| L375 | `16.25%` | pct | 16.25 | 16.2500 | 0.0000 | `verified_metrics::periods_verified[2027H1].ratios.gross_margin_pct` | EXACT_MATCH |
| L426 | `7.16%` | pct | 7.16 | 7.1600 | 0.0000 | `report_metrics::extra.idg_margin_fy26_pct` | EXACT_MATCH |
| L426 | `7.07%` | pct | 7.07 | 7.0700 | 0.0000 | `report_metrics::extra.idg_margin_h1_pct` | EXACT_MATCH |
| L427 | `0.38%` | pct | 0.38 | 0.3800 | 0.0000 | `report_metrics::extra.isg_margin_fy26_pct` | EXACT_MATCH |
| L427 | `9.41%` | pct | 9.41 | 9.4100 | 0.0000 | `report_metrics::extra.isg_margin_h1_pct` | EXACT_MATCH |
| L428 | `22.35%` | pct | 22.35 | 22.3500 | 0.0000 | `report_metrics::extra.ssg_margin_fy26_pct` | EXACT_MATCH |
| L428 | `25.12%` | pct | 25.12 | 25.1200 | 0.0000 | `report_metrics::extra.ssg_margin_h1_pct` | EXACT_MATCH |
| L462 | `2.93 倍` | multiple | 2.93 | 2.9300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.interest_coverage_ebit_x` | EXACT_MATCH |
| L468 | `HK$9.9` | amount_unit | 9.9 | 9.9000 | 0.0000 | `report_metrics::scenarios.bear.price_hkd`（每股/單價） | EXACT_MATCH |
| L469 | `HK$21.4` | amount_unit | 21.4 | 21.4000 | 0.0000 | `report_metrics::scenarios.base.price_hkd`（每股/單價） | EXACT_MATCH |
| L470 | `HK$34.7` | amount_unit | 34.7 | 34.7000 | 0.0000 | `report_metrics::scenarios.bull.price_hkd`（每股/單價） | EXACT_MATCH |
| L515 | `22.6%` | pct | 22.6 | 22.6000 | 0.0000 | `report_metrics::per_share_and_valuation.dilution_pct_so_far` | EXACT_MATCH |
| L22 | `US$24.4 億` | amount_yi | 24.4 | 24.3569 | 0.0431 | `report_metrics::adjusted_profit_reported.H1FY2027`（千→億） | ROUNDED_MATCH |
| L22 | `9%` | pct | 9 | 8.8300 | 0.1700 | `verified_metrics::periods_verified[2026FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L22 | `6%` | pct | 6 | 6.0700 | 0.0700 | `verified_metrics::standalone_quarters_verified[2027Q2_standalone].ratios.core_profit_margin_int_only_pct` | ROUNDED_MATCH |
| L22 | `10%` | pct | 10 | -10.4900 | 0.4900 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.true_ibd_incl_lease` | ROUNDED_MATCH |
| L30 | `US$1,009.7 億` | amount_yi | 1009.7 | 1009.7299 | 0.0299 | `verified_metrics::ttm_verified[2027H1_TTM].scale_yi.revenue` | ROUNDED_MATCH |
| L30 | `+45.6%` | pct | 45.6 | 45.5600 | 0.0400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L31 | `US$35.8 億` | amount_yi | 35.8 | 35.8330 | 0.0330 | `report_metrics::ttm_to_2026_09_30.adj_parent_profit_usd_m`（百萬→億） | ROUNDED_MATCH |
| L31 | `US$37.6 億` | amount_yi | 37.6 | 37.6179 | 0.0179 | `raw_extracted::periods[2026FY].balance_sheet.deferred_tax_assets`（原表×1000→億） | ROUNDED_MATCH |
| L32 | `15.3 億` | amount_yi | 15.3 | 15.3414 | 0.0414 | `report_metrics::receivables_ageing.over_90d_hkd.2026-09-30`（千→億） | ROUNDED_MATCH |
| L32 | `+160%` | pct | 160 | 160.2000 | 0.2000 | `report_metrics::receivables_ageing.over_90d_hkd.change_pct` | ROUNDED_MATCH |
| L33 | `US$31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L34 | `2.2%` | pct | 2.2 | 2.2300 | 0.0300 | `report_metrics::extra.div_yield_fy26_pct` | ROUNDED_MATCH |
| L35 | `8.7 倍` | multiple | 8.7 | 8.6800 | 0.0200 | `report_metrics::per_share_and_valuation.pe_on_adj_ttm_basic_x` | ROUNDED_MATCH |
| L35 | `10.6 倍` | multiple | 10.6 | 10.6400 | 0.0400 | `report_metrics::per_share_and_valuation.pe_on_fully_diluted_adj_x` | ROUNDED_MATCH |
| L35 | `4.9 倍` | multiple | 4.9 | 4.9200 | 0.0200 | `verified_metrics::periods_verified[2026FY].ratios.interest_coverage_ebit_x` | ROUNDED_MATCH |
| L51 | `46%` | pct | 46 | 45.5600 | 0.4400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L58 | `+21%` | pct | 21 | 20.8000 | 0.2000 | `report_metrics::five_year.roe_pct.FY2025` | ROUNDED_MATCH |
| L58 | `7.1%` | pct | 7.1 | 7.0700 | 0.0300 | `report_metrics::extra.idg_margin_h1_pct` | ROUNDED_MATCH |
| L60 | `25.1%` | pct | 25.1 | 25.1200 | 0.0200 | `report_metrics::extra.ssg_margin_h1_pct` | ROUNDED_MATCH |
| L65 | `192 億美元` | amount_yi | 192 | 192.3671 | 0.3671 | `raw_extracted::periods[2026FY].balance_sheet.trade_payable`（原表×1000→億） | ROUNDED_MATCH |
| L65 | `10 億美元` | amount_yi | 10 | 10.1051 | 0.1051 | `report_metrics::five_year.net_parent.FY2024`（千→億） | ROUNDED_MATCH |
| L65 | `+48%` | pct | 48 | 47.9200 | 0.0800 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.inventory` | ROUNDED_MATCH |
| L77 | `37 億美元` | amount_yi | 37 | 37.0761 | 0.0761 | `verified_metrics::ttm_verified[2027Q1_TTM].scale_yi.core_profit_full_fin` | ROUNDED_MATCH |
| L80 | `37 億美元` | amount_yi | 37 | 37.0761 | 0.0761 | `verified_metrics::ttm_verified[2027Q1_TTM].scale_yi.core_profit_full_fin` | ROUNDED_MATCH |
| L100 | `24.0 億` | amount_yi | 24 | 24.0111 | 0.0111 | `raw_extracted::periods[2027H1].income_statement.selling_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L100 | `15.0 億` | amount_yi | 15 | 14.9703 | 0.0297 | `raw_extracted::periods[2027H1].income_statement.admin_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L100 | `39.2 億` | amount_yi | 39.2 | 39.1869 | 0.0131 | `report_metrics::extra.core_gross_minus_3exp_usd_k`（千→億） | ROUNDED_MATCH |
| L101 | `33.7 億` | amount_yi | 33.7 | 33.7356 | 0.0356 | `report_metrics::extra.core_after_recurring_other_usd_k`（千→億） | ROUNDED_MATCH |
| L101 | `29.3 億` | amount_yi | 29.3 | 29.3321 | 0.0321 | `report_metrics::extra.core_after_finance_usd_k`（千→億） | ROUNDED_MATCH |
| L103 | `15.1%` | pct | 15.1 | 15.0700 | 0.0300 | `verified_metrics::periods_verified[2026H1].ratios.gross_margin_pct` | ROUNDED_MATCH |
| L103 | `16.3%` | pct | 16.3 | 16.2500 | 0.0500 | `verified_metrics::periods_verified[2027H1].ratios.gross_margin_pct` | ROUNDED_MATCH |
| L105 | `30.6 億` | amount_yi | 30.6 | 30.5591 | 0.0409 | `raw_extracted::periods[2025FY].balance_sheet.deferred_tax_assets`（原表×1000→億） | ROUNDED_MATCH |
| L107 | `43 億` | amount_yi | 43 | 43.0997 | 0.0997 | `raw_extracted::periods[2027H1].balance_sheet.deferred_tax_assets`（原表×1000→億） | ROUNDED_MATCH |
| L107 | `+15%` | pct | 15 | 15.0700 | 0.0700 | `verified_metrics::periods_verified[2026H1].ratios.gross_margin_pct` | ROUNDED_MATCH |
| L115 | `46%` | pct | 46 | 45.5600 | 0.4400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L115 | `25 天` | days | 25 | 24.9000 | 0.1000 | `report_metrics::working_capital_days.FY2026.cash_conversion_cycle_days` | ROUNDED_MATCH |
| L122 | `+76%` | pct | 76 | 76.3300 | 0.3300 | `verified_metrics::periods_verified[2026FY].ratios.core_profit_share_of_op_pct` | ROUNDED_MATCH |
| L134 | `46%` | pct | 46 | 45.5600 | 0.4400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L135 | `70.4 億` | amount_yi | 70.4 | 70.4217 | 0.0217 | `raw_extracted::periods[2026FY].notes.inventory_breakdown.原材料及在製品`（原表×1000→億） | ROUNDED_MATCH |
| L135 | `128.3 億` | amount_yi | 128.3 | 128.3478 | 0.0478 | `raw_extracted::periods[2027H1].notes.inventory_breakdown.原材料及在製品`（原表×1000→億） | ROUNDED_MATCH |
| L135 | `41.5 億` | amount_yi | 41.5 | 41.5195 | 0.0195 | `raw_extracted::periods[2026FY].notes.inventory_breakdown.製成品`（原表×1000→億） | ROUNDED_MATCH |
| L135 | `72.0 億` | amount_yi | 72 | 71.9603 | 0.0397 | `raw_extracted::periods[2027H1].notes.inventory_breakdown.製成品`（原表×1000→億） | ROUNDED_MATCH |
| L141 | `+160%` | pct | 160 | 160.2000 | 0.2000 | `report_metrics::receivables_ageing.over_90d_hkd.change_pct` | ROUNDED_MATCH |
| L142 | `+130%` | pct | 130 | 130.4000 | 0.4000 | `report_metrics::receivables_ageing.overdue_net.change_pct` | ROUNDED_MATCH |
| L149 | `US$66.1 億` | amount_yi | 66.1 | 66.1300 | 0.0300 | `report_metrics::per_share_and_valuation.goodwill_plus_trademark_usd_m`（百萬→億） | ROUNDED_MATCH |
| L150 | `10%` | pct | 10 | -10.4900 | 0.4900 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.true_ibd_incl_lease` | ROUNDED_MATCH |
| L151 | `US$88.8 億` | amount_yi | 88.8 | 88.8321 | 0.0321 | `raw_extracted::periods[2027H1].balance_sheet.intangible_assets`（原表×1000→億） | ROUNDED_MATCH |
| L151 | `US$63.9 億` | amount_yi | 63.9 | 63.9182 | 0.0182 | `raw_extracted::periods[2027H1].balance_sheet.equity_parent`（原表×1000→億） | ROUNDED_MATCH |
| L151 | `-US$24.9 億` | amount_yi | -24.9 | -24.9140 | 0.0140 | `report_metrics::per_share_and_valuation.tangible_equity_usd_m`（百萬→億） | ROUNDED_MATCH |
| L152 | `4.9 倍` | multiple | 4.9 | 4.9200 | 0.0200 | `verified_metrics::periods_verified[2026FY].ratios.interest_coverage_ebit_x` | ROUNDED_MATCH |
| L154 | `27%` | pct | 27 | 26.6000 | 0.4000 | `report_metrics::five_year.roe_pct.FY2023` | ROUNDED_MATCH |
| L162 | `31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L171 | `8.8%` | pct | 8.8 | 8.8300 | 0.0300 | `verified_metrics::periods_verified[2026FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L172 | `5.6 倍` | multiple | 5.6 | 5.5600 | 0.0400 | `verified_metrics::periods_verified[2026FY].ratios.unrestricted_cash_to_st_debt_x` | ROUNDED_MATCH |
| L173 | `7.9 倍` | multiple | 7.9 | 7.8700 | 0.0300 | `report_metrics::extra.interest_cover_core_h1_x` | ROUNDED_MATCH |
| L180 | `31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L183 | `US$20 億` | amount_yi | 20 | -19.9741 | 0.0259 | `raw_extracted::periods[2026FY].cash_flow.fcf`（原表×1000→億） | ROUNDED_MATCH |
| L183 | `20 億` | amount_yi | 20 | -19.9741 | 0.0259 | `raw_extracted::periods[2026FY].cash_flow.fcf`（原表×1000→億） | ROUNDED_MATCH |
| L184 | `US$20 億` | amount_yi | 20 | -19.9741 | 0.0259 | `raw_extracted::periods[2026FY].cash_flow.fcf`（原表×1000→億） | ROUNDED_MATCH |
| L184 | `15.0 億` | amount_yi | 15 | 14.9703 | 0.0297 | `raw_extracted::periods[2027H1].income_statement.admin_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L185 | `US$20.5 億` | amount_yi | 20.5 | 20.4874 | 0.0126 | `report_metrics::adjusted_profit_reported.FY2026`（千→億） | ROUNDED_MATCH |
| L187 | `277.5 億` | amount_yi | 277.5 | 277.5113 | 0.0113 | `raw_extracted::periods[2026FY].parent_balance_sheet.total_assets`（原表×1000→億） | ROUNDED_MATCH |
| L187 | `162.7 億` | amount_yi | 162.7 | 162.6521 | 0.0479 | `raw_extracted::periods[2026FY].notes.parent_ltei_subsidiaries`（原表×1000→億） | ROUNDED_MATCH |
| L191 | `US$14.2 億` | amount_yi | 14.2 | 14.2203 | 0.0203 | `raw_extracted::periods[2027H1].balance_sheet.minority_equity`（原表×1000→億） | ROUNDED_MATCH |
| L217 | `7.8 億` | amount_yi | 7.8 | 7.8351 | 0.0351 | `raw_extracted::periods[2027H1].cash_flow.capex_cash_paid`（原表×1000→億） | ROUNDED_MATCH |
| L227 | `US$20 億` | amount_yi | 20 | -19.9741 | 0.0259 | `raw_extracted::periods[2026FY].cash_flow.fcf`（原表×1000→億） | ROUNDED_MATCH |
| L227 | `8.8 億` | amount_yi | 8.8 | 8.7844 | 0.0156 | `raw_extracted::periods[2026FY].balance_sheet.short_term_borrowings`（原表×1000→億） | ROUNDED_MATCH |
| L249 | `41%` | pct | 41 | 41.1000 | 0.1000 | `report_metrics::per_share_and_valuation.fcf_conversion_ttm_pct` | ROUNDED_MATCH |
| L249 | `8.7 倍` | multiple | 8.7 | 8.6800 | 0.0200 | `report_metrics::per_share_and_valuation.pe_on_adj_ttm_basic_x` | ROUNDED_MATCH |
| L249 | `10.6 倍` | multiple | 10.6 | 10.6400 | 0.0400 | `report_metrics::per_share_and_valuation.pe_on_fully_diluted_adj_x` | ROUNDED_MATCH |
| L256 | `HK$2,427 億` | amount_yi | 2427 | 2426.7000 | 0.3000 | `report_metrics::per_share_and_valuation.mktcap_hkd_bn`（十億→億） | ROUNDED_MATCH |
| L256 | `US$311 億` | amount_yi | 311 | 311.1100 | 0.1100 | `report_metrics::per_share_and_valuation.mktcap_usd_bn`（十億→億） | ROUNDED_MATCH |
| L257 | `128.3 億股` | shares_yi | 128.3 | 128.2604 | 0.0396 | `report_metrics::per_share_and_valuation.shares_outstanding`（股→億股） | ROUNDED_MATCH |
| L257 | `US$311 億` | amount_yi | 311 | 311.1100 | 0.1100 | `report_metrics::per_share_and_valuation.mktcap_usd_bn`（十億→億） | ROUNDED_MATCH |
| L257 | `US$35.8 億` | amount_yi | 35.8 | 35.8330 | 0.0330 | `report_metrics::ttm_to_2026_09_30.adj_parent_profit_usd_m`（百萬→億） | ROUNDED_MATCH |
| L257 | `8.7 倍` | multiple | 8.7 | 8.6800 | 0.0200 | `report_metrics::per_share_and_valuation.pe_on_adj_ttm_basic_x` | ROUNDED_MATCH |
| L258 | `157.2 億股` | shares_yi | 157.2 | 157.2330 | 0.0330 | `report_metrics::per_share_and_valuation.fully_diluted_shares_m`（百萬股→億股） | ROUNDED_MATCH |
| L258 | `10.6 倍` | multiple | 10.6 | 10.6400 | 0.0400 | `report_metrics::per_share_and_valuation.pe_on_fully_diluted_adj_x` | ROUNDED_MATCH |
| L259 | `4.9 倍` | multiple | 4.9 | 4.9200 | 0.0200 | `verified_metrics::periods_verified[2026FY].ratios.interest_coverage_ebit_x` | ROUNDED_MATCH |
| L260 | `-US$24.9 億` | amount_yi | -24.9 | -24.9140 | 0.0140 | `report_metrics::per_share_and_valuation.tangible_equity_usd_m`（百萬→億） | ROUNDED_MATCH |
| L262 | `14.7 億` | amount_yi | 14.7 | 14.7440 | 0.0440 | `verified_metrics::ttm_verified[2027H1_TTM].scale_yi.free_cash_flow` | ROUNDED_MATCH |
| L267 | `10.6 倍` | multiple | 10.6 | 10.6400 | 0.0400 | `report_metrics::per_share_and_valuation.pe_on_fully_diluted_adj_x` | ROUNDED_MATCH |
| L267 | `18 倍` | multiple | 18 | 17.7900 | 0.2100 | `verified_metrics::periods_verified[2027H1].ratios.unrestricted_cash_to_st_debt_x` | ROUNDED_MATCH |
| L268 | `157.2 億股` | shares_yi | 157.2 | 157.2330 | 0.0330 | `report_metrics::per_share_and_valuation.fully_diluted_shares_m`（百萬股→億股） | ROUNDED_MATCH |
| L268 | `US$311 億` | amount_yi | 311 | 311.1100 | 0.1100 | `report_metrics::per_share_and_valuation.mktcap_usd_bn`（十億→億） | ROUNDED_MATCH |
| L268 | `31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L269 | `41%` | pct | 41 | 41.1000 | 0.1000 | `report_metrics::per_share_and_valuation.fcf_conversion_ttm_pct` | ROUNDED_MATCH |
| L270 | `10%` | pct | 10 | -10.4900 | 0.4900 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026FY_vs_2025FY_BS.true_ibd_incl_lease` | ROUNDED_MATCH |
| L270 | `11%` | pct | 11 | 11.2200 | 0.2200 | `verified_metrics::periods_verified[2026Q1].ratios.other_income_share_of_op_pct` | ROUNDED_MATCH |
| L270 | `3.6 倍` | multiple | 3.6 | 3.6400 | 0.0400 | `verified_metrics::ttm_verified[2027Q1_TTM].ratios.interest_coverage_ebit_x` | ROUNDED_MATCH |
| L270 | `4.9 倍` | multiple | 4.9 | 4.9200 | 0.0200 | `verified_metrics::periods_verified[2026FY].ratios.interest_coverage_ebit_x` | ROUNDED_MATCH |
| L272 | `157.2 億股` | shares_yi | 157.2 | 157.2330 | 0.0330 | `report_metrics::per_share_and_valuation.fully_diluted_shares_m`（百萬股→億股） | ROUNDED_MATCH |
| L276 | `US$20 億` | amount_yi | 20 | 19.9007 | 0.0993 | `verified_metrics::periods_verified[2027H1].scale_yi.ocf` | ROUNDED_MATCH |
| L276 | `10 倍` | multiple | 10 | 10.4400 | 0.4400 | `report_metrics::per_share_and_valuation.pe_on_adj_ttm_x` | ROUNDED_MATCH |
| L277 | `US$36 億` | amount_yi | 36 | 35.8453 | 0.1547 | `raw_extracted::periods[2025FY].income_statement.selling_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L278 | `US$50 億` | amount_yi | 50 | 49.8353 | 0.1647 | `raw_extracted::periods[2026FY].notes.cash_and_deposits_total`（原表×1000→億） | ROUNDED_MATCH |
| L278 | `9%` | pct | 9 | 8.8300 | 0.1700 | `verified_metrics::periods_verified[2026FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L288 | `36 億` | amount_yi | 36 | 35.8453 | 0.1547 | `raw_extracted::periods[2025FY].income_statement.selling_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L294 | `US$18 億` | amount_yi | 18 | 17.7730 | 0.2270 | `report_metrics::ttm_to_2026_09_30.capex_usd_m`（百萬→億） | ROUNDED_MATCH |
| L295 | `13%` | pct | 13 | 12.7500 | 0.2500 | `verified_metrics::periods_verified[2025FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L310 | `55%` | pct | 55 | 54.9600 | 0.0400 | `verified_metrics::periods_verified[2026Q1].ratios.core_profit_share_of_op_pct` | ROUNDED_MATCH |
| L313 | `7.1%` | pct | 7.1 | 7.0700 | 0.0300 | `report_metrics::extra.idg_margin_h1_pct` | ROUNDED_MATCH |
| L330 | `+46%` | pct | 46 | 45.5600 | 0.4400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L330 | `41%` | pct | 41 | 41.1000 | 0.1000 | `report_metrics::per_share_and_valuation.fcf_conversion_ttm_pct` | ROUNDED_MATCH |
| L331 | `31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L332 | `25%` | pct | 25 | 25.1200 | 0.1200 | `report_metrics::extra.ssg_margin_h1_pct` | ROUNDED_MATCH |
| L332 | `+160%` | pct | 160 | 160.2000 | 0.2000 | `report_metrics::receivables_ageing.over_90d_hkd.change_pct` | ROUNDED_MATCH |
| L333 | `10.6 倍` | multiple | 10.6 | 10.6400 | 0.0400 | `report_metrics::per_share_and_valuation.pe_on_fully_diluted_adj_x` | ROUNDED_MATCH |
| L342 | `6%` | pct | 6 | 6.0700 | 0.0700 | `verified_metrics::standalone_quarters_verified[2027Q2_standalone].ratios.core_profit_margin_int_only_pct` | ROUNDED_MATCH |
| L343 | `100 天` | days | 100 | 99.9000 | 0.1000 | `report_metrics::working_capital_days.FY2026.payable_days` | ROUNDED_MATCH |
| L345 | `9%` | pct | 9 | 8.8300 | 0.1700 | `verified_metrics::periods_verified[2026FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L347 | `US$31.6 億` | amount_yi | 31.6 | 31.6140 | 0.0140 | `report_metrics::extra.net_debt_incl_warrant_usd_m`（百萬→億） | ROUNDED_MATCH |
| L347 | `US$50 億` | amount_yi | 50 | 49.8353 | 0.1647 | `raw_extracted::periods[2026FY].notes.cash_and_deposits_total`（原表×1000→億） | ROUNDED_MATCH |
| L348 | `US$3 億` | amount_yi | 3 | 3.0540 | 0.0540 | `raw_extracted::periods[2026FY].balance_sheet.lease_liabilities`（原表×1000→億） | ROUNDED_MATCH |
| L358 | `-24.9 億` | amount_yi | -24.9 | -24.9140 | 0.0140 | `report_metrics::per_share_and_valuation.tangible_equity_usd_m`（百萬→億） | ROUNDED_MATCH |
| L358 | `+160%` | pct | 160 | 160.2000 | 0.2000 | `report_metrics::receivables_ageing.over_90d_hkd.change_pct` | ROUNDED_MATCH |
| L359 | `7.9 倍` | multiple | 7.9 | 7.8700 | 0.0300 | `report_metrics::extra.interest_cover_core_h1_x` | ROUNDED_MATCH |
| L360 | `41%` | pct | 41 | 41.1000 | 0.1000 | `report_metrics::per_share_and_valuation.fcf_conversion_ttm_pct` | ROUNDED_MATCH |
| L361 | `+45.6%` | pct | 45.6 | 45.5600 | 0.0400 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | ROUNDED_MATCH |
| L361 | `36%` | pct | 36 | 35.5000 | 0.5000 | `report_metrics::per_share_and_valuation.roe_adj_ttm_ex_warrant_liab_pct` | ROUNDED_MATCH |
| L468 | `US$20 億` | amount_yi | 20 | -19.9741 | 0.0259 | `raw_extracted::periods[2026FY].cash_flow.fcf`（原表×1000→億） | ROUNDED_MATCH |
| L468 | `10 倍` | multiple | 10 | 10.4400 | 0.4400 | `report_metrics::per_share_and_valuation.pe_on_adj_ttm_x` | ROUNDED_MATCH |
| L469 | `US$36 億` | amount_yi | 36 | 35.8453 | 0.1547 | `raw_extracted::periods[2025FY].income_statement.selling_expenses`（原表×1000→億） | ROUNDED_MATCH |
| L469 | `+13%` | pct | 13 | 12.7500 | 0.2500 | `verified_metrics::periods_verified[2025FY].ratios.true_ibd_ratio_pct` | ROUNDED_MATCH |
| L470 | `US$50 億` | amount_yi | 50 | 49.8353 | 0.1647 | `raw_extracted::periods[2026FY].notes.cash_and_deposits_total`（原表×1000→億） | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L5 | `HK$18.92` | amount_unit | 18.92 | subtitle: 分析基準：2025/26 年報（2026-06-26 刊發）＋ 2026/27 中期報告（2026-12-07 刊發）｜ |
| L9 | `US$36.9 億` | amount_yi | 36.9 | score_note: 扣分主要在「面子」（盈利含大量非現金項目、獲現率低）、「底子」（存貨與 90 天以上應收暴增、商譽＋商標佔總資產 8 |
| L9 | `24.4%` | pct | 24.4 | score_note: 扣分主要在「面子」（盈利含大量非現金項目、獲現率低）、「底子」（存貨與 90 天以上應收暴增、商譽＋商標佔總資產 8 |
| L22 | `+170%` | pct | 170 | > [!VERDICT] **持有觀察**　① 一句話理由：經調整盈利確實躍升（半年 US$24.4 億、同比 +170%），但核心利潤獲現 |
| L22 | `1.2 倍` | multiple | 1.2 | > [!VERDICT] **持有觀察**　① 一句話理由：經調整盈利確實躍升（半年 US$24.4 億、同比 +170%），但核心利潤獲現 |
| L22 | `70 天` | days | 70 | > [!VERDICT] **持有觀察**　① 一句話理由：經調整盈利確實躍升（半年 US$24.4 億、同比 +170%），但核心利潤獲現 |
| L42 | `HK$11.51` | amount_unit | 11.51 | - **認股權證（warrant）**：一種「用固定價買公司新股」的權利。聯想 2025 年 1 月發了 11.5 億份，行使價 HK$11 |
| L51 | `800 億美元` | amount_yi | 800 | > [!TLDR] 本章一句話：本業是「一台現金牛＋一台剛點火的新引擎＋一台穩定收租機」；半年 46% 的增長幾乎全部來自伺服器，而成長能否 |
| L58 | `344.7（表列億）` | amount_yi | 344.7 | \| 設備業務（PC／手機／平板） \| 344.7 \| +21% \| 7.1% \| 現金牛，全球 PC 份額 24.4% 創新高 \ |
| L58 | `24.4%` | pct | 24.4 | \| 設備業務（PC／手機／平板） \| 344.7 \| +21% \| 7.1% \| 現金牛，全球 PC 份額 24.4% 創新高 \ |
| L59 | `198.5（表列億）` | amount_yi | 198.5 | \| 基建業務（伺服器／存儲） \| 198.5 \| **+137%** \| **9.4%** \| 新引擎，一年前還在虧 \| |
| L59 | `+137%` | pct | 137 | \| 基建業務（伺服器／存儲） \| 198.5 \| **+137%** \| **9.4%** \| 新引擎，一年前還在虧 \| |
| L60 | `59.6（表列億）` | amount_yi | 59.6 | \| 服務業務（運維／方案） \| 59.6 \| +24% \| 25.1% \| 高毛利穩定器 \| |
| L60 | `+24%` | pct | 24 | \| 服務業務（運維／方案） \| 59.6 \| +24% \| 25.1% \| 高毛利穩定器 \| |
| L61 | `-31.1（表列億）` | amount_yi | -31.1 | \| 抵銷 \| -31.1 \| — \| — \| 集團內部交易 \| |
| L65 | `198.5 億美元` | amount_yi | 198.5 | **一個好消息**：基建業務半年收入 198.5 億美元，已經超過它上一個完整財年（192 億美元）的全年收入。單季（7–9 月）收入 11 |
| L65 | `113 億美元` | amount_yi | 113 | **一個好消息**：基建業務半年收入 198.5 億美元，已經超過它上一個完整財年（192 億美元）的全年收入。單季（7–9 月）收入 11 |
| L65 | `800 億美元` | amount_yi | 800 | **一個好消息**：基建業務半年收入 198.5 億美元，已經超過它上一個完整財年（192 億美元）的全年收入。單季（7–9 月）收入 11 |
| L65 | `+178%` | pct | 178 | **一個好消息**：基建業務半年收入 198.5 億美元，已經超過它上一個完整財年（192 億美元）的全年收入。單季（7–9 月）收入 11 |
| L65 | `9.6%` | pct | 9.6 | **一個好消息**：基建業務半年收入 198.5 億美元，已經超過它上一個完整財年（192 億美元）的全年收入。單季（7–9 月）收入 11 |
| L84 | `35.96 億` | amount_yi | 35.96 | \| 會計列賬歸母利潤 \| **-12.48** \| 由 +8.46 轉虧 \| 受認股權證估值虧損 35.96 億拖累 \| |
| L85 | `+170%` | pct | 170 | \| 公司「經調整」歸母利潤 \| **24.36** \| +170% \| 剔走認股權證、攤銷、減值、FVTPL 收益等 \| |
| L92 | `US$35.96 億` | amount_yi | 35.96 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L92 | `HK$1.43` | amount_unit | 1.43 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L92 | `HK$11.51` | amount_unit | 11.51 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L92 | `HK$9` | amount_unit | 9 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L92 | `HK$36` | amount_unit | 36 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L92 | `HK$11.51` | amount_unit | 11.51 | 1. **認股權證公允值虧損 US$35.96 億（半年）**：2025 年 1 月，公司向楊元慶全資持有的 Sureinvest、管理層投 |
| L94 | `1.05 倍` | multiple | 1.05 | 3. **無形資產攤銷 US$3.92 億（其中「併購所產生」部分 US$0.32 億）**：攤銷來自商標、客戶關係、專利及自用軟件；公司對 |
| L100 | `92.9 億` | amount_yi | 92.9 | 毛利（92.9 億）－銷售費用（24.0 億）－行政費用（15.0 億）－研發（14.8 億）＝**39.2 億（核心經營利潤率 6.85% |
| L100 | `6.85%` | pct | 6.85 | 毛利（92.9 億）－銷售費用（24.0 億）－行政費用（15.0 億）－研發（14.8 億）＝**39.2 億（核心經營利潤率 6.85% |
| L107 | `5.6%` | pct | 5.6 | **一個要小心的地方**：遞延所得稅資產 US$43.1 億（佔總資產 5.6%，比上財年 +15%）。這是「未來可以少交稅」的憑證，前提是 |
| L124 | `+94.3 億` | amount_yi | 94.3 | \| 應付貿易賬款及票據（US$ 億） \| 119.8 \| 192.4 \| **286.7** \| +49%（+94.3 億） \| |
| L124 | `+49%` | pct | 49 | \| 應付貿易賬款及票據（US$ 億） \| 119.8 \| 192.4 \| **286.7** \| +49%（+94.3 億） \| |
| L125 | `27.7 天` | days | 27.7 | \| 存貨週轉天數 \| 49.9 \| 60.9 \| **88.6** \| +27.7 天 \| |
| L126 | `8.2 天` | days | 8.2 | \| 應收週轉天數 \| 54.5 \| 64.0 \| **72.2** \| +8.2 天 \| |
| L127 | `23.5 天` | days | 23.5 | \| 應付週轉天數 \| 75.4 \| 99.9 \| **123.4** \| +23.5 天 \| |
| L128 | `12.6 天` | days | 12.6 | \| 現金週轉週期 \| 29.0 \| 24.9 \| **37.5** \| +12.6 天 \| |
| L134 | `US$38.2 億` | amount_yi | 38.2 | - **較溫和的一層**：生意半年內做大 46%，存貨與應收自然要跟著長。而且應付（欠供應商）增長更快（+49%），淨營運資金佔用只有約 U |
| L134 | `+49%` | pct | 49 | - **較溫和的一層**：生意半年內做大 46%，存貨與應收自然要跟著長。而且應付（欠供應商）增長更快（+49%），淨營運資金佔用只有約 U |
| L135 | `+82%` | pct | 82 | - **較嚴厲的一層**：存貨天數由 60.9 升到 88.6 天；原材料及在製品由 70.4 億增至 128.3 億（+82%）、製成品由 |
| L135 | `+73%` | pct | 73 | - **較嚴厲的一層**：存貨天數由 60.9 升到 88.6 天；原材料及在製品由 70.4 億增至 128.3 億（+82%）、製成品由 |
| L144 | `+79%` | pct | 79 | \| 應收虧損撥備（US$ 億） \| 2.04 \| 3.65 \| +79% \| |
| L150 | `34%` | pct | 34 | - 但 **截至 2025 年 3 月底（2025 全年），商譽單項就佔總資產 11.15%（4,933÷44,231），早已破張氏 10% |
| L154 | `12.4%` | pct | 12.4 | **另一條張氏紅線：其他應收款佔總資產 12.4%**（US$94.6 億）。細看附註 11：主要是「向分包商交付原材料而應收的賬款」US$ |
| L162 | `36.9 億美元` | amount_yi | 36.9 | > [!TLDR] 本章一句話：銀行債極輕（有息負債／總資產 7.9%），但認股權證 36.9 億美元屬「可現金結算」的類債項；把它計入，公 |
| L173 | `19 倍` | multiple | 19 | \| 利息保障（核心 EBIT／含保理成本之利息） \| — \| **7.9 倍** \| 分母 US$4.27 億含保理 US$2.54 |
| L175 | `-31.6 億` | amount_yi | -31.6 | \| **把認股權證負債計入後淨現金／（負債）** \| +1.5 億 \| **-31.6 億** \| 認股權證負債由 0.97 億升至 |
| L175 | `36.9 億` | amount_yi | 36.9 | \| **把認股權證負債計入後淨現金／（負債）** \| +1.5 億 \| **-31.6 億** \| 認股權證負債由 0.97 億升至 |
| L176 | `-2.7 億` | amount_yi | -2.7 | \| 再加租賃負債 \| -2.7 億 \| **-35.4 億** \| 2026-03-31 租賃負債 4.15 億；2026-09-3 |
| L176 | `-35.4 億` | amount_yi | -35.4 | \| 再加租賃負債 \| -2.7 億 \| **-35.4 億** \| 2026-03-31 租賃負債 4.15 億；2026-09-3 |
| L180 | `36.9 億美元` | amount_yi | 36.9 | **為什麼要把認股權證算進來？** 這 36.9 億美元負債，公司可以選擇「以現金支付」來履行（附註 15 明文）。既然存在現金結算的可能， |
| L183 | `16.67 億股` | shares_yi | 16.67 | - 2028 年 1 月到期的零息可換股債券 US$20 億（Alat／沙特主權基金 PIF 系持有，轉換價 HK$9.37，全數轉換＝16 |
| L183 | `13.0%` | pct | 13 | - 2028 年 1 月到期的零息可換股債券 US$20 億（Alat／沙特主權基金 PIF 系持有，轉換價 HK$9.37，全數轉換＝16 |
| L183 | `HK$9.37` | amount_unit | 9.37 | - 2028 年 1 月到期的零息可換股債券 US$20 億（Alat／沙特主權基金 PIF 系持有，轉換價 HK$9.37，全數轉換＝16 |
| L183 | `HK$9.37` | amount_unit | 9.37 | - 2028 年 1 月到期的零息可換股債券 US$20 億（Alat／沙特主權基金 PIF 系持有，轉換價 HK$9.37，全數轉換＝16 |
| L184 | `HK$35.74` | amount_unit | 35.74 | - 2033 年 6 月到期的零息可換股債券 US$20 億（轉換價 HK$35.74，**6 年後才可轉換**）。會計上分拆權益部分 US |
| L185 | `6.54%` | pct | 6.54 | - 票據 US$20.5 億（2030／2028／2032 到期，息率 3.42%–6.54%），無抵押。 |
| L187 | `110.4 億` | amount_yi | 110.4 | **母公司層面**：母公司總資產 277.5 億、總權益 51.0 億，對附屬公司投資 162.7 億、應收附屬公司賬款 110.4 億—— |
| L187 | `98.4%` | pct | 98.4 | **母公司層面**：母公司總資產 277.5 億、總權益 51.0 億，對附屬公司投資 162.7 億、應收附屬公司賬款 110.4 億—— |
| L189 | `US$176.9 億` | amount_yi | 176.9 | 值得一提：母公司**應付附屬公司賬款 US$176.9 億 > 應收附屬 US$110.4 億，即淨欠子公司 US$66.5 億**。這說明 |
| L189 | `US$110.4 億` | amount_yi | 110.4 | 值得一提：母公司**應付附屬公司賬款 US$176.9 億 > 應收附屬 US$110.4 億，即淨欠子公司 US$66.5 億**。這說明 |
| L191 | `35.96 億` | amount_yi | 35.96 | **少數股東的「不對稱」**：其他非控制性權益 US$14.2 億，佔母公司權益加少數權益的 18.2%，但半年只分到損益 US$0.58  |
| L191 | `18.2%` | pct | 18.2 | **少數股東的「不對稱」**：其他非控制性權益 US$14.2 億，佔母公司權益加少數權益的 18.2%，但半年只分到損益 US$0.58  |
| L219 | `58%` | pct | 58 | 管理層的回應是「客戶預付款＋第三方融資控制信用風險」、「與金融機構合作支持客戶融資需求」。這是行業常規做法，但**第三方融資會把信用風險轉成 |
| L227 | `6.6 億` | amount_yi | 6.6 | \| 2026 年 4–9 月 \| + \| − \| + \| 蠻牛型 \| 表面靠發債；**剔除 2033 可換股債券發行淨所得款 U |
| L256 | `HK$18.92` | amount_unit | 18.92 | \| 股價 / 市值 \| HK$18.92 / HK$2,427 億（US$311 億） \| 128.26 億股，2026-09-30  |
| L263 | `-49.7%` | pct | -49.7 | \| 歷史位置 \| 2026-09-18 高位 HK$37.58 → 現價 -49.7% \| 月線數據見附錄 B \| |
| L263 | `HK$37.58` | amount_unit | 37.58 | \| 歷史位置 \| 2026-09-18 高位 HK$37.58 → 現價 -49.7% \| 月線數據見附錄 B \| |
| L267 | `15 倍` | multiple | 15 | 1. **以硬件股標準，7.3 倍 EV/EBIT 與 10.6 倍經調整 PE 不算貴**。券商現時多以 15 倍目標市盈率建模（里昂 2 |
| L267 | `15 倍` | multiple | 15 | 1. **以硬件股標準，7.3 倍 EV/EBIT 與 10.6 倍經調整 PE 不算貴**。券商現時多以 15 倍目標市盈率建模（里昂 2 |
| L268 | `US$346.4 億` | amount_yi | 346.4 | 2. **兩種一致的口徑互相驗證**：①全稀釋股數（157.2 億股）計市值 US$380 億、不計權證負債 → EV/EBIT 7.3 倍 |
| L268 | `6.7 倍` | multiple | 6.7 | 2. **兩種一致的口徑互相驗證**：①全稀釋股數（157.2 億股）計市值 US$380 億、不計權證負債 → EV/EBIT 7.3 倍 |
| L269 | `US$0.55` | amount_unit | 0.55 | 3. **但「平」有兩個實質折扣**：①自由現金流只有經調整盈利的 41%（P/FCF 21.1 倍），賺的是利潤、收到的是存貨與應收；②經 |
| L270 | `1.5 倍` | multiple | 1.5 | 4. **經濟利潤錨**：張氏公式「合理市賬率 ≈ 股東回報率 ÷ 股權成本」。以經調整 ROE 35.5%（把權證負債加回權益後）計，k  |
| L277 | `12 倍` | multiple | 12 | \| 基準 \| AI 伺服器盈利可持續但增速放緩；US$36 億、12 倍 \| **HK$21.4** \| |
| L278 | `800 億` | amount_yi | 800 | \| 牛 \| 800 億訂單兌現、基建利潤率企穩 9% 以上；US$50 億、14 倍 \| **HK$34.7** \| |
| L278 | `14 倍` | multiple | 14 | \| 牛 \| 800 億訂單兌現、基建利潤率企穩 9% 以上；US$50 億、14 倍 \| **HK$34.7** \| |
| L280 | `-48%` | pct | -48 | 現價 HK$18.92 貼近基準情景下緣。若熊／基準／牛各給 1/3 權重，概率加權價約 HK$22（+16%）；但單邊下行可達 -48%， |
| L280 | `HK$18.92` | amount_unit | 18.92 | 現價 HK$18.92 貼近基準情景下緣。若熊／基準／牛各給 1/3 權重，概率加權價約 HK$22（+16%）；但單邊下行可達 -48%， |
| L280 | `HK$22` | amount_unit | 22 | 現價 HK$18.92 貼近基準情景下緣。若熊／基準／牛各給 1/3 權重，概率加權價約 HK$22（+16%）；但單邊下行可達 -48%， |
| L288 | `56.5%` | pct | 56.5 | > [!TLDR] 本章一句話：三個必須知道的故事：認股權證把 36 億估值虧損寫進損益表（非現金但非幻覺）、2029 債券以 2.93 倍 |
| L292 | `US$36.92 億` | amount_yi | 36.92 | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億）。行使價原 HK$1 |
| L292 | `US$35.96 億` | amount_yi | 35.96 | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億）。行使價原 HK$1 |
| L292 | `HK$1.43` | amount_unit | 1.43 | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億）。行使價原 HK$1 |
| L292 | `HK$12.31` | amount_unit | 12.31 | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億）。行使價原 HK$1 |
| L292 | `HK$11.51` | amount_unit | 11.51 | - **現象**：2025-01-08 發行 11.5 億份認股權證，每份 HK$1.43（集資 HK$16.45 億）。行使價原 HK$1 |
| L293 | `HK$12.04` | amount_unit | 12.04 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L293 | `HK$1.43` | amount_unit | 1.43 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L293 | `HK$36` | amount_unit | 36 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L293 | `HK$25` | amount_unit | 25 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L293 | `HK$11.51` | amount_unit | 11.51 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L293 | `HK$36` | amount_unit | 36 | - **機理**：發行時股價 HK$12.04，公司收到每份 HK$1.43；如今股價 HK$36–37，權證內含價值約 HK$25/份。差 |
| L294 | `12.30 億股` | shares_yi | 12.3 | - **影響**：若全數行使，公司可收約 **US$18 億現金**、發行 12.30 億股（+9.59%），權證負債清零、權益增加；若公司 |
| L294 | `+9.59%` | pct | 9.59 | - **影響**：若全數行使，公司可收約 **US$18 億現金**、發行 12.30 億股（+9.59%），權證負債清零、權益增加；若公司 |
| L298 | `4.214 億股` | shares_yi | 4.214 | - 期內 4.50 億美元本金按 HK$8.37 轉股，發行 4.214 億股（+3.29%），2029 債券已於 9 月 14 日悉數轉換 |
| L299 | `2.10 億股` | shares_yi | 2.1 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L299 | `2.10 億股` | shares_yi | 2.1 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L299 | `US$6.60 億` | amount_yi | 6.6 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L299 | `US$6.60 億` | amount_yi | 6.6 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L299 | `HK$24.88` | amount_unit | 24.88 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L299 | `HK$24.88` | amount_unit | 24.88 | - **另 2.25 億美元本金「以總代價約 US$6.60 億現金回購並註銷」**（附註 14、MD&A）。按換股價 HK$8.37 計， |
| L300 | `2.10 億股` | shares_yi | 2.1 | - **定性（不下結論）**：現金回購價實質反映深度價內轉換權的市場公允價值，以現金換取減少約 2.10 億股攤薄（約 1.6%）；惟中期報 |
| L305 | `0.6%` | pct | 0.6 | - **定性**：規模不大（兩宗收購對價合共 US$4.60 億，約佔總資產 0.6%），但說明公司用現金買能力而非自建；商譽再增，家底更依 |
| L307 | `56.5%` | pct | 56.5 | **④ 股價與市場敘事：兩個月腰斬 56.5%** |
| L308 | `HK$37.58` | amount_unit | 37.58 | - 2026-09-18 收 HK$37.58 創歷史新高 → 11-20 收 HK$16.35 → 12-18 收 HK$18.92。 |
| L308 | `HK$16.35` | amount_unit | 16.35 | - 2026-09-18 收 HK$37.58 創歷史新高 → 11-20 收 HK$16.35 → 12-18 收 HK$18.92。 |
| L308 | `HK$18.92` | amount_unit | 18.92 | - 2026-09-18 收 HK$37.58 創歷史新高 → 11-20 收 HK$16.35 → 12-18 收 HK$18.92。 |
| L309 | `800 億` | amount_yi | 800 | - 市場的三大疑問（媒體與券商綜合）：AI 基建資本開支持續性；800 億儲備訂單的質量；PC 業務受記憶體（DRAM／NAND）成本暴漲與 |
| L309 | `-20.1%` | pct | -20.1 | - 市場的三大疑問（媒體與券商綜合）：AI 基建資本開支持續性；800 億儲備訂單的質量；PC 業務受記憶體（DRAM／NAND）成本暴漲與 |
| L309 | `-22.6%` | pct | -22.6 | - 市場的三大疑問（媒體與券商綜合）：AI 基建資本開支持續性；800 億儲備訂單的質量；PC 業務受記憶體（DRAM／NAND）成本暴漲與 |
| L310 | `147%` | pct | 147 | - **券商目標價仍普遍 29–47 港元**（大摩 30、華泰 38、花旗 40、里昂 43.3、摩通 41、麥格理 46.8），與現價差 |
| L313 | `44.78%` | pct | 44.78 | - 聯想控股系（含一致行動人士）持股 44.78%；沙特 PIF 系（Alat）12.16%（透過 2028 債券）；楊元慶個人實益 792 |
| L313 | `12.16%` | pct | 12.16 | - 聯想控股系（含一致行動人士）持股 44.78%；沙特 PIF 系（Alat）12.16%（透過 2028 債券）；楊元慶個人實益 792 |
| L313 | `44.78%` | pct | 44.78 | - 聯想控股系（含一致行動人士）持股 44.78%；沙特 PIF 系（Alat）12.16%（透過 2028 債券）；楊元慶個人實益 792 |
| L330 | `+170%` | pct | 170 | \| 收入與經調整盈利確有飛躍（半年 +46%／+170%），基建業務利潤率 9.4% 是真的 \| 核心利潤獲現率 0.68 倍、自由現金 |
| L332 | `24.4%` | pct | 24.4 | \| PC 份額 24.4% 創新高、服務業務利潤率 25%，有防守力 \| 存貨 88.6 天、90 天以上應收 +160%、存貨撥備毛增 |
| L333 | `49.7%` | pct | 49.7 | \| 現價已由高位腰斬 49.7%，10.6 倍經調整 PE 不貴 \| 有形淨資產為負 24.9 億；商譽＋商標佔總資產 8.65% \| |
| L334 | `800 億` | amount_yi | 800 | \| 派息連續增長、派息率 32.8% 有空間 \| 800 億訂單儲備非合約；PC 記憶體成本壓力未解 \| |
| L342 | `9.6%` | pct | 9.6 | \| 基建業務單季經營利潤率 \| 9.6%（7–9 月） \| 連續兩季 <6% \| 由「持有觀察」→「減持」 \| |
| L343 | `30%` | pct | 30 | \| 存貨週轉天數 \| 88.6 天 \| >100 天，或存貨再增 30% \| →「減持」 \| |
| L344 | `10%` | pct | 10 | \| 90 天以上應收佔應收總額 \| 7.0% \| >10%，或逾期淨額再增 50% \| →「減持」 \| |
| L344 | `50%` | pct | 50 | \| 90 天以上應收佔應收總額 \| 7.0% \| >10%，或逾期淨額再增 50% \| →「減持」 \| |
| L346 | `10%` | pct | 10 | \| 潛在攤薄（全稀釋股數） \| 22.6% \| 再有 >10% 新增攤薄 \| →「減持」 \| |
| L359 | `36.9 億` | amount_yi | 36.9 | \| 防線（負債與流動性） \| 20 \| 14 \| 有息負債／總資產 7.9%；現金短債比 17.8 倍；核心利息保障 7.9 倍；扣 |
| L360 | `6.85%` | pct | 6.85 | \| 面子（盈利質量） \| 20 \| 11 \| 核心經營利潤率 6.85% 且上升；但獲現率 0.68 倍、自由現金流轉換率 41%、 |
| L361 | `108 億美元` | amount_yi | 108 | \| 格局（成長與護城河） \| 20 \| 16 \| 收入 +45.6%；基建 +137%；AI 收入佔 36%（單季 108 億美元） |
| L361 | `+137%` | pct | 137 | \| 格局（成長與護城河） \| 20 \| 16 \| 收入 +45.6%；基建 +137%；AI 收入佔 36%（單季 108 億美元） |
| L361 | `24.4%` | pct | 24.4 | \| 格局（成長與護城河） \| 20 \| 16 \| 收入 +45.6%；基建 +137%；AI 收入佔 36%（單季 108 億美元） |
| L362 | `44.78%` | pct | 44.78 | \| 風險（治理與一次性） \| 20 \| 12 \| 主席兼 CEO；控股系 44.78%；攤薄 22.6%；2029 債券回購對價待核 |
| L462 | `US$659` | amount_unit | 659 | **待核事項**：2029 可換股債券以 US$659,823 千現金回購本金 US$225,042 千（2.93 倍本金，貼近深度價內轉股 |
| L462 | `US$225` | amount_unit | 225 | **待核事項**：2029 可換股債券以 US$659,823 千現金回購本金 US$225,042 千（2.93 倍本金，貼近深度價內轉股 |
| L468 | `US$200 億` | amount_yi | 200 | \| 熊 \| US$20 億 \| 10 倍 \| US$200 億 \| HK$9.9 \| -48% \| |
| L468 | `-48%` | pct | -48 | \| 熊 \| US$20 億 \| 10 倍 \| US$200 億 \| HK$9.9 \| -48% \| |
| L469 | `US$432 億` | amount_yi | 432 | \| 基準 \| US$36 億 \| 12 倍 \| US$432 億 \| HK$21.4 \| +13% \| |
| L469 | `12 倍` | multiple | 12 | \| 基準 \| US$36 億 \| 12 倍 \| US$432 億 \| HK$21.4 \| +13% \| |
| L470 | `US$700 億` | amount_yi | 700 | \| 牛 \| US$50 億 \| 14 倍 \| US$700 億 \| HK$34.7 \| +83% \| |
| L470 | `+83%` | pct | 83 | \| 牛 \| US$50 億 \| 14 倍 \| US$700 億 \| HK$34.7 \| +83% \| |
| L470 | `14 倍` | multiple | 14 | \| 牛 \| US$50 億 \| 14 倍 \| US$700 億 \| HK$34.7 \| +83% \| |
| L483 | `1.2 倍` | multiple | 1.2 | \| 核心利潤獲現率 \| 經營現金流÷核心利潤；≥1.2 倍為健康 \| |
