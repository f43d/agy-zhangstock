# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/00995/report_v1.md` |
| 對照底稿 | `workspace/00995/verified_metrics.json`, `workspace/00995/report_metrics.json`, `workspace/00995/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 603 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 372 |
| `ROUNDED_MATCH`（報告取整吻合） | 48 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 76 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 107 |
| JSON 自動命中率 | 69.7% (420/603) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L7 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | conclusion: 剝除零毛利建造服務干擾後，主業收費公路毛利率穩居 55.9%–58.4%、統一中國準則核心利潤獲 |
| L25 | `4.20 億` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | \| 橙 \| 利潤與純度（2026 首九個月） \| ¥17.47 億 \| 歸母淨利同比 +18.29%，但含長鑫科 |
| L25 | `14.21 億` | amount_yi | 14.21 | 14.1124 | 0.0976 | `raw_extracted::periods[2026H1].income_statement.profit_before_tax` | \| 橙 \| 利潤與純度（2026 首九個月） \| ¥17.47 億 \| 歸母淨利同比 +18.29%，但含長鑫科 |
| L57 | `-18.46%` | pct | -18.46 | -18.5000 | 0.0400 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.broad_receivables` | \| **2039–2047 年長尾路產** \| **25.89%** \| 阜周、泗許（2025 新併）、寧宣杭、岳 |
| L65 | `-18.46%` | pct | -18.46 | -18.5000 | 0.0400 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.broad_receivables` | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比  |
| L71 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | > [!TLDR] 本章一句話：2026 年首九個月帳面歸母淨利大增 18.29% 至 17.47 億元，好消息是剔除建 |
| L96 | `14.21 億元` | amount_yi | 14.21 | 14.1124 | 0.0976 | `raw_extracted::periods[2026H1].income_statement.profit_before_tax` | - **客觀現象**：2026 年首九個月，公司表觀歸母淨利同比大增 **+18.29%**（第三季單季中國準則同比飆升 |
| L96 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | - **客觀現象**：2026 年首九個月，公司表觀歸母淨利同比大增 **+18.29%**（第三季單季中國準則同比飆升 |
| L96 | `4.1957 億元` | amount_yi | 4.1957 | 4.2946 | 0.0989 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | - **客觀現象**：2026 年首九個月，公司表觀歸母淨利同比大增 **+18.29%**（第三季單季中國準則同比飆升 |
| L97 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | - **會計與商業機理**：公司作為有限合夥人投資的安徽交控招商產業基金，間接持有半導體龍頭**長鑫科技**上市後約 * |
| L98 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | - **正反兩種合理解釋**：正面看，管理層於三季報第 11–12 頁已主動提示應以扣非淨利衡量主業，並未刻意隱瞞，且早 |
| L98 | `18.37 億元` | amount_yi | 18.37 | 18.3896 | 0.0196 | `verified_metrics::periods_verified[2025Q3].scale_yi.core_profit_int_only` | - **正反兩種合理解釋**：正面看，管理層於三季報第 11–12 頁已主動提示應以扣非淨利衡量主業，並未刻意隱瞞，且早 |
| L105 | `2.89 億元` | amount_yi | 2.89 | 2.9046 | 0.0146 | `raw_extracted::periods[2025FY].notes.hkd_cash_rmb_k` | > [!TLDR] 本章一句話：公司沒有製造業存貨與應收地雷（商譽為零、直線法攤銷保守，盲評兩項黃燈解盲後亦確認無關聯掏 |
| L107 | `14.70pp` | pct | 14.7 | 14.7200 | 0.0200 | `report_metrics::earnings_quality.finance_expenses_yoy_pct.2026Q3_9M_interest_exp_yoy_cas` | **先做資產負債表張氏重構：經營資產退潮、投資資產擴張六倍。** 截至 2026 年 9 月底，公司總資產 **318. |
| L114 | `1.11 億` | amount_yi | 1.11 | 1.1230 | 0.0130 | `raw_extracted::periods[2025H1].notes.interest_paid_in_ocf_k` | \| 　其中：貨幣資金（含定期存款） \| 46.45 \| 52.47 \| 42.03 \| **34.79** \ |
| L115 | `41.33 億元` | amount_yi | 41.33 | 41.3113 | 0.0187 | `raw_extracted::periods[2026Q3].notes.asset_disposal_gain_yuan` | \| **投資資產合計（佔總資產比）** \| 9.19（3.34%） \| 16.19（5.32%） \| 53.69 |
| L117 | `8.75 億` | amount_yi | 8.75 | 8.7936 | 0.0436 | `raw_extracted::periods[2026H1].balance_sheet.other_equity_investments` | \| 　其中：FVOCI 股權（主要為深高速 4.8%） \| 0.08 \| 3.40 \| 8.79 \| **8. |
| L117 | `4.8%` | pct | 4.8 | 4.8700 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.net_profit_parent` | \| 　其中：FVOCI 股權（主要為深高速 4.8%） \| 0.08 \| 3.40 \| 8.79 \| **8. |
| L126 | `4.28 億元` | amount_yi | 4.28 | 4.2946 | 0.0146 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | 1. **經營底盤極乾淨，兩項盲評黃燈均非掏空或明股實債**：高速公路屬現金日結業務，2026 年 9 月底存貨僅 ** |
| L126 | `47.99%` | pct | 47.99 | 48.0400 | 0.0500 | `verified_metrics::periods_verified[2026Q3].ratios.true_ibd_ratio_pct` | 1. **經營底盤極乾淨，兩項盲評黃燈均非掏空或明股實債**：高速公路屬現金日結業務，2026 年 9 月底存貨僅 ** |
| L127 | `30.19 億元` | amount_yi | 30.19 | -30.2666 | 0.0766 | `raw_extracted::periods[2025FY].cash_flow.icf` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L127 | `1.42 億元` | amount_yi | 1.42 | 1.3814 | 0.0386 | `raw_extracted::periods[2025H1].income_statement.finance_expenses` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L127 | `11.64 億元` | amount_yi | 11.64 | 11.6118 | 0.0282 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.ocf` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L127 | `8.75 億元` | amount_yi | 8.75 | 8.7936 | 0.0436 | `raw_extracted::periods[2026H1].balance_sheet.other_equity_investments` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L127 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L127 | `4.8%` | pct | 4.8 | 4.8700 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.net_profit_parent` | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億 |
| L128 | `17.69 億元` | amount_yi | 17.69 | 17.6407 | 0.0493 | `verified_metrics::periods_verified[2026Q3].scale_yi.core_profit_full_fin` | 3. **母公司絕非空殼，但單體負債已暴增逾三倍**：按 2025 年報附註 42 穿透（2026 中報與季報未披露母公 |
| L134 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | > [!TLDR] 本章一句話：短期償債沒有問題（非受限現金短債比 3.63 倍、長債佔 57.76%、境內發債利率僅  |
| L142 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | \| 綠 \| 短期償債與利息保障 \| **短債比 3.63 倍｜保障 10.63 倍** \| 非受限現金 33.6 |
| L147 | `2.30 倍` | multiple | 2.3 | 2.2300 | 0.0700 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.net_profit_cash_content_x` | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折 |
| L147 | `0.86 倍` | multiple | 0.86 | 0.7800 | 0.0800 | `verified_metrics::periods_verified[2026Q3].ratios.sales_cash_ratio_x` | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折 |
| L147 | `1.00 倍` | multiple | 1 | 0.9610 | 0.0390 | `report_metrics::earnings_quality.2025FY_tax_reconciliation_yi.excess_over_statutory` | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折 |
| L156 | `24.28 億元` | amount_yi | 24.28 | 24.3677 | 0.0877 | `verified_metrics::periods_verified[2025FY].scale_yi.core_profit_int_only` | > [!TLDR] 本章一句話：收費公路的日常現金造血依然頂級（統一中國準則獲現率連升至 1.52 倍），但過去兩年自由 |
| L168 | `0.94 倍` | multiple | 0.94 | 0.9610 | 0.0210 | `report_metrics::earnings_quality.2025FY_tax_reconciliation_yi.excess_over_statutory` | \| **自由現金流對分紅覆蓋倍數（FCF / 分紅）** \| **0.42 倍** \| **0.94 倍** \| |
| L171 | `1.03 倍` | multiple | 1.03 | 0.9610 | 0.0690 | `report_metrics::earnings_quality.2025FY_tax_reconciliation_yi.excess_over_statutory` | （註：2025 全年若對比實付分紅，FCF 覆蓋為 1.03 倍；近 12 個月若按中國準則不扣利息口徑，FCF 為 2 |
| L171 | `1.83 倍` | multiple | 1.83 | 1.8900 | 0.0600 | `report_metrics::cas_vs_hkfrs_normalization.2025FY.cas_np_cash_content_x` | （註：2025 全年若對比實付分紅，FCF 覆蓋為 1.03 倍；近 12 個月若按中國準則不扣利息口徑，FCF 為 2 |
| L176 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | 1. **剛性 60% 分紅承諾有厚實會計底座**：公司已連續 **29 年**派發現金股息，並於《2025–2027  |
| L177 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | 2. **真正的分水嶺在於「是否對長鑫科技 4.20 億元紙面浮盈派現」**：以最新股價 **14.78 港元**及增發 |
| L190 | `7.64%` | pct | 7.64 | 7.6000 | 0.0400 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | \| 江蘇寧滬高速（00177.HK） \| 11.36 \| 10.99 \| 10.03 \| 1.108 \| 1 |
| L190 | `8.76%` | pct | 8.76 | 8.8100 | 0.0500 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.ocf` | \| 江蘇寧滬高速（00177.HK） \| 11.36 \| 10.99 \| 10.03 \| 1.108 \| 1 |
| L194 | `5.59%` | pct | 5.59 | 5.5600 | 0.0300 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.true_ibd_incl_lease` | \| 越秀交通基建（01052.HK） \| 3.27 \| 8.84 \| 6.12 \| 0.382 \| 7.86 |
| L204 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | 2. **經濟利潤檢驗與企業價值倍數的真相**：按經濟利潤基準（公允市賬率約等於有形淨資產回報率除以股權成本），皖通高速 |
| L214 | `2.89 億元` | amount_yi | 2.89 | 2.9046 | 0.0146 | `raw_extracted::periods[2025FY].notes.hkd_cash_rmb_k` | > [!TLDR] 本章一句話：2026 年下半至年末，皖通高速接連出現五件直接改寫股東回報的重大事件——其中「連續兩年 |
| L219 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | - **影響**：發行價相當於 1.42 倍市賬率，令每股淨資產微幅增厚 **+1.27%**（7.8066 → 7.9 |
| L222 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | ### 事件二：長鑫科技 IPO 浮盈 4.20 億元與分紅基數抉擇 |
| L223 | `4.20 億元` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | - **現象**：公司參股之交控招商產業基金間接持有長鑫科技上市後約 **0.43%** 股權，2026 首九個月貢獻稅 |
| L225 | `18.37 億` | amount_yi | 18.37 | 18.3896 | 0.0196 | `verified_metrics::periods_verified[2025Q3].scale_yi.core_profit_int_only` | - **影響**：直接拉開滾動近 12 個月表觀淨利（21.48 億）與扣非淨利（18.37 億）達 **3.11 億元 |
| L229 | `30.19 億元` | amount_yi | 30.19 | -30.2666 | 0.0766 | `raw_extracted::periods[2025FY].cash_flow.icf` | - **現象**：2026 年初公司斥資 **30.19 億元**買入山東高速 7% 股權（獲 1 席董事，計入聯營權益 |
| L229 | `11.64 億元` | amount_yi | 11.64 | 11.6118 | 0.0282 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.ocf` | - **現象**：2026 年初公司斥資 **30.19 億元**買入山東高速 7% 股權（獲 1 席董事，計入聯營權益 |
| L229 | `4.8%` | pct | 4.8 | 4.8700 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.net_profit_parent` | - **現象**：2026 年初公司斥資 **30.19 億元**買入山東高速 7% 股權（獲 1 席董事，計入聯營權益 |
| L230 | `1.42 億元` | amount_yi | 1.42 | 1.3814 | 0.0386 | `raw_extracted::periods[2025H1].income_statement.finance_expenses` | - **機理**：山東高速 2026 上半年首期分紅 **1.42 億元**（成本息率 4.70% vs 發債 1.51 |
| L230 | `8.75 億元` | amount_yi | 8.75 | 8.7936 | 0.0436 | `raw_extracted::periods[2026H1].balance_sheet.other_equity_investments` | - **機理**：山東高速 2026 上半年首期分紅 **1.42 億元**（成本息率 4.70% vs 發債 1.51 |
| L230 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | - **機理**：山東高速 2026 上半年首期分紅 **1.42 億元**（成本息率 4.70% vs 發債 1.51 |
| L235 | `1.40 億元` | amount_yi | 1.4 | 1.3814 | 0.0186 | `raw_extracted::periods[2025H1].income_statement.finance_expenses` | - **現象**：與交控集團（39%）、宣城交投（10%）按持股比例向控股 51% 附屬寧宣杭公司合計增資 1.40 億 |
| L236 | `34.68 億元` | amount_yi | 34.68 | 34.7364 | 0.0564 | `raw_extracted::periods[2026H1].balance_sheet.long_term_equity_investments` | - **機理**：通告披露寧宣杭截至 2026 年 6 月底總資產 **34.68 億元**、淨資產僅 **0.62 億 |
| L253 | `4.20 億` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | 1. **為何不是「買入」**：雖然公司主業現金造血（獲現率 1.52 倍）與靜態 ROE（15.16%）冠絕同業，但現 |
| L254 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | 2. **為何不是「減持」**：主業並無結構性造假或償債危機（商譽為零、直線法攤銷保守、短債比 3.63 倍、發債利率僅 |
| L264 | `60.0%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | \| **合併資產負債率與類債融資紅線**（2027 全年） \| 負債率 54.18%；永續債餘額 0（額度 15 億 |
| L285 | `4.20 億` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | \| 核心利潤品質 \| 70（惡化） \| **73** \| 剝除 IFRIC 12 後毛利率穩守 55.9%–58 |
| L287 | `2.89 億` | amount_yi | 2.89 | 2.9046 | 0.0146 | `raw_extracted::periods[2025FY].notes.hkd_cash_rmb_k` | \| 營運資金與資產結構 \| 90（極優） \| **82** \| 兩項盲評黃燈（其他應收、少數股東損益）成功排雷， |
| L288 | `1.51%` | pct | 1.51 | 1.5600 | 0.0500 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | \| 槓桿償債與公司治理 \| 62（惡化） \| **64** \| 短債比 3.63 倍、長債佔 57.76% 與發 |
| L296 | `HK$13.34` | amount_unit | 13.34 | 13.3706 | 0.0306 | `report_metrics::concession_capex_fcf.da_ex_ip_yi.2025FY` | \| **中性情景**（合寧暫續＋2027 完工後修復） \| 10.5x \| HK$12.84 \| 1.40x \ |
| L297 | `HK$16.31` | amount_unit | 16.31 | 16.2300 | 0.0800 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.price_by_pb_hkd` | \| **樂觀情景**（改擴建長期核期＋長鑫浮盈兌現） \| 13.0x \| HK$15.90 \| 1.75x \| |
| L316 | `4.8%` | pct | 4.8 | 4.8700 | 0.0700 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.net_profit_parent` | \| FVOCI（按公允價值計入其他綜合收益） \| 股價漲跌繞過利潤表、直接計入股東權益「其他綜合收益」的股權投資（如 |
| L0 | `fig1:2026 年第三季單季通行費同比（%）[2]=-18.46` | pct | -18.46 | -18.5000 | 0.0400 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026H1_vs_2025FY_BS.broad_receivables` | charts_v1.json fig1 (2026 年第三季單季通行費同比（%）) |
| L0 | `fig2:剔除建造核心營收（億元）[3]=25.37` | pct | 25.37 | 25.3300 | 0.0400 | `report_metrics::earnings_quality.effective_tax_rate_pct.2026H1` | charts_v1.json fig2 (剔除建造核心營收（億元）) |
| L0 | `fig2:剔除建造核心營收（億元）[4]=38.05` | pct | 38.05 | 38.0900 | 0.0400 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.parent_inventory_share_pct` | charts_v1.json fig2 (剔除建造核心營收（億元）) |
| L0 | `fig3:扣非歸母淨利（億元）[2]=14.21` | amount_yi | 14.21 | 14.1124 | 0.0976 | `raw_extracted::periods[2026H1].income_statement.profit_before_tax` | charts_v1.json fig3 (扣非歸母淨利（億元）) |
| L0 | `fig3:扣非歸母淨利（億元）[3]=5.1` | amount_yi | 5.1 | 5.1583 | 0.0583 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].scale_yi.net_profit_parent` | charts_v1.json fig3 (扣非歸母淨利（億元）) |
| L0 | `fig3:公允價值變動稅前收益（億元）[2]=4.2` | amount_yi | 4.2 | 4.2946 | 0.0946 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | charts_v1.json fig3 (公允價值變動稅前收益（億元）) |
| L0 | `fig5:資本開支對折舊攤銷（倍）[2]=0.86` | pct | 0.86 | 0.9200 | 0.0600 | `report_metrics::ifric12_ex_construction.yoy_growth.2026H1_vs_2025H1_toll_rev_pct` | charts_v1.json fig5 (資本開支對折舊攤銷（倍）) |
| L0 | `fig5:資本開支對折舊攤銷（倍）[4]=3.28` | pct | 3.28 | 3.2400 | 0.0400 | `report_metrics::parent_and_governance.other_rec_2024_share_of_ta_pct` | charts_v1.json fig5 (資本開支對折舊攤銷（倍）) |
| L0 | `fig7:市賬率（倍）[0]=1.623` | pct | 1.623 | 1.6400 | 0.0170 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.investment_income_share_of_op_pct` | charts_v1.json fig7 (市賬率（倍）) |
| L0 | `fig7:市賬率（倍）[4]=0.695` | pct | 0.695 | 0.7200 | 0.0250 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.other_income_share_of_op_pct` | charts_v1.json fig7 (市賬率（倍）) |
| L0 | `fig7:市賬率（倍）[5]=0.382` | pct | 0.382 | 0.4000 | 0.0180 | `report_metrics::parent_and_governance.other_rec_2026h1_share_of_ta_pct` | charts_v1.json fig7 (市賬率（倍）) |
| L0 | `fig7:股息率（%）[1]=7.64` | pct | 7.64 | 7.6000 | 0.0400 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | charts_v1.json fig7 (股息率（%）) |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L6 | `+47.24%` | pct | 47.24 | 47.2400 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.ah_premium_pct` | EXACT_MATCH |
| L6 | `HK$14.78` | amount_unit | 14.78 | 14.7800 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.price_h_hkd` | EXACT_MATCH |
| L7 | `153.20 億元` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L7 | `1.56%` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | EXACT_MATCH |
| L7 | `18.29%` | pct | 18.29 | 18.2900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L7 | `+3.48%` | pct | 3.48 | 3.4800 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_9M_kf_yoy_pct` | EXACT_MATCH |
| L7 | `-8.50%` | pct | -8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L7 | `86.44%` | pct | 86.44 | 86.4400 | 0.0000 | `report_metrics::bs_structure_and_leverage.debt_jump_2024_to_2026Q3_pct` | EXACT_MATCH |
| L7 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L7 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L7 | `1.62 倍` | multiple | 1.62 | 1.6230 | 0.0030 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L12 | `153.20 億元` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L12 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L13 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L13 | `1.62 倍` | multiple | 1.62 | 1.6230 | 0.0030 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L13 | `12.08 倍` | multiple | 12.08 | 12.0800 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.h_pe_ttm_kf_post_x` | EXACT_MATCH |
| L17 | `318.89 億元` | amount_yi | 318.89 | 318.8930 | 0.0030 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | EXACT_MATCH |
| L17 | `35.63%` | pct | 35.63 | 35.6300 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L19 | `56.74%` | pct | 56.74 | 56.7400 | 0.0000 | `report_metrics::ifric12_ex_construction.2026Q3_9M.ex_construction_gm_pct` | EXACT_MATCH |
| L19 | `32.08%` | pct | 32.08 | 32.0800 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.h_discount_to_a_pct` | EXACT_MATCH |
| L19 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L19 | `+7.6%` | pct | 7.6 | 7.6000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | EXACT_MATCH |
| L19 | `-13.1%` | pct | -13.1 | -13.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.upside_vs_current_pe_pct` | EXACT_MATCH |
| L19 | `-33.8%` | pct | -33.8 | -33.8000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.upside_vs_current_pe_pct` | EXACT_MATCH |
| L19 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.target_yield_pct` | EXACT_MATCH |
| L19 | `5.0%` | pct | 5 | 5.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L19 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L19 | `10.03 倍` | multiple | 10.03 | 10.0300 | 0.0000 | `report_metrics::parent_and_governance.parent_re_to_2025_div_x` | EXACT_MATCH |
| L19 | `1.623 倍` | multiple | 1.623 | 1.6230 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L19 | `11.60 倍` | multiple | 11.6 | 11.6000 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L19 | `10.5 倍` | multiple | 10.5 | 10.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.pe_kf_x` | EXACT_MATCH |
| L24 | `50.61 億` | amount_yi | 50.61 | 50.6051 | 0.0049 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | EXACT_MATCH |
| L24 | `-6.03%` | pct | -6.03 | -6.0300 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_9M_vs_2025Q3_9M_reported_rev_pct` | EXACT_MATCH |
| L24 | `-2.29%` | pct | -2.29 | -2.2900 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_9M_vs_2025Q3_9M_ex_const_rev_pct_disclosed` | EXACT_MATCH |
| L24 | `-8.50%` | pct | -8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L25 | `17.47 億` | amount_yi | 17.47 | 17.4667 | 0.0033 | `verified_metrics::periods_verified[2026Q3].scale_yi.core_profit_int_only` | EXACT_MATCH |
| L25 | `+18.29%` | pct | 18.29 | 18.2900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L25 | `+3.48%` | pct | 3.48 | 3.4800 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_9M_kf_yoy_pct` | EXACT_MATCH |
| L26 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L26 | `1.40 倍` | multiple | 1.4 | 1.4000 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026Q3_9M.hkfrs_proxy_core_cash_realization_x` | EXACT_MATCH |
| L27 | `153.20 億` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L27 | `54.18%` | pct | 54.18 | 54.1800 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L27 | `86.44%` | pct | 86.44 | 86.4400 | 0.0000 | `report_metrics::bs_structure_and_leverage.debt_jump_2024_to_2026Q3_pct` | EXACT_MATCH |
| L27 | `57.76%` | pct | 57.76 | 57.7600 | 0.0000 | `report_metrics::parent_and_governance.debt_maturity_2025_bank_pct.over_5y` | EXACT_MATCH |
| L27 | `3.63 倍` | multiple | 3.63 | 3.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L29 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L29 | `1.62 倍` | multiple | 1.62 | 1.6230 | 0.0030 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L29 | `0.63 倍` | multiple | 0.63 | 0.6310 | 0.0010 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L47 | `62.81%` | pct | 62.81 | 62.8100 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3_intangible_share_of_ta_pct` | EXACT_MATCH |
| L53 | `29.26%` | pct | 29.26 | 29.2600 | 0.0000 | `report_metrics::toll_expiry_cliff.hening_share_pct` | EXACT_MATCH |
| L54 | `1.72%` | pct | 1.72 | 1.7200 | 0.0000 | `report_metrics::toll_expiry_cliff.guodao205_share_pct` | EXACT_MATCH |
| L55 | `28.89%` | pct | 28.89 | 28.8900 | 0.0000 | `report_metrics::toll_expiry_cliff.expiring_2028_2029_share_pct` | EXACT_MATCH |
| L56 | `14.24%` | pct | 14.24 | 14.2400 | 0.0000 | `report_metrics::toll_expiry_cliff.expiring_2032_2033_share_pct` | EXACT_MATCH |
| L57 | `25.89%` | pct | 25.89 | 25.8900 | 0.0000 | `report_metrics::toll_expiry_cliff.long_tail_2039_2047_share_pct` | EXACT_MATCH |
| L64 | `59.87%` | pct | 59.87 | 59.8700 | 0.0000 | `report_metrics::toll_expiry_cliff.cumulative_expiring_by_2029_share_pct` | EXACT_MATCH |
| L64 | `25.89%` | pct | 25.89 | 25.8900 | 0.0000 | `report_metrics::toll_expiry_cliff.long_tail_2039_2047_share_pct` | EXACT_MATCH |
| L65 | `1.38 億元` | amount_yi | 1.38 | 1.3814 | 0.0014 | `raw_extracted::periods[2025H1].income_statement.finance_expenses`（原表×1000→億） | EXACT_MATCH |
| L65 | `8.50%` | pct | 8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L65 | `-2.43%` | pct | -2.43 | -2.4300 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_9M_vs_2025Q3_9M_toll_rev_pct` | EXACT_MATCH |
| L65 | `-8.50%` | pct | -8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L65 | `11.21%` | pct | 11.21 | 11.2100 | 0.0000 | `report_metrics::toll_expiry_cliff.holiday_oct2026_share_of_q3_toll_pct` | EXACT_MATCH |
| L71 | `17.47 億元` | amount_yi | 17.47 | 17.4667 | 0.0033 | `verified_metrics::periods_verified[2026Q3].scale_yi.core_profit_int_only` | EXACT_MATCH |
| L71 | `3.01 億元` | amount_yi | 3.01 | 3.0000 | 0.0100 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L71 | `18.29%` | pct | 18.29 | 18.2900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L71 | `56.74%` | pct | 56.74 | 56.7400 | 0.0000 | `report_metrics::ifric12_ex_construction.2026Q3_9M.ex_construction_gm_pct` | EXACT_MATCH |
| L71 | `3.48%` | pct | 3.48 | 3.4800 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_9M_kf_yoy_pct` | EXACT_MATCH |
| L73 | `31.34 億元` | amount_yi | 31.34 | 31.3352 | 0.0048 | `raw_extracted::periods[2024FY].notes.construction_service_revenue_k`（原表×1000→億） | EXACT_MATCH |
| L73 | `15.45 億元` | amount_yi | 15.45 | 15.4508 | 0.0008 | `raw_extracted::periods[2025FY].notes.construction_service_revenue_k`（原表×1000→億） | EXACT_MATCH |
| L73 | `6.90 億元` | amount_yi | 6.9 | 6.8980 | 0.0020 | `raw_extracted::periods[2026H1].notes.construction_service_revenue_k`（原表×1000→億） | EXACT_MATCH |
| L73 | `40.71%` | pct | 40.71 | 40.7100 | 0.0000 | `report_metrics::ifric12_ex_construction.2024FY.construction_share_pct` | EXACT_MATCH |
| L73 | `22.99%` | pct | 22.99 | 22.9900 | 0.0000 | `report_metrics::ifric12_ex_construction.2025FY.construction_share_pct` | EXACT_MATCH |
| L73 | `21.38%` | pct | 21.38 | 21.3800 | 0.0000 | `report_metrics::ifric12_ex_construction.2026H1.construction_share_pct` | EXACT_MATCH |
| L73 | `+13.41%` | pct | 13.41 | 13.4100 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2025FY_vs_2024FY_ex_const_rev_pct` | EXACT_MATCH |
| L73 | `+13.36%` | pct | 13.36 | 13.3600 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2025FY_vs_2024FY_toll_rev_pct` | EXACT_MATCH |
| L73 | `+0.74%` | pct | 0.74 | 0.7400 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026H1_vs_2025H1_ex_const_rev_pct` | EXACT_MATCH |
| L73 | `-2.29%` | pct | -2.29 | -2.2900 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_9M_vs_2025Q3_9M_ex_const_rev_pct_disclosed` | EXACT_MATCH |
| L73 | `55.92%` | pct | 55.92 | 55.9200 | 0.0000 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | EXACT_MATCH |
| L73 | `60.09%` | pct | 60.09 | 60.0900 | 0.0000 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | EXACT_MATCH |
| L73 | `58.38%` | pct | 58.38 | 58.3800 | 0.0000 | `report_metrics::ifric12_ex_construction.2026Q3_standalone.ex_construction_gm_pct` | EXACT_MATCH |
| L83 | `60.09%` | pct | 60.09 | 60.0900 | 0.0000 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | EXACT_MATCH |
| L83 | `56.90%` | pct | 56.9 | 56.9000 | 0.0000 | `report_metrics::ifric12_ex_construction.2025FY.ex_construction_gm_pct` | EXACT_MATCH |
| L83 | `57.04%` | pct | 57.04 | 57.0400 | 0.0000 | `report_metrics::ifric12_ex_construction.2025Q3_9M_implied.ex_construction_gm_pct` | EXACT_MATCH |
| L83 | `55.92%` | pct | 55.92 | 55.9200 | 0.0000 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | EXACT_MATCH |
| L83 | `56.74%` | pct | 56.74 | 56.7400 | 0.0000 | `report_metrics::ifric12_ex_construction.2026Q3_9M.ex_construction_gm_pct` | EXACT_MATCH |
| L89 | `87.45%` | pct | 87.45 | 87.4500 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L89 | `83.91%` | pct | 83.91 | 83.9100 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L89 | `95.11%` | pct | 95.11 | 95.1100 | 0.0000 | `verified_metrics::periods_verified[2025Q3].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L89 | `77.36%` | pct | 77.36 | 77.3600 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L89 | `73.83%` | pct | 73.83 | 73.8300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L89 | `69.84%` | pct | 69.84 | 69.8400 | 0.0000 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L96 | `7.40 億元` | amount_yi | 7.4 | 7.3925 | 0.0075 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.net_profit_parent` | EXACT_MATCH |
| L96 | `+18.29%` | pct | 18.29 | 18.2900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L96 | `+43.21%` | pct | 43.21 | 43.2100 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_sa_reported_yoy_cas_pct` | EXACT_MATCH |
| L96 | `-5.02%` | pct | -5.02 | -5.0200 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.core_profit_int_only` | EXACT_MATCH |
| L96 | `-14.26%` | pct | -14.26 | -14.2600 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.core_profit_int_only` | EXACT_MATCH |
| L96 | `87.45%` | pct | 87.45 | 87.4500 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L96 | `73.83%` | pct | 73.83 | 73.8300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L96 | `67.95%` | pct | 67.95 | 67.9500 | 0.0000 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.core_profit_share_of_op_pct` | EXACT_MATCH |
| L96 | `+3.48%` | pct | 3.48 | 3.4800 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_9M_kf_yoy_pct` | EXACT_MATCH |
| L96 | `+0.52%` | pct | 0.52 | 0.5200 | 0.0000 | `verified_metrics::ttm_verified[2026Q3_TTM].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L96 | `-1.41%` | pct | -1.41 | -1.4100 | 0.0000 | `report_metrics::earnings_quality.ex_fvtpl_np_25tax_proxy_yi.yoy_pct` | EXACT_MATCH |
| L97 | `3.01 億元` | amount_yi | 3.01 | 3.0000 | 0.0100 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L97 | `11.10 億元` | amount_yi | 11.1 | 11.1017 | 0.0017 | `raw_extracted::periods[2025FY].notes.concession_amort_year_k`（原表×1000→億） | EXACT_MATCH |
| L97 | `1.13 億元` | amount_yi | 1.13 | 1.1230 | 0.0070 | `raw_extracted::periods[2025H1].notes.interest_paid_in_ocf_k`（原表×1000→億） | EXACT_MATCH |
| L97 | `0.43%` | pct | 0.43 | 0.4400 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L97 | `17.54%` | pct | 17.54 | 17.5400 | 0.0000 | `report_metrics::earnings_quality.fvtpl_share_of_pbt_pct.2026Q3_9M` | EXACT_MATCH |
| L97 | `30.67%` | pct | 30.67 | 30.6700 | 0.0000 | `report_metrics::earnings_quality.fvtpl_share_of_pbt_pct.2026Q3_sa` | EXACT_MATCH |
| L97 | `68.66%` | pct | 68.66 | 68.6600 | 0.0000 | `report_metrics::earnings_quality.investment_income_2026q3_breakdown_yi.fvtpl_share_of_total_inv_inc_pct` | EXACT_MATCH |
| L97 | `+27.93%` | pct | 27.93 | 27.9300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.net_margin_parent_pct` | EXACT_MATCH |
| L97 | `+70.92%` | pct | 70.92 | 70.9200 | 0.0000 | `report_metrics::earnings_quality.finance_expenses_yoy_pct.2025FY_vs_2024FY_hkfrs` | EXACT_MATCH |
| L97 | `+45.45%` | pct | 45.45 | 45.4500 | 0.0000 | `report_metrics::earnings_quality.finance_expenses_yoy_pct.2026Q3_9M_vs_2025Q3_9M_cas` | EXACT_MATCH |
| L97 | `28.68%` | pct | 28.68 | 28.6800 | 0.0000 | `report_metrics::earnings_quality.effective_tax_rate_pct.2025FY` | EXACT_MATCH |
| L97 | `24.62%` | pct | 24.62 | 24.6200 | 0.0000 | `report_metrics::earnings_quality.effective_tax_rate_pct.2026Q3` | EXACT_MATCH |
| L98 | `21.48 億元` | amount_yi | 21.48 | 21.4765 | 0.0035 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.net_profit_parent` | EXACT_MATCH |
| L98 | `3.11 億元` | amount_yi | 3.11 | -3.1166 | 0.0066 | `raw_extracted::periods[2026Q3].notes.credit_impairment_yuan`（原表×1000→億） | EXACT_MATCH |
| L98 | `0.53%` | pct | 0.53 | 0.5300 | 0.0000 | `verified_metrics::periods_verified[2025Q3].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L105 | `3.34%` | pct | 3.34 | 3.3400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.investment_share_pct` | EXACT_MATCH |
| L105 | `18.04%` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L107 | `318.89 億元` | amount_yi | 318.89 | 318.8930 | 0.0030 | `verified_metrics::periods_verified[2026Q3].scale_yi.total_assets` | EXACT_MATCH |
| L107 | `261.37 億元` | amount_yi | 261.37 | 261.3719 | 0.0019 | `verified_metrics::periods_verified[2026Q3].scale_yi.operating_assets_broad` | EXACT_MATCH |
| L107 | `9.19 億元` | amount_yi | 9.19 | 9.1914 | 0.0014 | `verified_metrics::periods_verified[2024FY].scale_yi.investment_assets` | EXACT_MATCH |
| L107 | `57.52 億元` | amount_yi | 57.52 | 57.5212 | 0.0012 | `verified_metrics::periods_verified[2026Q3].scale_yi.investment_assets` | EXACT_MATCH |
| L107 | `96.66%` | pct | 96.66 | 96.6600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.operating_share_pct` | EXACT_MATCH |
| L107 | `81.96%` | pct | 81.96 | 81.9600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.operating_share_pct` | EXACT_MATCH |
| L107 | `3.34%` | pct | 3.34 | -3.3400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L107 | `18.04%` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L112 | `96.66%` | pct | 96.66 | 96.6600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.operating_share_pct` | EXACT_MATCH |
| L112 | `94.68%` | pct | 94.68 | 94.6800 | 0.0000 | `report_metrics::bs_structure_and_leverage.2025FY.operating_share_pct` | EXACT_MATCH |
| L112 | `83.31%` | pct | 83.31 | 83.3100 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026H1.operating_share_pct` | EXACT_MATCH |
| L112 | `81.96%` | pct | 81.96 | 81.9600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.operating_share_pct` | EXACT_MATCH |
| L113 | `62.81%` | pct | 62.81 | 62.8100 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3_intangible_share_of_ta_pct` | EXACT_MATCH |
| L114 | `24.87 億` | amount_yi | 24.87 | 24.8664 | 0.0036 | `raw_extracted::periods[2024FY].balance_sheet.restricted_cash`（原表×1000→億） | EXACT_MATCH |
| L115 | `3.34%` | pct | 3.34 | 3.3400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.investment_share_pct` | EXACT_MATCH |
| L115 | `5.32%` | pct | 5.32 | 5.3200 | 0.0000 | `report_metrics::bs_structure_and_leverage.2025FY.investment_share_pct` | EXACT_MATCH |
| L115 | `16.69%` | pct | 16.69 | 16.6900 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026H1.investment_share_pct` | EXACT_MATCH |
| L115 | `18.04%` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L116 | `7%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.target_yield_pct` | EXACT_MATCH |
| L119 | `+86.44%` | pct | 86.44 | 86.4400 | 0.0000 | `report_metrics::bs_structure_and_leverage.debt_jump_2024_to_2026Q3_pct` | EXACT_MATCH |
| L126 | `0.04 億元` | amount_yi | 0.04 | 0.0383 | 0.0017 | `verified_metrics::periods_verified[2026Q3].scale_yi.inventory` | EXACT_MATCH |
| L126 | `0.00 億元` | amount_yi | 0 | 0.0000 | 0.0000 | `verified_metrics::periods_verified[2025H1].scale_yi.investment_assets` | EXACT_MATCH |
| L126 | `2.14 億元` | amount_yi | 2.14 | -2.1482 | 0.0082 | `raw_extracted::periods[2025Q3].notes.asset_disposal_gain_yuan`（原表×1000→億） | EXACT_MATCH |
| L126 | `1.09 億元` | amount_yi | 1.09 | 1.0851 | 0.0049 | `raw_extracted::periods[2025H1].notes.ppe_depreciation_period_k`（原表×1000→億） | EXACT_MATCH |
| L126 | `44.54%` | pct | 44.54 | 44.5400 | 0.0000 | `report_metrics::concession_capex_fcf.2025FY_concession_acc_amort_pct` | EXACT_MATCH |
| L126 | `3.24%` | pct | 3.24 | 3.2400 | 0.0000 | `report_metrics::parent_and_governance.other_rec_2024_share_of_ta_pct` | EXACT_MATCH |
| L126 | `0.41%` | pct | 0.41 | 0.4100 | 0.0000 | `report_metrics::earnings_quality.fvtpl_share_of_pbt_pct.2025FY` | EXACT_MATCH |
| L126 | `-0.91%` | pct | -0.91 | -0.9100 | 0.0000 | `report_metrics::parent_and_governance.nci_2025fy_profit_share_pct` | EXACT_MATCH |
| L126 | `9.85%` | pct | 9.85 | 9.8500 | 0.0000 | `report_metrics::parent_and_governance.nci_2025fy_equity_share_pct` | EXACT_MATCH |
| L127 | `7%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.target_yield_pct` | EXACT_MATCH |
| L127 | `4.70%` | pct | 4.7 | 4.7000 | 0.0000 | `report_metrics::parent_and_governance.shandong_exp_h1_div_on_cost_pct` | EXACT_MATCH |
| L127 | `-24.83%` | pct | -24.83 | -24.8300 | 0.0000 | `report_metrics::parent_and_governance.shenzhen_exp_oci_loss_pct` | EXACT_MATCH |
| L128 | `14.97 億元` | amount_yi | 14.97 | 14.9716 | 0.0016 | `raw_extracted::periods[2025FY].parent_income_statement.net_profit`（原表×1000→億） | EXACT_MATCH |
| L128 | `85.30%` | pct | 85.3 | 85.3000 | 0.0000 | `verified_metrics::periods_verified[2025FY].parent_vs_consolidated.parent_cash_share_pct` | EXACT_MATCH |
| L128 | `+308.57%` | pct | 308.57 | 308.5700 | 0.0000 | `report_metrics::parent_and_governance.parent_ibd_yoy_pct` | EXACT_MATCH |
| L128 | `16.10%` | pct | 16.1 | 16.1000 | 0.0000 | `report_metrics::parent_and_governance.parent_2024_debt_to_asset_pct` | EXACT_MATCH |
| L128 | `39.22%` | pct | 39.22 | 39.2200 | 0.0000 | `report_metrics::parent_and_governance.parent_2025_debt_to_asset_pct` | EXACT_MATCH |
| L128 | `1.33 倍` | multiple | 1.33 | 1.3300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L128 | `10.03 倍` | multiple | 10.03 | 10.0300 | 0.0000 | `report_metrics::parent_and_governance.parent_re_to_2025_div_x` | EXACT_MATCH |
| L134 | `153.20 億元` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L134 | `57.76%` | pct | 57.76 | 57.7600 | 0.0000 | `report_metrics::parent_and_governance.debt_maturity_2025_bank_pct.over_5y` | EXACT_MATCH |
| L134 | `86.44%` | pct | 86.44 | 86.4400 | 0.0000 | `report_metrics::bs_structure_and_leverage.debt_jump_2024_to_2026Q3_pct` | EXACT_MATCH |
| L134 | `3.63 倍` | multiple | 3.63 | 3.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L141 | `54.18%` | pct | 54.18 | 54.1800 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L141 | `34.89%` | pct | 34.89 | 34.8900 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L141 | `56.85%` | pct | 56.85 | 56.8500 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L142 | `33.68 億` | amount_yi | 33.68 | 33.6804 | 0.0004 | `verified_metrics::periods_verified[2026Q3].scale_yi.unrestricted_cash` | EXACT_MATCH |
| L142 | `9.27 億` | amount_yi | 9.27 | 9.2665 | 0.0035 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_st_ibd` | EXACT_MATCH |
| L142 | `57.76%` | pct | 57.76 | 57.7600 | 0.0000 | `report_metrics::parent_and_governance.debt_maturity_2025_bank_pct.over_5y` | EXACT_MATCH |
| L142 | `3.63 倍` | multiple | 3.63 | 3.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L142 | `10.63 倍` | multiple | 10.63 | 10.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.interest_coverage_ebit_x` | EXACT_MATCH |
| L146 | `82.18 億元` | amount_yi | 82.18 | 82.1750 | 0.0050 | `verified_metrics::periods_verified[2024FY].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L146 | `145.57 億元` | amount_yi | 145.57 | 145.5670 | 0.0030 | `verified_metrics::periods_verified[2025FY].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L146 | `153.20 億元` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L146 | `29.84%` | pct | 29.84 | 29.8400 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L146 | `48.04%` | pct | 48.04 | 48.0400 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L147 | `2.22 億元` | amount_yi | 2.22 | 2.2216 | 0.0016 | `raw_extracted::periods[2026H1].income_statement.investment_income`（原表×1000→億） | EXACT_MATCH |
| L147 | `1.65 倍` | multiple | 1.65 | 1.6400 | 0.0100 | `verified_metrics::periods_verified[2024FY].parent_vs_consolidated.cons_to_parent_assets_x` | EXACT_MATCH |
| L156 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L158 | `2.58 億元` | amount_yi | 2.58 | 2.5825 | 0.0025 | `raw_extracted::periods[2025FY].notes.interest_paid_in_ocf_k`（原表×1000→億） | EXACT_MATCH |
| L158 | `1.85 億元` | amount_yi | 1.85 | 1.8481 | 0.0019 | `raw_extracted::periods[2026H1].notes.interest_paid_in_ocf_k`（原表×1000→億） | EXACT_MATCH |
| L158 | `1.40 倍` | multiple | 1.4 | 1.4000 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026Q3_9M.hkfrs_proxy_core_cash_realization_x` | EXACT_MATCH |
| L168 | `1.53 倍` | multiple | 1.53 | 1.5300 | 0.0000 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L171 | `20.59 億元` | amount_yi | 20.59 | 20.5930 | 0.0030 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.free_cash_flow` | EXACT_MATCH |
| L176 | `10.03 倍` | multiple | 10.03 | 10.0300 | 0.0000 | `report_metrics::parent_and_governance.parent_re_to_2025_div_x` | EXACT_MATCH |
| L177 | `17.62 億股` | shares_yi | 17.62 | 17.6168 | 0.0032 | `report_metrics::placement_and_valuation.placement_20261217.shares_post`（股→億股） | EXACT_MATCH |
| L177 | `4.96%` | pct | 4.96 | 4.9600 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_kf_post_60pct` | EXACT_MATCH |
| L177 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L177 | `5.81%` | pct | 5.81 | 5.8100 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_rep_post_60pct` | EXACT_MATCH |
| L183 | `15.16%` | pct | 15.16 | 15.1600 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L183 | `41.93%` | pct | 41.93 | 41.9300 | 0.0000 | `verified_metrics::market_valuation.target_quote.operating_margin_pct` | EXACT_MATCH |
| L183 | `157.21%` | pct | 157.21 | 157.2100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.target_vs_median_pct` | EXACT_MATCH |
| L183 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L183 | `+7.6%` | pct | 7.6 | 7.6000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | EXACT_MATCH |
| L183 | `-13.1%` | pct | -13.1 | -13.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.upside_vs_current_pe_pct` | EXACT_MATCH |
| L183 | `-33.8%` | pct | -33.8 | -33.8000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.upside_vs_current_pe_pct` | EXACT_MATCH |
| L183 | `1.623 倍` | multiple | 1.623 | 1.6230 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L189 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L189 | `15.16%` | pct | 15.16 | 15.1600 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L189 | `+13.96%` | pct | 13.96 | 13.9600 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L191 | `7.13%` | pct | 7.13 | 7.1300 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L192 | `-3.34%` | pct | -3.34 | -3.3400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L193 | `7.27%` | pct | 7.27 | 7.2700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L195 | `7.13%` | pct | 7.13 | 7.1300 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L195 | `7.27%` | pct | 7.27 | 7.2700 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L195 | `-3.34%` | pct | -3.34 | -3.3400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L203 | `+47.24%` | pct | 47.24 | 47.2400 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.ah_premium_pct` | EXACT_MATCH |
| L203 | `32.08%` | pct | 32.08 | 32.0800 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.h_discount_to_a_pct` | EXACT_MATCH |
| L203 | `1.56%` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | EXACT_MATCH |
| L203 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L203 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L203 | `4.96%` | pct | 4.96 | 4.9600 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_kf_post_60pct` | EXACT_MATCH |
| L204 | `15.16%` | pct | 15.16 | 15.1600 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L204 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L204 | `1.623 倍` | multiple | 1.623 | 1.6230 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L204 | `1.59 倍` | multiple | 1.59 | 1.5900 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2024FY.cas_np_cash_content_x` | EXACT_MATCH |
| L204 | `9.05 倍` | multiple | 9.05 | 9.0500 | 0.0000 | `verified_metrics::market_valuation.target_quote.ev_ebitda` | EXACT_MATCH |
| L205 | `17.62 億股` | shares_yi | 17.62 | 17.6168 | 0.0032 | `report_metrics::placement_and_valuation.placement_20261217.shares_post`（股→億股） | EXACT_MATCH |
| L206 | `7.0%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.target_yield_pct` | EXACT_MATCH |
| L206 | `-33.8%` | pct | -33.8 | -33.8000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.upside_vs_current_pe_pct` | EXACT_MATCH |
| L206 | `8.0 倍` | multiple | 8 | 8.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.pe_kf_x` | EXACT_MATCH |
| L206 | `1.1 倍` | multiple | 1.1 | 1.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.pb_x` | EXACT_MATCH |
| L207 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.target_yield_pct` | EXACT_MATCH |
| L207 | `-13.1%` | pct | -13.1 | -13.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.upside_vs_current_pe_pct` | EXACT_MATCH |
| L207 | `10.5 倍` | multiple | 10.5 | 10.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.pe_kf_x` | EXACT_MATCH |
| L207 | `1.4 倍` | multiple | 1.4 | 1.4000 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026Q3_9M.hkfrs_proxy_core_cash_realization_x` | EXACT_MATCH |
| L208 | `4.5%` | pct | 4.5 | 4.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.target_yield_pct` | EXACT_MATCH |
| L208 | `+7.6%` | pct | 7.6 | 7.6000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | EXACT_MATCH |
| L208 | `13.0 倍` | multiple | 13 | 13.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.pe_kf_x` | EXACT_MATCH |
| L208 | `1.75 倍` | multiple | 1.75 | 1.7500 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.pb_x` | EXACT_MATCH |
| L217 | `6.92 億港元` | amount_yi | 6.92 | 6.9174 | 0.0026 | `report_metrics::placement_and_valuation.placement_20261217.proceeds_hkd_m`（百萬→億） | EXACT_MATCH |
| L217 | `5.90 億元` | amount_yi | 5.9 | 5.8963 | 0.0037 | `report_metrics::placement_and_valuation.placement_20261217.proceeds_rmb_m`（百萬→億） | EXACT_MATCH |
| L217 | `-5.00%` | pct | -5 | -5.0000 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.discount_2025_placement_pct` | EXACT_MATCH |
| L217 | `-14.05%` | pct | -14.05 | -14.0500 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.discount_vs_signing_pct` | EXACT_MATCH |
| L217 | `-11.84%` | pct | -11.84 | -11.8400 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.discount_vs_current_pct` | EXACT_MATCH |
| L218 | `+9.78%` | pct | 9.78 | 9.7800 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.h_share_expansion_pct` | EXACT_MATCH |
| L218 | `+3.11%` | pct | 3.11 | 3.1100 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.total_share_expansion_pct` | EXACT_MATCH |
| L218 | `3.01%` | pct | 3.01 | 3.0100 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.dilution_pct_of_enlarged_total` | EXACT_MATCH |
| L218 | `35.63%` | pct | 35.63 | 35.6300 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L219 | `+1.27%` | pct | 1.27 | 1.2700 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.bvps_accretion_pct` | EXACT_MATCH |
| L219 | `-3.01%` | pct | -3.01 | -3.0100 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.eps_dilution_pct` | EXACT_MATCH |
| L219 | `13.43%` | pct | 13.43 | 13.4300 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.covers_2027e_capex_pct` | EXACT_MATCH |
| L219 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L219 | `1.42 倍` | multiple | 1.42 | 1.4200 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.implied_pb_vs_q3_pre_x` | EXACT_MATCH |
| L223 | `3.01 億元` | amount_yi | 3.01 | 3.0000 | 0.0100 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L223 | `0.43%` | pct | 0.43 | 0.4400 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L223 | `17.54%` | pct | 17.54 | 17.5400 | 0.0000 | `report_metrics::earnings_quality.fvtpl_share_of_pbt_pct.2026Q3_9M` | EXACT_MATCH |
| L225 | `21.48 億` | amount_yi | 21.48 | 21.4765 | 0.0035 | `verified_metrics::ttm_verified[2026Q3_TTM].scale_yi.net_profit_parent` | EXACT_MATCH |
| L225 | `3.11 億元` | amount_yi | 3.11 | -3.1166 | 0.0066 | `raw_extracted::periods[2026Q3].notes.credit_impairment_yuan`（原表×1000→億） | EXACT_MATCH |
| L225 | `4.96%` | pct | 4.96 | 4.9600 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_kf_post_60pct` | EXACT_MATCH |
| L225 | `5.81%` | pct | 5.81 | 5.8100 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_rep_post_60pct` | EXACT_MATCH |
| L229 | `7%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.target_yield_pct` | EXACT_MATCH |
| L230 | `4.70%` | pct | 4.7 | 4.7000 | 0.0000 | `report_metrics::parent_and_governance.shandong_exp_h1_div_on_cost_pct` | EXACT_MATCH |
| L230 | `-24.83%` | pct | -24.83 | -24.8300 | 0.0000 | `report_metrics::parent_and_governance.shenzhen_exp_oci_loss_pct` | EXACT_MATCH |
| L231 | `18.04%` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L236 | `0.62 億元` | amount_yi | 0.62 | 0.6198 | 0.0002 | `raw_extracted::periods[2026H1].balance_sheet.provisions_current`（原表×1000→億） | EXACT_MATCH |
| L236 | `1.24%` | pct | 1.24 | 1.2400 | 0.0000 | `report_metrics::parent_and_governance.ningxuanhang_2025_net_margin_pct` | EXACT_MATCH |
| L237 | `2.05%` | pct | 2.05 | 2.0500 | 0.0000 | `report_metrics::parent_and_governance.nxh_injection_71_4m_share_of_q3_cash_pct` | EXACT_MATCH |
| L237 | `0.54%` | pct | 0.54 | 0.5400 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026H1_vs_2025H1.core_profit_int_only` | EXACT_MATCH |
| L240 | `60 億元` | amount_yi | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L241 | `60 億元` | amount_yi | 60 | 60.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pe_ttm.target_percentile` | EXACT_MATCH |
| L241 | `3.19 億元` | amount_yi | 3.19 | 3.1861 | 0.0039 | `raw_extracted::periods[2026H1].notes.finance_company_deposit_sweep_aug2026_k`（原表×1000→億） | EXACT_MATCH |
| L241 | `9.35 億元` | amount_yi | 9.35 | 9.3502 | 0.0002 | `raw_extracted::periods[2025FY].notes.related_party_procurement_k`（原表×1000→億） | EXACT_MATCH |
| L241 | `7.58%` | pct | 7.58 | 7.5800 | 0.0000 | `report_metrics::parent_and_governance.finance_co_sweep_318_6m_share_of_h1_cash_pct` | EXACT_MATCH |
| L241 | `41.91%` | pct | 41.91 | 41.9100 | 0.0000 | `report_metrics::parent_and_governance.related_party_procure_2025_share_of_ex_const_cost_pct` | EXACT_MATCH |
| L241 | `1.72 倍` | multiple | 1.72 | 1.7200 | 0.0000 | `report_metrics::parent_and_governance.finance_co_cap_60yi_vs_q3_cash_x` | EXACT_MATCH |
| L243 | `7.58%` | pct | 7.58 | 7.5800 | 0.0000 | `report_metrics::parent_and_governance.finance_co_sweep_318_6m_share_of_h1_cash_pct` | EXACT_MATCH |
| L250 | `1.62 倍` | multiple | 1.62 | 1.6230 | 0.0030 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L253 | `15.16%` | pct | 15.16 | 15.1600 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L253 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L253 | `-8.50%` | pct | -8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L253 | `-13.1%` | pct | -13.1 | -13.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.upside_vs_current_pe_pct` | EXACT_MATCH |
| L253 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L253 | `1.623 倍` | multiple | 1.623 | 1.6230 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L253 | `11.60 倍` | multiple | 11.6 | 11.6000 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L254 | `1.56%` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | EXACT_MATCH |
| L254 | `32.08%` | pct | 32.08 | 32.0800 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.h_discount_to_a_pct` | EXACT_MATCH |
| L254 | `3.63 倍` | multiple | 3.63 | 3.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L261 | `5.24%` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L261 | `4.96%` | pct | 4.96 | 4.9600 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.yield_at_14_78_kf_post_60pct` | EXACT_MATCH |
| L261 | `5.0%` | pct | 5 | 5.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L261 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.target_yield_pct` | EXACT_MATCH |
| L261 | `5.0%` | pct | 5 | 5.0000 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L261 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.target_yield_pct` | EXACT_MATCH |
| L262 | `29.26%` | pct | 29.26 | 29.2600 | 0.0000 | `report_metrics::toll_expiry_cliff.hening_share_pct` | EXACT_MATCH |
| L263 | `+3.48%` | pct | 3.48 | 3.4800 | 0.0000 | `report_metrics::earnings_quality.non_recurring_and_kf_yi.2026Q3_9M_kf_yoy_pct` | EXACT_MATCH |
| L264 | `54.18%` | pct | 54.18 | 54.1800 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L265 | `-14.05%` | pct | -14.05 | -14.0500 | 0.0000 | `report_metrics::placement_and_valuation.placement_20261217.discount_vs_signing_pct` | EXACT_MATCH |
| L265 | `7.58%` | pct | 7.58 | 7.5800 | 0.0000 | `report_metrics::parent_and_governance.finance_co_sweep_318_6m_share_of_h1_cash_pct` | EXACT_MATCH |
| L274 | `100%` | pct | 100 | -100.0000 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2025H1_vs_2024FY_BS.broad_receivables` | EXACT_MATCH |
| L278 | `41.91%` | pct | 41.91 | 41.9100 | 0.0000 | `report_metrics::parent_and_governance.related_party_procure_2025_share_of_ex_const_cost_pct` | EXACT_MATCH |
| L285 | `-8.50%` | pct | -8.5 | -8.5000 | 0.0000 | `report_metrics::ifric12_ex_construction.yoy_growth.2026Q3_sa_toll_rev_pct_disclosed` | EXACT_MATCH |
| L286 | `1.52 倍` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L286 | `1.40 倍` | multiple | 1.4 | 1.4000 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026Q3_9M.hkfrs_proxy_core_cash_realization_x` | EXACT_MATCH |
| L287 | `18.04%` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L288 | `57.76%` | pct | 57.76 | 57.7600 | 0.0000 | `report_metrics::parent_and_governance.debt_maturity_2025_bank_pct.over_5y` | EXACT_MATCH |
| L288 | `+86.44%` | pct | 86.44 | 86.4400 | 0.0000 | `report_metrics::bs_structure_and_leverage.debt_jump_2024_to_2026Q3_pct` | EXACT_MATCH |
| L288 | `3.63 倍` | multiple | 3.63 | 3.6300 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.unrestricted_cash_to_st_debt_x` | EXACT_MATCH |
| L295 | `7.0%` | pct | 7 | 7.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.target_yield_pct` | EXACT_MATCH |
| L295 | `-33.8%` | pct | -33.8 | -33.8000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.upside_vs_current_pe_pct` | EXACT_MATCH |
| L295 | `8.0x` | multiple | 8 | 8.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.pe_kf_x` | EXACT_MATCH |
| L295 | `1.10x` | multiple | 1.1 | 1.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.pb_x` | EXACT_MATCH |
| L295 | `HK$9.78` | amount_unit | 9.78 | 9.7800 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.price_by_pe_hkd` | EXACT_MATCH |
| L295 | `HK$10.20` | amount_unit | 10.2 | 10.2000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bear.price_by_pb_hkd` | EXACT_MATCH |
| L296 | `5.5%` | pct | 5.5 | 5.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.target_yield_pct` | EXACT_MATCH |
| L296 | `-13.1%` | pct | -13.1 | -13.1000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.upside_vs_current_pe_pct` | EXACT_MATCH |
| L296 | `10.5x` | multiple | 10.5 | 10.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.pe_kf_x` | EXACT_MATCH |
| L296 | `1.40x` | multiple | 1.4 | 1.4000 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026Q3_9M.hkfrs_proxy_core_cash_realization_x` | EXACT_MATCH |
| L296 | `HK$12.84` | amount_unit | 12.84 | 12.8400 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.price_by_pe_hkd` | EXACT_MATCH |
| L296 | `HK$12.99` | amount_unit | 12.99 | 12.9900 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.base.price_by_pb_hkd` | EXACT_MATCH |
| L297 | `4.5%` | pct | 4.5 | 4.5000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.target_yield_pct` | EXACT_MATCH |
| L297 | `+7.6%` | pct | 7.6 | 7.6000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.upside_vs_current_pe_pct` | EXACT_MATCH |
| L297 | `13.0x` | multiple | 13 | 13.0000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.pe_kf_x` | EXACT_MATCH |
| L297 | `1.75x` | multiple | 1.75 | 1.7500 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.pb_x` | EXACT_MATCH |
| L297 | `HK$15.90` | amount_unit | 15.9 | 15.9000 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.price_by_pe_hkd` | EXACT_MATCH |
| L297 | `HK$16.23` | amount_unit | 16.23 | 16.2300 | 0.0000 | `report_metrics::placement_and_valuation.scenarios_hkd_per_share.bull.price_by_pb_hkd` | EXACT_MATCH |
| L305 | `3.19 億元` | amount_yi | 3.19 | 3.1861 | 0.0039 | `raw_extracted::periods[2026H1].notes.finance_company_deposit_sweep_aug2026_k`（原表×1000→億） | EXACT_MATCH |
| L325 | `5.028%` | pct | 5.028 | 5.0280 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L325 | `1.56%` | pct | 1.56 | 1.5600 | 0.0000 | `report_metrics::placement_and_valuation.market_pricing.cn10y_pct` | EXACT_MATCH |
| L0 | `fig1:2025 全年路費佔比（%）[0]=30.98` | pct | 30.98 | 30.9800 | 0.0000 | `report_metrics::toll_expiry_cliff.expiring_2026_share_pct` | EXACT_MATCH |
| L0 | `fig1:2025 全年路費佔比（%）[1]=28.89` | pct | 28.89 | 28.8900 | 0.0000 | `report_metrics::toll_expiry_cliff.expiring_2028_2029_share_pct` | EXACT_MATCH |
| L0 | `fig1:2025 全年路費佔比（%）[2]=14.24` | pct | 14.24 | 14.2400 | 0.0000 | `report_metrics::toll_expiry_cliff.expiring_2032_2033_share_pct` | EXACT_MATCH |
| L0 | `fig1:2025 全年路費佔比（%）[3]=25.89` | pct | 25.89 | 25.8900 | 0.0000 | `report_metrics::toll_expiry_cliff.long_tail_2039_2047_share_pct` | EXACT_MATCH |
| L0 | `fig2:表觀營業收入（億元）[3]=32.27` | pct | 32.27 | 32.2800 | 0.0100 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.core_profit_margin_int_only_pct` | EXACT_MATCH |
| L0 | `fig2:表觀毛利率（%）[0]=35.63` | pct | 35.63 | 35.6300 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L0 | `fig2:表觀毛利率（%）[1]=36.71` | pct | 36.71 | 36.7100 | 0.0000 | `verified_metrics::periods_verified[2025H1].ratios.gross_margin_pct` | EXACT_MATCH |
| L0 | `fig2:表觀毛利率（%）[2]=43.82` | pct | 43.82 | 43.8200 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.gross_margin_pct` | EXACT_MATCH |
| L0 | `fig2:表觀毛利率（%）[3]=43.97` | pct | 43.97 | 43.9700 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.gross_margin_pct` | EXACT_MATCH |
| L0 | `fig2:表觀毛利率（%）[4]=42.66` | pct | 42.66 | 42.6600 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.gross_margin_pct` | EXACT_MATCH |
| L0 | `fig2:剔除建造真實毛利率（%）[0]=60.09` | pct | 60.09 | 60.0900 | 0.0000 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | EXACT_MATCH |
| L0 | `fig2:剔除建造真實毛利率（%）[1]=54.53` | pct | 54.53 | 54.5300 | 0.0000 | `report_metrics::ifric12_ex_construction.2025H1.ex_construction_gm_pct` | EXACT_MATCH |
| L0 | `fig2:剔除建造真實毛利率（%）[2]=56.9` | pct | 56.9 | 56.9000 | 0.0000 | `report_metrics::ifric12_ex_construction.2025FY.ex_construction_gm_pct` | EXACT_MATCH |
| L0 | `fig2:剔除建造真實毛利率（%）[3]=55.92` | pct | 55.92 | 55.9200 | 0.0000 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | EXACT_MATCH |
| L0 | `fig2:剔除建造真實毛利率（%）[4]=56.74` | pct | 56.74 | 56.7400 | 0.0000 | `report_metrics::ifric12_ex_construction.2026Q3_9M.ex_construction_gm_pct` | EXACT_MATCH |
| L0 | `fig3:表觀歸母淨利（億元）[0]=18.77` | amount_yi | 18.77 | 18.7745 | 0.0045 | `raw_extracted::periods[2025FY].income_statement.net_profit_parent`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig3:表觀歸母淨利（億元）[1]=10.08` | amount_yi | 10.08 | 10.0818 | 0.0018 | `verified_metrics::periods_verified[2026H1].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig3:表觀歸母淨利（億元）[2]=17.47` | amount_yi | 17.47 | 17.4667 | 0.0033 | `verified_metrics::periods_verified[2026Q3].scale_yi.core_profit_int_only` | EXACT_MATCH |
| L0 | `fig3:表觀歸母淨利（億元）[3]=7.4` | amount_yi | 7.4 | 7.3925 | 0.0075 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `fig3:扣非歸母淨利（億元）[1]=9.11` | amount_yi | 9.11 | 9.1035 | 0.0065 | `raw_extracted::periods[2024FY].parent_balance_sheet.fixed_assets`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig3:公允價值變動稅前收益（億元）[0]=0.11` | amount_yi | 0.11 | 0.1101 | 0.0001 | `raw_extracted::periods[2025H1].notes.share_of_associates_k`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig3:公允價值變動稅前收益（億元）[1]=1.18` | amount_yi | 1.18 | 1.1823 | 0.0023 | `raw_extracted::periods[2026H1].notes.fv_change_fvtpl_k`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig3:公允價值變動稅前收益（億元）[3]=3.01` | amount_yi | 3.01 | 3.0000 | 0.0100 | `verified_metrics::verification_summary.derived_standalone_quarters` | EXACT_MATCH |
| L0 | `fig4:廣義經營資產佔比（%）[0]=96.66` | pct | 96.66 | 96.6600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.operating_share_pct` | EXACT_MATCH |
| L0 | `fig4:廣義經營資產佔比（%）[1]=94.68` | pct | 94.68 | 94.6800 | 0.0000 | `report_metrics::bs_structure_and_leverage.2025FY.operating_share_pct` | EXACT_MATCH |
| L0 | `fig4:廣義經營資產佔比（%）[2]=83.31` | pct | 83.31 | 83.3100 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026H1.operating_share_pct` | EXACT_MATCH |
| L0 | `fig4:廣義經營資產佔比（%）[3]=81.96` | pct | 81.96 | 81.9600 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.operating_share_pct` | EXACT_MATCH |
| L0 | `fig4:投資資產佔比（%）[0]=3.34` | pct | 3.34 | 3.3400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2024FY.investment_share_pct` | EXACT_MATCH |
| L0 | `fig4:投資資產佔比（%）[1]=5.32` | pct | 5.32 | 5.3200 | 0.0000 | `report_metrics::bs_structure_and_leverage.2025FY.investment_share_pct` | EXACT_MATCH |
| L0 | `fig4:投資資產佔比（%）[2]=16.69` | pct | 16.69 | 16.6900 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026H1.investment_share_pct` | EXACT_MATCH |
| L0 | `fig4:投資資產佔比（%）[3]=18.04` | pct | 18.04 | 18.0400 | 0.0000 | `report_metrics::bs_structure_and_leverage.2026Q3.investment_share_pct` | EXACT_MATCH |
| L0 | `fig4:真實有息負債（億元）[0]=82.18` | amount_yi | 82.18 | 82.1750 | 0.0050 | `verified_metrics::periods_verified[2024FY].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig4:真實有息負債（億元）[1]=145.57` | amount_yi | 145.57 | 145.5670 | 0.0030 | `verified_metrics::periods_verified[2025FY].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig4:真實有息負債（億元）[2]=153.66` | amount_yi | 153.66 | 153.6567 | 0.0033 | `verified_metrics::periods_verified[2026H1].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig4:真實有息負債（億元）[3]=153.2` | amount_yi | 153.2 | 153.2048 | 0.0048 | `verified_metrics::periods_verified[2026Q3].scale_yi.true_ibd_incl_lease` | EXACT_MATCH |
| L0 | `fig4:貨幣資金（億元）[0]=46.45` | amount_yi | 46.45 | 46.4497 | 0.0003 | `raw_extracted::periods[2024FY].balance_sheet.monetary_funds`（原表×1000→億） | EXACT_MATCH |
| L0 | `fig4:貨幣資金（億元）[1]=52.47` | amount_yi | 52.47 | 52.4710 | 0.0010 | `verified_metrics::periods_verified[2025FY].scale_yi.monetary_funds` | EXACT_MATCH |
| L0 | `fig4:貨幣資金（億元）[2]=42.03` | amount_yi | 42.03 | 42.0329 | 0.0029 | `verified_metrics::periods_verified[2026H1].scale_yi.monetary_funds` | EXACT_MATCH |
| L0 | `fig4:貨幣資金（億元）[3]=34.79` | amount_yi | 34.79 | 34.7912 | 0.0012 | `verified_metrics::periods_verified[2026Q3].scale_yi.monetary_funds` | EXACT_MATCH |
| L0 | `fig5:資產負債率（%）[0]=34.89` | pct | 34.89 | 34.8900 | 0.0000 | `verified_metrics::periods_verified[2024FY].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L0 | `fig5:資產負債率（%）[1]=53.25` | pct | 53.25 | 53.2500 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L0 | `fig5:資產負債率（%）[2]=56.85` | pct | 56.85 | 56.8500 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L0 | `fig5:資產負債率（%）[3]=54.18` | pct | 54.18 | 54.1800 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.debt_to_asset_pct` | EXACT_MATCH |
| L0 | `fig5:資本開支對折舊攤銷（倍）[1]=1.65` | pct | 1.65 | 1.6400 | 0.0100 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L0 | `fig6:統一中國準則核心利潤獲現倍數（倍）[0]=1.28` | multiple | 1.28 | 1.2800 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2024FY.cas_core_cash_realization_x` | EXACT_MATCH |
| L0 | `fig6:統一中國準則核心利潤獲現倍數（倍）[1]=1.33` | multiple | 1.33 | 1.3300 | 0.0000 | `verified_metrics::periods_verified[2025FY].ratios.core_profit_cash_realization_x` | EXACT_MATCH |
| L0 | `fig6:統一中國準則核心利潤獲現倍數（倍）[2]=1.45` | multiple | 1.45 | 1.4500 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2025FY.cas_core_cash_realization_x` | EXACT_MATCH |
| L0 | `fig6:統一中國準則核心利潤獲現倍數（倍）[3]=1.49` | multiple | 1.49 | 1.4900 | 0.0000 | `report_metrics::cas_vs_hkfrs_normalization.2026H1.cas_core_cash_realization_x` | EXACT_MATCH |
| L0 | `fig6:統一中國準則核心利潤獲現倍數（倍）[4]=1.52` | multiple | 1.52 | 1.5200 | 0.0000 | `verified_metrics::periods_verified[2026H1].ratios.net_profit_cash_content_x` | EXACT_MATCH |
| L0 | `fig6:自由現金流（億元人民幣）[0]=4.29` | amount_yi | 4.29 | 4.2946 | 0.0046 | `verified_metrics::periods_verified[2024FY].scale_yi.free_cash_flow` | EXACT_MATCH |
| L0 | `fig6:自由現金流（億元人民幣）[1]=10.6` | amount_yi | 10.6 | 10.5980 | 0.0020 | `verified_metrics::periods_verified[2025FY].scale_yi.free_cash_flow` | EXACT_MATCH |
| L0 | `fig7:市賬率（倍）[2]=0.631` | pct | 0.631 | 0.6255 | 0.0055 | `report_metrics::placement_and_valuation.placement_20261217.dps_60pct_kf_post_rmb` | EXACT_MATCH |
| L0 | `fig7:市賬率（倍）[3]=0.631` | pct | 0.631 | 0.6255 | 0.0055 | `report_metrics::placement_and_valuation.placement_20261217.dps_60pct_kf_post_rmb` | EXACT_MATCH |
| L0 | `fig7:股息率（%）[0]=5.24` | pct | 5.24 | 5.2400 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L0 | `fig7:股息率（%）[2]=7.13` | pct | 7.13 | 7.1300 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L7 | `55.9%` | pct | 55.9 | 55.9200 | 0.0200 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | ROUNDED_MATCH |
| L7 | `58.4%` | pct | 58.4 | 58.3800 | 0.0200 | `report_metrics::ifric12_ex_construction.2026Q3_standalone.ex_construction_gm_pct` | ROUNDED_MATCH |
| L19 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L37 | `1.2 倍` | multiple | 1.2 | 1.2200 | 0.0200 | `verified_metrics::periods_verified[2025H1].ratios.core_profit_cash_realization_x` | ROUNDED_MATCH |
| L45 | `56%` | pct | 56 | 55.9200 | 0.0800 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | ROUNDED_MATCH |
| L45 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L96 | `25%` | pct | 25 | -24.8300 | 0.1700 | `report_metrics::parent_and_governance.shenzhen_exp_oci_loss_pct` | ROUNDED_MATCH |
| L97 | `25%` | pct | 25 | -24.8300 | 0.1700 | `report_metrics::parent_and_governance.shenzhen_exp_oci_loss_pct` | ROUNDED_MATCH |
| L99 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L127 | `41 億元` | amount_yi | 41 | 41.3113 | 0.3113 | `raw_extracted::periods[2026Q3].notes.asset_disposal_gain_yuan`（原表×1000→億） | ROUNDED_MATCH |
| L134 | `57 億元` | amount_yi | 57 | 56.8966 | 0.1034 | `raw_extracted::periods[2026H1].notes.capital_commitments_contracted_k`（原表×1000→億） | ROUNDED_MATCH |
| L141 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L143 | `57 億` | amount_yi | 57 | 56.8966 | 0.1034 | `raw_extracted::periods[2026H1].notes.capital_commitments_contracted_k`（原表×1000→億） | ROUNDED_MATCH |
| L143 | `15 億` | amount_yi | 15 | 14.9880 | 0.0120 | `raw_extracted::periods[2024FY].balance_sheet.bonds_payable`（原表×1000→億） | ROUNDED_MATCH |
| L146 | `41 億元` | amount_yi | 41 | 41.3113 | 0.3113 | `raw_extracted::periods[2026Q3].notes.asset_disposal_gain_yuan`（原表×1000→億） | ROUNDED_MATCH |
| L148 | `15 億元` | amount_yi | 15 | 14.9880 | 0.0120 | `raw_extracted::periods[2024FY].balance_sheet.bonds_payable`（原表×1000→億） | ROUNDED_MATCH |
| L167 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L167 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L176 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L176 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L177 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L177 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L203 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L204 | `10%` | pct | 10 | 9.9100 | 0.0900 | `report_metrics::bs_structure_and_leverage.2025FY.st_ibd_share_of_total_ibd_pct` | ROUNDED_MATCH |
| L205 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L207 | `-9.7%` | pct | -9.7 | -9.6800 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.ev_ebitda.target_vs_median_pct` | ROUNDED_MATCH |
| L218 | `35%` | pct | 35 | 34.8900 | 0.1100 | `verified_metrics::periods_verified[2024FY].ratios.debt_to_asset_pct` | ROUNDED_MATCH |
| L219 | `50%` | pct | 50 | 49.6500 | 0.3500 | `report_metrics::parent_and_governance.parent_2025_ibd_share_of_cons_pct` | ROUNDED_MATCH |
| L228 | `41 億元` | amount_yi | 41 | 41.3113 | 0.3113 | `raw_extracted::periods[2026Q3].notes.asset_disposal_gain_yuan`（原表×1000→億） | ROUNDED_MATCH |
| L235 | `39%` | pct | 39 | 39.2200 | 0.2200 | `report_metrics::parent_and_governance.parent_2025_debt_to_asset_pct` | ROUNDED_MATCH |
| L235 | `10%` | pct | 10 | 9.9100 | 0.0900 | `report_metrics::bs_structure_and_leverage.2025FY.st_ibd_share_of_total_ibd_pct` | ROUNDED_MATCH |
| L235 | `51%` | pct | 51 | -50.6900 | 0.3100 | `report_metrics::ifric12_ex_construction.yoy_growth.2025FY_vs_2024FY_const_rev_pct` | ROUNDED_MATCH |
| L244 | `30%` | pct | 30 | 29.9600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.net_margin_parent_pct` | ROUNDED_MATCH |
| L250 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L253 | `-9.7%` | pct | -9.7 | -9.6800 | 0.0200 | `verified_metrics::market_valuation.peer_comparison.metrics.ev_ebitda.target_vs_median_pct` | ROUNDED_MATCH |
| L254 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L261 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L263 | `0%` | pct | 0 | 0.2300 | 0.2300 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].ratios.other_income_share_of_op_pct` | ROUNDED_MATCH |
| L264 | `15 億` | amount_yi | 15 | 14.9880 | 0.0120 | `raw_extracted::periods[2024FY].balance_sheet.bonds_payable`（原表×1000→億） | ROUNDED_MATCH |
| L264 | `15 億元` | amount_yi | 15 | 14.9880 | 0.0120 | `raw_extracted::periods[2024FY].balance_sheet.bonds_payable`（原表×1000→億） | ROUNDED_MATCH |
| L265 | `30.0%` | pct | 30 | 29.9600 | 0.0400 | `verified_metrics::standalone_quarters_verified[2025Q4_standalone].ratios.net_margin_parent_pct` | ROUNDED_MATCH |
| L277 | `15 億元` | amount_yi | 15 | 14.9880 | 0.0120 | `raw_extracted::periods[2024FY].balance_sheet.bonds_payable`（原表×1000→億） | ROUNDED_MATCH |
| L285 | `55.9%` | pct | 55.9 | 55.9200 | 0.0200 | `report_metrics::ifric12_ex_construction.2026H1.ex_construction_gm_pct` | ROUNDED_MATCH |
| L285 | `58.4%` | pct | 58.4 | 58.3800 | 0.0200 | `report_metrics::ifric12_ex_construction.2026Q3_standalone.ex_construction_gm_pct` | ROUNDED_MATCH |
| L299 | `60%` | pct | 60 | 60.0900 | 0.0900 | `report_metrics::ifric12_ex_construction.2024FY.ex_construction_gm_pct` | ROUNDED_MATCH |
| L307 | `57 億元` | amount_yi | 57 | 56.8966 | 0.1034 | `raw_extracted::periods[2026H1].notes.capital_commitments_contracted_k`（原表×1000→億） | ROUNDED_MATCH |
| L321 | `1.0 倍` | multiple | 1 | 0.9610 | 0.0390 | `report_metrics::earnings_quality.2025FY_tax_reconciliation_yi.excess_over_statutory` | ROUNDED_MATCH |
| L0 | `fig5:資本開支對折舊攤銷（倍）[3]=1.0` | pct | 1 | 0.9700 | 0.0300 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.ocf` | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L7 | `43.92 億元` | amount_yi | 43.92 | conclusion: 剝除零毛利建造服務干擾後，主業收費公路毛利率穩居 55.9%–58.4%、統一中國準則核心利潤獲現率達 1.52 倍 |
| L7 | `13.26 億元` | amount_yi | 13.26 | conclusion: 剝除零毛利建造服務干擾後，主業收費公路毛利率穩居 55.9%–58.4%、統一中國準則核心利潤獲現率達 1.52 倍 |
| L19 | `113.14 億元` | amount_yi | 113.14 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：公司主業收費路網質地紮實（無商譽、剔除建造 |
| L19 | `43.92 億元` | amount_yi | 43.92 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：公司主業收費路網質地紮實（無商譽、剔除建造 |
| L19 | `13.26 億元` | amount_yi | 13.26 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：公司主業收費路網質地紮實（無商譽、剔除建造 |
| L19 | `88.7%` | pct | 88.7 | > [!VERDICT] **綜合建議：持有觀察**（先不動，邊看邊等）｜**① 一句話理由**：公司主業收費路網質地紮實（無商譽、剔除建造 |
| L24 | `38.05 億` | amount_yi | 38.05 | \| 橙 \| 賺多少錢（2026 首九個月核心營收） \| ¥38.05 億 \| 表觀營收 50.61 億（-6.03%）；剔除零毛利建 |
| L27 | `+19.29pp` | pct | 19.29 | \| 橙 \| 家底與槓桿（2026 年 9 月底） \| 負債率 54.18% \| 兩年升 +19.29pp，有息負債急增 86.44% |
| L28 | `43.92 億` | amount_yi | 43.92 | \| 紅 \| 資本開支與派息（2027 計劃） \| 預計 CapEx ¥43.92 億 \| 達折舊攤銷 3.28 倍，壓力測試 202 |
| L28 | `-13.26 億` | amount_yi | -13.26 | \| 紅 \| 資本開支與派息（2027 計劃） \| 預計 CapEx ¥43.92 億 \| 達折舊攤銷 3.28 倍，壓力測試 202 |
| L28 | `-24.28 億` | amount_yi | -24.28 | \| 紅 \| 資本開支與派息（2027 計劃） \| 預計 CapEx ¥43.92 億 \| 達折舊攤銷 3.28 倍，壓力測試 202 |
| L28 | `3.28 倍` | multiple | 3.28 | \| 紅 \| 資本開支與派息（2027 計劃） \| 預計 CapEx ¥43.92 億 \| 達折舊攤銷 3.28 倍，壓力測試 202 |
| L45 | `8.50%` | pct | 8.5 | > [!TLDR] 本章一句話：皖通高速表面營收兩年看似下滑，實為零毛利建造工程收尾所致；真正賺錢的收費路網毛利率高達 56%–60%，但近 |
| L47 | `200.29 億元` | amount_yi | 200.29 | **核心商業模式：「特許收費收租＋以建換期」的區域路網龍頭。** 截至 2026 年 9 月底，公司核心資產為賬面淨值高達 **200.29 |
| L47 | `47.71 億元` | amount_yi | 47.71 | **核心商業模式：「特許收費收租＋以建換期」的區域路網龍頭。** 截至 2026 年 9 月底，公司核心資產為賬面淨值高達 **200.29 |
| L49 | `50.82 億元` | amount_yi | 50.82 | **但路產生命週期正面臨「到期懸崖」與「短期分流陣痛」雙重考驗。** 按 2025 全年各路段通行費合計 **50.82 億元**（508, |
| L53 | `63.84%` | pct | 63.84 | \| **合寧高速（最核心現金牛）** \| **29.26%** \| **2026-08-15 原期屆滿**；現處改擴建「暫定 5 年」 |
| L55 | `123.03 億` | amount_yi | 123.03 | \| **高界高速＋廣宣高速** \| **28.89%** \| 高界 2029-09 到期（正砸 123.03 億改擴建）；廣宣完工後暫 |
| L55 | `-29.17%` | pct | -29.17 | \| **高界高速＋廣宣高速** \| **28.89%** \| 高界 2029-09 到期（正砸 123.03 億改擴建）；廣宣完工後暫 |
| L55 | `-12.35%` | pct | -12.35 | \| **高界高速＋廣宣高速** \| **28.89%** \| 高界 2029-09 到期（正砸 123.03 億改擴建）；廣宣完工後暫 |
| L56 | `54.2 億` | amount_yi | 54.2 | \| **2032–2033 年到期路段** \| **14.24%** \| 連霍安徽段（正砸 54.2 億改擴建）等 \| 承壓 \|  |
| L57 | `+15.41%` | pct | 15.41 | \| **2039–2047 年長尾路產** \| **25.89%** \| 阜周、泗許（2025 新併）、寧宣杭、岳武、宣廣新期等 \| |
| L57 | `98.22%` | pct | 98.22 | \| **2039–2047 年長尾路產** \| **25.89%** \| 阜周、泗許（2025 新併）、寧宣杭、岳武、宣廣新期等 \| |
| L64 | `30.43 億元` | amount_yi | 30.43 | - **「以建換期」已成必選動作，而非可選加分項**：至 2029 年到期或處於待重評不確定狀態的路段合計佔 2025 全年路費高達 **5 |
| L65 | `-29.17%` | pct | -29.17 | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比 **-2.43%** |
| L65 | `-20.30%` | pct | -20.3 | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比 **-2.43%** |
| L65 | `-12.35%` | pct | -12.35 | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比 **-2.43%** |
| L65 | `+15.41%` | pct | 15.41 | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比 **-2.43%** |
| L65 | `7 天` | days | 7 | - **2026 第三季車流驟降 8.50%，需區分「外生施工」與「結構分流」**：2026 年首九個月累計通行費同比 **-2.43%** |
| L119 | `+71.03 億` | amount_yi | 71.03 | \| **真實有息負債（含租賃負債）** \| **82.18** \| **145.57** \| **153.66** \| **153 |
| L126 | `+21.55pp` | pct | 21.55 | 1. **經營底盤極乾淨，兩項盲評黃燈均非掏空或明股實債**：高速公路屬現金日結業務，2026 年 9 月底存貨僅 **0.04 億元**（ |
| L127 | `-2.89 億元` | amount_yi | -2.89 | 2. **跨省股權「功過並陳」：山東高速正息差 vs 深高速浮虧藏於 OCI**：2026 年初公司斥資逾 **41 億元**跨省購入同業股 |
| L128 | `113.14 億元` | amount_yi | 113.14 | 3. **母公司絕非空殼，但單體負債已暴增逾三倍**：按 2025 年報附註 42 穿透（2026 中報與季報未披露母公司報表），母公司單體 |
| L128 | `47.71 億元` | amount_yi | 47.71 | 3. **母公司絕非空殼，但單體負債已暴增逾三倍**：按 2025 年報附註 42 穿透（2026 中報與季報未披露母公司報表），母公司單體 |
| L128 | `72.27 億元` | amount_yi | 72.27 | 3. **母公司絕非空殼，但單體負債已暴增逾三倍**：按 2025 年報附註 42 穿透（2026 中報與季報未披露母公司報表），母公司單體 |
| L128 | `76.22 億元` | amount_yi | 76.22 | 3. **母公司絕非空殼，但單體負債已暴增逾三倍**：按 2025 年報附註 42 穿透（2026 中報與季報未披露母公司報表），母公司單體 |
| L134 | `43.92 億元` | amount_yi | 43.92 | > [!TLDR] 本章一句話：短期償債沒有問題（非受限現金短債比 3.63 倍、長債佔 57.76%、境內發債利率僅 1.51%），但過去 |
| L141 | `+19.29pp` | pct | 19.29 | \| 橙 \| 資產負債率走勢 \| **54.18%**（2026 年 9 月底） \| 較 2024 年底 34.89% 急升 +19. |
| L143 | `43.92 億元` | amount_yi | 43.92 | \| 紅 \| 2027 資本開支高峰 \| **43.92 億元（CapEx/D&A 3.28 倍）** \| 高界（123.03 億）與 |
| L143 | `123.03 億` | amount_yi | 123.03 | \| 紅 \| 2027 資本開支高峰 \| **43.92 億元（CapEx/D&A 3.28 倍）** \| 高界（123.03 億）與 |
| L143 | `54.2 億` | amount_yi | 54.2 | \| 紅 \| 2027 資本開支高峰 \| **43.92 億元（CapEx/D&A 3.28 倍）** \| 高界（123.03 億）與 |
| L143 | `3.28 倍` | multiple | 3.28 | \| 紅 \| 2027 資本開支高峰 \| **43.92 億元（CapEx/D&A 3.28 倍）** \| 高界（123.03 億）與 |
| L146 | `71.03 億元` | amount_yi | 71.03 | - **兩年加債 71.03 億元的去向**：真實有息負債由 2024 年底 **82.18 億元**（有息負債率 29.84%）台階式躍升 |
| L146 | `60.59 億元` | amount_yi | 60.59 | - **兩年加債 71.03 億元的去向**：真實有息負債由 2024 年底 **82.18 億元**（有息負債率 29.84%）台階式躍升 |
| L146 | `119.52 億元` | amount_yi | 119.52 | - **兩年加債 71.03 億元的去向**：真實有息負債由 2024 年底 **82.18 億元**（有息負債率 29.84%）台階式躍升 |
| L146 | `47.71 億元` | amount_yi | 47.71 | - **兩年加債 71.03 億元的去向**：真實有息負債由 2024 年底 **82.18 億元**（有息負債率 29.84%）台階式躍升 |
| L147 | `43.92 億元` | amount_yi | 43.92 | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折舊攤銷比值（`Cap |
| L147 | `29.70 億元` | amount_yi | 29.7 | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折舊攤銷比值（`Cap |
| L147 | `12.00 億元` | amount_yi | 12 | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折舊攤銷比值（`Cap |
| L147 | `3.28 倍` | multiple | 3.28 | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折舊攤銷比值（`Cap |
| L147 | `3.28 倍` | multiple | 3.28 | - **重資產「資本開支／折舊攤銷」進入 3.28 倍高峰**：依據重資產週期分析紀律（見附錄 8G），公司資本開支與折舊攤銷比值（`Cap |
| L156 | `13.26 億元` | amount_yi | 13.26 | > [!TLDR] 本章一句話：收費公路的日常現金造血依然頂級（統一中國準則獲現率連升至 1.52 倍），但過去兩年自由現金流本就未能完全覆 |
| L158 | `39.25 億元` | amount_yi | 39.25 | **先校準準則口徑：統一還原後，核心獲現率確實年年走強。** 閱讀 A+H 兩地財報最易踩的坑是現金流量表分類差異——香港準則（HKFRS） |
| L158 | `38.05 億元` | amount_yi | 38.05 | **先校準準則口徑：統一還原後，核心獲現率確實年年走強。** 閱讀 A+H 兩地財報最易踩的坑是現金流量表分類差異——香港準則（HKFRS） |
| L168 | `-24.28 億` | amount_yi | -24.28 | \| **自由現金流對分紅覆蓋倍數（FCF / 分紅）** \| **0.42 倍** \| **0.94 倍** \| **1.53 倍* |
| L168 | `0.42 倍` | multiple | 0.42 | \| **自由現金流對分紅覆蓋倍數（FCF / 分紅）** \| **0.42 倍** \| **0.94 倍** \| **1.53 倍* |
| L176 | `113.14 億元` | amount_yi | 113.14 | 1. **剛性 60% 分紅承諾有厚實會計底座**：公司已連續 **29 年**派發現金股息，並於《2025–2027 年股東回報規劃》承諾 |
| L190 | `+14.40%` | pct | 14.4 | \| 江蘇寧滬高速（00177.HK） \| 11.36 \| 10.99 \| 10.03 \| 1.108 \| 12.78 \| 7. |
| L191 | `8.62%` | pct | 8.62 | \| 浙江滬杭甬（00576.HK） \| 6.50 \| 6.71 \| 5.87 \| 0.631 \| 5.33 \| 7.13% \ |
| L191 | `-11.51%` | pct | -11.51 | \| 浙江滬杭甬（00576.HK） \| 6.50 \| 6.71 \| 5.87 \| 0.631 \| 5.33 \| 7.13% \ |
| L192 | `4.12%` | pct | 4.12 | \| 深圳高速公路（00548.HK） \| 6.94 \| 13.78 \| 6.69 \| 0.631 \| 10.02 \| 4.12 |
| L192 | `3.81%` | pct | 3.81 | \| 深圳高速公路（00548.HK） \| 6.94 \| 13.78 \| 6.69 \| 0.631 \| 10.02 \| 4.12 |
| L193 | `6.66%` | pct | 6.66 | \| 四川成渝高速（00107.HK） \| 5.24 \| 9.33 \| 8.39 \| 0.695 \| 16.07 \| 6.66% |
| L193 | `-3.23%` | pct | -3.23 | \| 四川成渝高速（00107.HK） \| 5.24 \| 9.33 \| 8.39 \| 0.695 \| 16.07 \| 6.66% |
| L194 | `7.82%` | pct | 7.82 | \| 越秀交通基建（01052.HK） \| 3.27 \| 8.84 \| 6.12 \| 0.382 \| 7.86 \| 7.82%  |
| L194 | `-31.73%` | pct | -31.73 | \| 越秀交通基建（01052.HK） \| 3.27 \| 8.84 \| 6.12 \| 0.382 \| 7.86 \| 7.82%  |
| L203 | `88.7%` | pct | 88.7 | 1. **離岸美債與在岸國債「雙錨劇烈分化」**：H 股現價 **14.78 港元**處過去五年不復權股價（4.93–17.49 港元）的  |
| L203 | `99.8%` | pct | 99.8 | 1. **離岸美債與在岸國債「雙錨劇烈分化」**：H 股現價 **14.78 港元**處過去五年不復權股價（4.93–17.49 港元）的  |
| L204 | `+19.29pp` | pct | 19.29 | 2. **經濟利潤檢驗與企業價值倍數的真相**：按經濟利潤基準（公允市賬率約等於有形淨資產回報率除以股權成本），皖通高速無商譽（標準市賬率即 |
| L204 | `3.28 倍` | multiple | 3.28 | 2. **經濟利潤檢驗與企業價值倍數的真相**：按經濟利潤基準（公允市賬率約等於有形淨資產回報率除以股權成本），皖通高速無商譽（標準市賬率即 |
| L218 | `65%` | pct | 65 | - **機理**：新股將令 H 股股本擴張 **+9.78%**、總股本擴張 **+3.11%**（攤薄比率 **3.01%**），交控集團 |
| L219 | `43.92 億` | amount_yi | 43.92 | - **影響**：發行價相當於 1.42 倍市賬率，令每股淨資產微幅增厚 **+1.27%**（7.8066 → 7.9060 元），但扣非 |
| L230 | `-2.89 億元` | amount_yi | -2.89 | - **機理**：山東高速 2026 上半年首期分紅 **1.42 億元**（成本息率 4.70% vs 發債 1.51% 正息差）；深高速 |
| L236 | `98.22%` | pct | 98.22 | - **機理**：通告披露寧宣杭截至 2026 年 6 月底總資產 **34.68 億元**、淨資產僅 **0.62 億元**（資產負債率高 |
| L237 | `+15.41%` | pct | 15.41 | - **影響**：本次出資僅佔 2026 年 9 月底貨幣資金 **2.05%**、歸母淨資產 **0.54%**，規模完全可控；且寧宣杭  |
| L253 | `-13.26 億元` | amount_yi | -13.26 | 1. **為何不是「買入」**：雖然公司主業現金造血（獲現率 1.52 倍）與靜態 ROE（15.16%）冠絕同業，但現價 **14.78  |
| L253 | `88.7%` | pct | 88.7 | 1. **為何不是「買入」**：雖然公司主業現金造血（獲現率 1.52 倍）與靜態 ROE（15.16%）冠絕同業，但現價 **14.78  |
| L254 | `113.14 億元` | amount_yi | 113.14 | 2. **為何不是「減持」**：主業並無結構性造假或償債危機（商譽為零、直線法攤銷保守、短債比 3.63 倍、發債利率僅 1.51%），母公 |
| L263 | `-29.17%` | pct | -29.17 | \| **高界／廣宣車流修復與扣非盈利動能**（2027 上半年） \| 2026 第三季高界 -29.17%、廣宣 -12.35%、扣非累 |
| L263 | `-12.35%` | pct | -12.35 | \| **高界／廣宣車流修復與扣非盈利動能**（2027 上半年） \| 2026 第三季高界 -29.17%、廣宣 -12.35%、扣非累 |
| L264 | `43.92 億元` | amount_yi | 43.92 | \| **合併資產負債率與類債融資紅線**（2027 全年） \| 負債率 54.18%；永續債餘額 0（額度 15 億） \| 隨 202 |
| L264 | `123.03 億元` | amount_yi | 123.03 | \| **合併資產負債率與類債融資紅線**（2027 全年） \| 負債率 54.18%；永續債餘額 0（額度 15 億） \| 隨 202 |
| L277 | `3.28 倍` | multiple | 3.28 | - **8D／8F／8G 透鏡**：已執行（8D 山東高速權益法 vs 深高速 FVOCI 雙軌對比；8F 負債三分法涵蓋農行福費廷 2,3 |
| L286 | `-13.26 億` | amount_yi | -13.26 | \| 現金轉換與造血 \| 88（強勁） \| **85** \| 統一 CAS 獲現率連升至 1.52 倍（擬港準則 1.40 倍），扣分 |
| L295 | `HK$10.48` | amount_unit | 10.48 | \| **悲觀情景**（分流加劇＋美債高企估值回歸） \| 8.0x \| HK$9.78 \| 1.10x \| HK$10.20 \|  |
| L307 | `43.92 億元` | amount_yi | 43.92 | - `ann_20261217_hshare_ocr.md`（2026-12-17 通函）：交控香港 13.03 港元定增 H 股條款、20 |
| L308 | `98.22%` | pct | 98.22 | - `ann_20261222_nxh_ocr.md`（2026-12-22 公告）：寧宣杭公司同比例增資 7,140 萬元及 98.22% |
| L321 | `3.28 倍` | multiple | 3.28 | \| CapEx / D&A \| 資本開支除以折舊與攤銷；高於 1.0 倍代表處於淨擴張／改擴建投入期，3.28 倍反映施工高峰 \| |
| L0 | `fig1:2026 年第三季單季通行費同比（%）[0]=-29.17` | pct | -29.17 | charts_v1.json fig1 (2026 年第三季單季通行費同比（%）) |
| L0 | `fig1:2026 年第三季單季通行費同比（%）[1]=-20.3` | pct | -20.3 | charts_v1.json fig1 (2026 年第三季單季通行費同比（%）) |
| L0 | `fig1:2026 年第三季單季通行費同比（%）[3]=-12.35` | pct | -12.35 | charts_v1.json fig1 (2026 年第三季單季通行費同比（%）) |
| L0 | `fig1:2026 年第三季單季通行費同比（%）[4]=15.41` | pct | 15.41 | charts_v1.json fig1 (2026 年第三季單季通行費同比（%）) |
| L0 | `fig2:表觀營業收入（億元）[0]=76.98` | pct | 76.98 | charts_v1.json fig2 (表觀營業收入（億元）) |
| L0 | `fig2:表觀營業收入（億元）[1]=37.41` | pct | 37.41 | charts_v1.json fig2 (表觀營業收入（億元）) |
| L0 | `fig2:表觀營業收入（億元）[2]=67.22` | pct | 67.22 | charts_v1.json fig2 (表觀營業收入（億元）) |
| L0 | `fig2:表觀營業收入（億元）[4]=50.61` | pct | 50.61 | charts_v1.json fig2 (表觀營業收入（億元）) |
| L0 | `fig2:剔除建造核心營收（億元）[0]=45.65` | pct | 45.65 | charts_v1.json fig2 (剔除建造核心營收（億元）) |
| L0 | `fig2:剔除建造核心營收（億元）[1]=25.18` | pct | 25.18 | charts_v1.json fig2 (剔除建造核心營收（億元）) |
| L0 | `fig2:剔除建造核心營收（億元）[2]=51.76` | pct | 51.76 | charts_v1.json fig2 (剔除建造核心營收（億元）) |
| L0 | `fig3:扣非歸母淨利（億元）[0]=17.89` | amount_yi | 17.89 | charts_v1.json fig3 (扣非歸母淨利（億元）) |
| L0 | `fig5:資本開支對折舊攤銷（倍）[0]=2.3` | pct | 2.3 | charts_v1.json fig5 (資本開支對折舊攤銷（倍）) |
| L0 | `fig6:自由現金流（億元人民幣）[2]=17.28` | amount_yi | 17.28 | charts_v1.json fig6 (自由現金流（億元人民幣）) |
| L0 | `fig6:自由現金流（億元人民幣）[3]=-13.26` | amount_yi | -13.26 | charts_v1.json fig6 (自由現金流（億元人民幣）) |
| L0 | `fig7:市賬率（倍）[1]=1.108` | pct | 1.108 | charts_v1.json fig7 (市賬率（倍）) |
| L0 | `fig7:股息率（%）[3]=4.12` | pct | 4.12 | charts_v1.json fig7 (股息率（%）) |
| L0 | `fig7:股息率（%）[4]=6.66` | pct | 6.66 | charts_v1.json fig7 (股息率（%）) |
| L0 | `fig7:股息率（%）[5]=7.82` | pct | 7.82 | charts_v1.json fig7 (股息率（%）) |
