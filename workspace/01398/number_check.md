# 確定性數值核對報告（D4 第一層閘門 — `check_numbers.py`）

| 項目 | 值 |
|---|---|
| 受檢報告 | `workspace/01398/report_v1.md` |
| 對照底稿 | `workspace/01398/verified_metrics.json`, `workspace/01398/report_metrics.json`, `workspace/01398/raw_extracted.json` |
| 嚴格容差 | `±0.01`（億元／百分點／倍數／天） |
| 抽取數值總數 | 495 |
| `EXACT_MATCH`（差值 ≤ 0.01） | 214 |
| `ROUNDED_MATCH`（報告取整吻合） | 29 |
| `NEAR_MISMATCH`（接近但超容差，**優先審計**） | 80 |
| `UNMATCHED`（底稿 JSON 未收錄，須核對附註／原文） | 172 |
| JSON 自動命中率 | 49.1% (243/495) |

> **說明**：本報告為純 Python 確定性比對結果（不依賴 LLM 判斷），作為 D4 三層降級審計的第一層閘門。`NEAR_MISMATCH` 與 `UNMATCHED` 項目交由唯讀子代理 `zhang-auditor` 結合財報 OCR 原文與口徑定義逐一複核。

## 一、優先複核：`NEAR_MISMATCH`（接近底稿值但超出容差／取整範圍）

| 行號 | 報告原文 | 類別 | 報告值 | 最接近底稿值 | 差值 | 候選底稿欄位 | 上下文 |
|---:|---|---|---:|---:|---:|---|---|
| L18 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | 中國工商銀行是全球資產規模最大的商業銀行，服務內地及全球企業客戶與數億個人儲戶，核心生意是吸收低成本存款、發放貸款與配置 |
| L24 | `1.50%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 21 |
| L24 | `0.55 倍` | multiple | 0.55 | 0.5000 | 0.0500 | `report_metrics::scenarios_hkd.bear.pb_x` | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 21 |
| L24 | `0.65 倍` | multiple | 0.65 | 0.6250 | 0.0250 | `report_metrics::scenarios_hkd.base.pb_mid_x` | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 21 |
| L36 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | value: 1.29% ／ 211.64% |
| L37 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | sub: 整體微降，但房貸不良升至 1.29%、信用卡 5.37% |
| L80 | `+18.44%` | pct | 18.44 | 18.5000 | 0.0600 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年  |
| L80 | `-0.21%` | pct | -0.21 | -0.2900 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.ocf` | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年  |
| L89 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | > 一個好消息：2026 年前九個月營收強彈 +9.19%、淨息差企穩於 1.29%，主業利息收入貢獻超過八成增量；一個 |
| L91 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | 過去幾年內銀股飽受「息差單邊下滑、營收負增長」困擾，而工行在 2026 年交出了近年最紮實的主業反轉成績單。2026 年 |
| L99 | `+19.65%` | pct | 19.65 | 19.7400 | 0.0900 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | \| 信用減值損失 \| 1,257.4 \| 1,329.7 \| 1,261.4 \| 1,509.3 \| +19 |
| L102 | `5.15%` | pct | 5.15 | 5.2000 | 0.0500 | `verified_metrics::periods_verified[2026Q3].ratios.true_ibd_ratio_pct` | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券 |
| L111 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | > 帳面整體不良率微降至 1.29%，但背後呈現劇烈撕裂：對公基建托底掩蓋了個人房貸、信用卡與房地產不良的快速攀升；第三 |
| L113 | `1.34%` | pct | 1.34 | 1.3600 | 0.0200 | `verified_metrics::meta.historical_5y_summary.2023FY.npl_ratio_pct` | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降 |
| L113 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降 |
| L113 | `1.77%` | pct | 1.77 | 1.7200 | 0.0500 | `verified_metrics::meta.historical_5y_summary.2022FY.nis_pct` | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降 |
| L113 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降 |
| L115 | `17.44%` | pct | 17.44 | 17.3600 | 0.0800 | `report_metrics::forensic_key_ratios.trading_plus_inv_share_of_pbt_26h1_pct` | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 |
| L119 | `1.34%` | pct | 1.34 | 1.3600 | 0.0200 | `verified_metrics::meta.historical_5y_summary.2023FY.npl_ratio_pct` | \| 整體不良貸款率 \| 1.34% \| 1.31% \| 1.29% \| 1.29% \| 表觀平穩 \| |
| L119 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 整體不良貸款率 \| 1.34% \| 1.31% \| 1.29% \| 1.29% \| 表觀平穩 \| |
| L119 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 整體不良貸款率 \| 1.34% \| 1.31% \| 1.29% \| 1.29% \| 表觀平穩 \| |
| L121 | `1.06%` | pct | 1.06 | 1.0800 | 0.0200 | `verified_metrics::periods_verified[2024FY].ratios.investment_income_share_of_op_pct` | \| 個人住房貸款不良率 \| 0.73% \| 1.06% \| 1.29% \| 本期未披露 \| 加速暴露 \| |
| L121 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 個人住房貸款不良率 \| 0.73% \| 1.06% \| 1.29% \| 本期未披露 \| 加速暴露 \| |
| L122 | `4.61%` | pct | 4.61 | 4.5200 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | \| 信用卡透支不良率 \| 3.50% \| 4.61% \| 5.37% \| 本期未披露 \| 高位承壓 \| |
| L127 | `2.74%` | pct | 2.74 | 2.8000 | 0.0600 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分 |
| L127 | `18.53%` | pct | 18.53 | 18.5000 | 0.0300 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分 |
| L127 | `2.70%` | pct | 2.7 | 2.8000 | 0.1000 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分 |
| L127 | `1.50%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分 |
| L134 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | body: 房地產不良率 6.27%（佔比 2.68% 尚可控），但個人房貸（1.29%）與信用卡（5.37%）不良加速 |
| L148 | `14.10%` | pct | 14.1 | 14.0400 | 0.0600 | `verified_metrics::meta.historical_5y_summary.2022FY.cet1_ratio_pct` | 對銀行而言，資本充足率就是遇上金融風暴時的「應急本錢」。截至 2026 年 9 月底，工行核心一級資本充足率（CET1） |
| L148 | `2.0%` | pct | 2 | 1.9400 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | 對銀行而言，資本充足率就是遇上金融風暴時的「應急本錢」。截至 2026 年 9 月底，工行核心一級資本充足率（CET1） |
| L152 | `0.78%` | pct | 0.78 | -0.7500 | 0.0300 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.monetary_funds` | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ |
| L152 | `0.69%` | pct | 0.69 | 0.7400 | 0.0500 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ |
| L165 | `4.80%` | pct | 4.8 | 4.7100 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | 以 2026 年 12 月 29 日 H 股收市價 **7.985 港元**及過去十二個月每股派息 **0.32 元** |
| L165 | `0.95%` | pct | 0.95 | 0.9700 | 0.0200 | `verified_metrics::meta.historical_5y_summary.2022FY.roaa_pct` | 以 2026 年 12 月 29 日 H 股收市價 **7.985 港元**及過去十二個月每股派息 **0.32 元** |
| L181 | `9.36%` | pct | 9.36 | 9.3300 | 0.0300 | `report_metrics::valuation_anchor.roe_9m26_pct` | \| 建設銀行（00939.HK） \| 10.500 \| 0.636 \| 6.95 \| 6.31 \| 4.52 |
| L182 | `9.35%` | pct | 9.35 | 9.3300 | 0.0200 | `report_metrics::valuation_anchor.roe_9m26_pct` | \| 農業銀行（01288.HK） \| 7.025 \| 0.722 \| 7.39 \| 6.91 \| 4.35% |
| L185 | `4.80%` | pct | 4.8 | 4.7100 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | \| 郵儲銀行（01658.HK） \| 5.580 \| 0.531 \| 6.89 \| 6.44 \| 4.80% |
| L188 | `9.36%` | pct | 9.36 | 9.3300 | 0.0300 | `report_metrics::valuation_anchor.roe_9m26_pct` | 1. **同業分位對比**：工行滾動市盈率（**6.71 倍**）與遠期市盈率（**6.25 倍**）雙雙處於六大行最低 |
| L188 | `9.35%` | pct | 9.35 | 9.3300 | 0.0200 | `report_metrics::valuation_anchor.roe_9m26_pct` | 1. **同業分位對比**：工行滾動市盈率（**6.71 倍**）與遠期市盈率（**6.25 倍**）雙雙處於六大行最低 |
| L190 | `0.65 倍` | multiple | 0.65 | 0.6250 | 0.0250 | `report_metrics::scenarios_hkd.base.pb_mid_x` | 3. **情景價格區間（以定增後每股淨資產 13.14 港元為錨）**：基準情景（0.60–0.65 倍市賬率）對應 * |
| L190 | `0.75 倍` | multiple | 0.75 | 0.7200 | 0.0300 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | 3. **情景價格區間（以定增後每股淨資產 13.14 港元為錨）**：基準情景（0.60–0.65 倍市賬率）對應 * |
| L200 | `2.0%` | pct | 2 | 1.9400 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 |
| L203 | `1.84%` | pct | 1.84 | 1.9200 | 0.0800 | `verified_metrics::meta.historical_5y_summary.2021FY.nis_pct` | - **現象與機理**：工行趁境內低利率窗口，於 2026 年 7–12 月累計發行 **2,300 億元**二級資本債 |
| L203 | `2.05%` | pct | 2.05 | 2.1100 | 0.0600 | `verified_metrics::meta.historical_5y_summary.2021FY.nim_pct` | - **現象與機理**：工行趁境內低利率窗口，於 2026 年 7–12 月累計發行 **2,300 億元**二級資本債 |
| L203 | `1.86%` | pct | 1.86 | 1.9200 | 0.0600 | `verified_metrics::meta.historical_5y_summary.2021FY.nis_pct` | - **現象與機理**：工行趁境內低利率窗口，於 2026 年 7–12 月累計發行 **2,300 億元**二級資本債 |
| L215 | `0.55 倍` | multiple | 0.55 | 0.5000 | 0.0500 | `report_metrics::scenarios_hkd.bear.pb_x` | > 綜合盲評（61 分）、解盲法證（69 分）與雙回合多空辯論，維持「持有觀察」立場：已持股者續領 4.71% 高息靜觀 |
| L217 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | 在雙回合多空對抗辯論中，多頭的核心依據（淨息差企穩 1.29%、利息淨收入貢獻逾八成營收增量、千億溢價定增落地及對境內定 |
| L221 | `2.74%` | pct | 2.74 | 2.8000 | 0.0600 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | \| **撥備防線厚度（撥備覆蓋率／撥貸比）** \| 211.64% ／ 約 2.74% \| 年報覆蓋率跌破 **2 |
| L222 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| **零售與前瞻信貸風險（按揭不良／偏離度）** \| 按揭 1.29% ／ 偏離度 84.64% \| 按揭不良率 |
| L222 | `1.50%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | \| **零售與前瞻信貸風險（按揭不良／偏離度）** \| 按揭 1.29% ／ 偏離度 84.64% \| 按揭不良率 |
| L223 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| **盈利含金量（淨息差／AC 債券處置）** \| 淨息差 1.29% ／ 半年 108.1 億 \| 淨息差跌破 |
| L224 | `13.10%` | pct | 13.1 | 13.0700 | 0.0300 | `report_metrics::capital_and_tlac.cet1_pre_pct` | \| **資本內生自律（核心資本與 RWA 增速）** \| 定增後 13.40% ／ RWA +8.77% \| RW |
| L225 | `1.50%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | \| **高息安全邊際與基本面驗證（升級條件）** \| 0.605 倍 P/B ／ 股息率 4.71% \| 2026 |
| L225 | `0.55 倍` | multiple | 0.55 | 0.5000 | 0.0500 | `report_metrics::scenarios_hkd.bear.pb_x` | \| **高息安全邊際與基本面驗證（升級條件）** \| 0.605 倍 P/B ／ 股息率 4.71% \| 2026 |
| L240 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | - **解盲校正（+8.0 分 → 最終 69 分）**：上調源於 9M2026 淨息差企穩（1.29%）、第三季減值同 |
| L244 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏 |
| L244 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏 |
| L246 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| 3. 面子（淨息差與盈利質量） \| 14.5 \| 72.5 \| 前九個月 NIM 企穩 1.29%、負債降本 |
| L247 | `-0.21%` | pct | -0.21 | -0.2900 | 0.0800 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.ocf` | \| 4. 格局（資產負債與特許權） \| 13.5 \| 67.5 \| 全球最大銀行底盤、LCR 138.88%／N |
| L257 | `1.50%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | \| 熊市情景 \| 0.50 倍 \| 6.57 \| 6.57 \| -17.7% \| 2027 年降息壓縮 NI |
| L258 | `1.29%` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | \| **基準情景** \| **0.60 – 0.65 倍** \| **7.89 – 8.54** \| **8.2 |
| L258 | `0.65 倍` | multiple | 0.65 | 0.6250 | 0.0250 | `report_metrics::scenarios_hkd.base.pb_mid_x` | \| **基準情景** \| **0.60 – 0.65 倍** \| **7.89 – 8.54** \| **8.2 |
| L259 | `0.75 倍` | multiple | 0.75 | 0.7200 | 0.0300 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | \| 牛市情景 \| 0.70 – 0.75 倍（中樞 0.72 倍） \| 9.20 – 9.86 \| 9.46 \ |
| L0 | `nim_profit:淨息差（%）[5]=1.29` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | charts_v1.json nim_profit (淨息差（%）) |
| L0 | `asset_quality:2024 年末[0]=1.34` | pct | 1.34 | 1.3600 | 0.0200 | `verified_metrics::meta.historical_5y_summary.2023FY.npl_ratio_pct` | charts_v1.json asset_quality (2024 年末) |
| L0 | `asset_quality:2024 年末[1]=1.58` | pct | 1.58 | 1.6100 | 0.0300 | `verified_metrics::meta.historical_5y_summary.2023FY.nim_pct` | charts_v1.json asset_quality (2024 年末) |
| L0 | `asset_quality:2025 年末[2]=1.06` | pct | 1.06 | 1.0800 | 0.0200 | `verified_metrics::periods_verified[2024FY].ratios.investment_income_share_of_op_pct` | charts_v1.json asset_quality (2025 年末) |
| L0 | `asset_quality:2025 年末[3]=4.61` | pct | 4.61 | 4.5200 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | charts_v1.json asset_quality (2025 年末) |
| L0 | `asset_quality:2026 年中[0]=1.29` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | charts_v1.json asset_quality (2026 年中) |
| L0 | `asset_quality:2026 年中[2]=1.29` | pct | 1.29 | 1.2700 | 0.0200 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | charts_v1.json asset_quality (2026 年中) |
| L0 | `capital_cet1:核心一級資本充足率（CET1）[0]=14.1` | pct | 14.1 | 14.0400 | 0.0600 | `verified_metrics::meta.historical_5y_summary.2022FY.cet1_ratio_pct` | charts_v1.json capital_cet1 (核心一級資本充足率（CET1）) |
| L0 | `capital_cet1:核心一級資本充足率（CET1）[2]=13.21` | pct | 13.21 | 13.3100 | 0.1000 | `verified_metrics::meta.historical_5y_summary.2021FY.cet1_ratio_pct` | charts_v1.json capital_cet1 (核心一級資本充足率（CET1）) |
| L0 | `capital_cet1:總資本充足率（CAR）[1]=18.76` | pct | 18.76 | 18.8300 | 0.0700 | `report_metrics::capital_and_tlac.car_post_pct` | charts_v1.json capital_cet1 (總資本充足率（CAR）) |
| L0 | `capital_cet1:總資本充足率（CAR）[2]=18.57` | pct | 18.57 | 18.5000 | 0.0700 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | charts_v1.json capital_cet1 (總資本充足率（CAR）) |
| L0 | `peer_valuation:市賬率（倍）[0]=0.605` | pct | 0.605 | 0.5900 | 0.0150 | `report_metrics::forensic_key_ratios.net_npl_formation_26h1_ann_pct` | charts_v1.json peer_valuation (市賬率（倍）) |
| L0 | `peer_valuation:市賬率（倍）[1]=0.636` | pct | 0.636 | 0.5900 | 0.0460 | `report_metrics::forensic_key_ratios.net_npl_formation_26h1_ann_pct` | charts_v1.json peer_valuation (市賬率（倍）) |
| L0 | `peer_valuation:市賬率（倍）[2]=0.722` | pct | 0.722 | 0.7400 | 0.0180 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | charts_v1.json peer_valuation (市賬率（倍）) |
| L0 | `peer_valuation:市賬率（倍）[3]=0.602` | pct | 0.602 | 0.5900 | 0.0120 | `report_metrics::forensic_key_ratios.net_npl_formation_26h1_ann_pct` | charts_v1.json peer_valuation (市賬率（倍）) |
| L0 | `peer_valuation:股息率（%）[5]=4.8` | pct | 4.8 | 4.7100 | 0.0900 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | charts_v1.json peer_valuation (股息率（%）) |

## 二、已對上底稿清單（`EXACT_MATCH` ＋ `ROUNDED_MATCH`）

| 行號 | 報告原文 | 類別 | 報告值 | 底稿值 | 差值 | 依據底稿欄位 | 狀態 |
|---:|---|---|---:|---:|---:|---|---|
| L10 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L10 | `5.036%` | pct | 5.036 | 5.0360 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L10 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L22 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L22 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L22 | `+28.17%` | pct | 28.17 | 28.1700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L22 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L29 | `+9.19%` | pct | 9.19 | 9.1900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L29 | `81.25%` | pct | 81.25 | 81.2500 | 0.0000 | `report_metrics::forensic_key_ratios.nii_share_of_9m26_rev_growth_pct` | EXACT_MATCH |
| L32 | `2,856.4 億元` | amount_yi | 2856.4 | 2856.4000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].scale_yi.net_profit_parent` | EXACT_MATCH |
| L33 | `+5.83%` | pct | 5.83 | 5.8300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L33 | `+9.97%` | pct | 9.97 | 9.9700 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L40 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L41 | `13.07%` | pct | 13.07 | 13.0700 | 0.0000 | `report_metrics::capital_and_tlac.cet1_pre_pct` | EXACT_MATCH |
| L41 | `9.50%` | pct | 9.5 | 9.5000 | 0.0000 | `report_metrics::capital_and_tlac.gsib3_cet1_floor_pct` | EXACT_MATCH |
| L44 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L48 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L48 | `6.71 倍` | multiple | 6.71 | 6.7100 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L68 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L89 | `+9.19%` | pct | 9.19 | 9.1900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L91 | `2,856.4 億元` | amount_yi | 2856.4 | 2856.4000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].scale_yi.net_profit_parent` | EXACT_MATCH |
| L91 | `+9.19%` | pct | 9.19 | 9.1900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L91 | `+5.83%` | pct | 5.83 | 5.8300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L91 | `+9.45%` | pct | 9.45 | 9.4500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L91 | `+9.97%` | pct | 9.97 | 9.9700 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L91 | `1.32%` | pct | 1.32 | 1.3200 | 0.0000 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | EXACT_MATCH |
| L91 | `1.15%` | pct | 1.15 | 1.1400 | 0.0100 | `verified_metrics::periods_verified[2025FY].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L91 | `81.25%` | pct | 81.25 | 81.2500 | 0.0000 | `report_metrics::forensic_key_ratios.nii_share_of_9m26_rev_growth_pct` | EXACT_MATCH |
| L91 | `94.18%` | pct | 94.18 | 94.1800 | 0.0000 | `report_metrics::forensic_key_ratios.nii_share_of_q3_rev_growth_pct` | EXACT_MATCH |
| L95 | `+9.19%` | pct | 9.19 | 9.1900 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.revenue` | EXACT_MATCH |
| L97 | `+1.55%` | pct | 1.55 | 1.5400 | 0.0100 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L100 | `+5.83%` | pct | 5.83 | 5.8300 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.net_profit_parent` | EXACT_MATCH |
| L102 | `+452.03%` | pct | 452.03 | 452.0300 | 0.0000 | `report_metrics::forensic_key_ratios.ac_disposal_yoy_25fy_pct` | EXACT_MATCH |
| L104 | `10.05%` | pct | 10.05 | 10.0500 | 0.0000 | `report_metrics::forensic_key_ratios.trading_plus_inv_share_of_pbt_24fy_pct` | EXACT_MATCH |
| L104 | `16.09%` | pct | 16.09 | 16.0900 | 0.0000 | `report_metrics::forensic_key_ratios.trading_plus_inv_share_of_pbt_9m26_pct` | EXACT_MATCH |
| L104 | `17.36%` | pct | 17.36 | 17.3600 | 0.0000 | `report_metrics::forensic_key_ratios.trading_plus_inv_share_of_pbt_26h1_pct` | EXACT_MATCH |
| L113 | `743.2 億元` | amount_yi | 743.2 | 743.2000 | 0.0000 | `raw_extracted::periods[2026H1].bank_metrics.personal_mortgage_npl`（原表×1000000→億） | EXACT_MATCH |
| L113 | `538.5 億元` | amount_yi | 538.5 | 538.5100 | 0.0100 | `raw_extracted::periods[2026H1].bank_metrics.domestic_real_estate_npl`（原表×1000000→億） | EXACT_MATCH |
| L113 | `1.31%` | pct | 1.31 | 1.3200 | 0.0100 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | EXACT_MATCH |
| L113 | `1.26%` | pct | 1.26 | 1.2700 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L113 | `1.15%` | pct | 1.15 | 1.1400 | 0.0100 | `verified_metrics::periods_verified[2025FY].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L113 | `0.73%` | pct | 0.73 | 0.7400 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L115 | `1.60%` | pct | 1.6 | 1.6100 | 0.0100 | `verified_metrics::meta.historical_5y_summary.2023FY.nim_pct` | EXACT_MATCH |
| L119 | `1.31%` | pct | 1.31 | 1.3200 | 0.0100 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | EXACT_MATCH |
| L120 | `4.99%` | pct | 4.99 | 5.0000 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L121 | `0.73%` | pct | 0.73 | 0.7400 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L127 | `239.1 億元` | amount_yi | 239.1 | -239.1000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.standalone_q3_2026_reported.ecl_charge`（原表×1000000→億） | EXACT_MATCH |
| L127 | `819.1 億元` | amount_yi | 819.1 | 819.1100 | 0.0100 | `raw_extracted::periods[2026H1].bank_metrics.loan_write_offs_and_transfers`（原表×1000000→億） | EXACT_MATCH |
| L127 | `+9.97%` | pct | 9.97 | 9.9700 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | EXACT_MATCH |
| L127 | `+8.03%` | pct | 8.03 | 8.0300 | 0.0000 | `report_metrics::forensic_key_ratios.q3_ecl_yoy_pct` | EXACT_MATCH |
| L127 | `0.37%` | pct | 0.37 | 0.3700 | 0.0000 | `report_metrics::forensic_key_ratios.net_npl_formation_24fy_pct` | EXACT_MATCH |
| L127 | `0.59%` | pct | 0.59 | 0.5900 | 0.0000 | `report_metrics::forensic_key_ratios.net_npl_formation_26h1_ann_pct` | EXACT_MATCH |
| L137 | `+8.03%` | pct | 8.03 | 8.0300 | 0.0000 | `report_metrics::forensic_key_ratios.q3_ecl_yoy_pct` | EXACT_MATCH |
| L146 | `1,000 億元` | amount_yi | 1000 | 1000.0000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.a_share_private_placement_plan.max_proceeds_rmb_million`（原表×1000000→億） | EXACT_MATCH |
| L146 | `13.07%` | pct | 13.07 | 13.0700 | 0.0000 | `report_metrics::capital_and_tlac.cet1_pre_pct` | EXACT_MATCH |
| L146 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L146 | `6.44%` | pct | 6.44 | 6.4400 | 0.0000 | `report_metrics::capital_and_tlac.organic_cet1_growth_pct` | EXACT_MATCH |
| L146 | `8.77%` | pct | 8.77 | 8.7700 | 0.0000 | `report_metrics::capital_and_tlac.rwa_yoy_pct` | EXACT_MATCH |
| L148 | `13.07%` | pct | 13.07 | 13.0700 | 0.0000 | `report_metrics::capital_and_tlac.cet1_pre_pct` | EXACT_MATCH |
| L148 | `18.50%` | pct | 18.5 | 18.5000 | 0.0000 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | EXACT_MATCH |
| L148 | `+8.77%` | pct | 8.77 | 8.7700 | 0.0000 | `report_metrics::capital_and_tlac.rwa_yoy_pct` | EXACT_MATCH |
| L148 | `9.50%` | pct | 9.5 | 9.5000 | 0.0000 | `report_metrics::capital_and_tlac.gsib3_cet1_floor_pct` | EXACT_MATCH |
| L150 | `1,000 億元` | amount_yi | 1000 | 1000.0000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.a_share_private_placement_plan.max_proceeds_rmb_million`（原表×1000000→億） | EXACT_MATCH |
| L150 | `13.07%` | pct | 13.07 | 13.0700 | 0.0000 | `report_metrics::capital_and_tlac.cet1_pre_pct` | EXACT_MATCH |
| L150 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L150 | `14.60%` | pct | 14.6 | 14.6000 | 0.0000 | `report_metrics::capital_and_tlac.tier1_post_pct` | EXACT_MATCH |
| L150 | `18.83%` | pct | 18.83 | 18.8300 | 0.0000 | `report_metrics::capital_and_tlac.car_post_pct` | EXACT_MATCH |
| L150 | `99.40%` | pct | 99.4 | 99.4000 | 0.0000 | `report_metrics::forensic_key_ratios.cet1_purity_pct` | EXACT_MATCH |
| L152 | `9.33%` | pct | 9.33 | 9.3300 | 0.0000 | `report_metrics::valuation_anchor.roe_9m26_pct` | EXACT_MATCH |
| L152 | `9.45%` | pct | 9.45 | 9.4500 | 0.0000 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.revenue` | EXACT_MATCH |
| L152 | `9.33%` | pct | 9.33 | 9.3300 | 0.0000 | `report_metrics::valuation_anchor.roe_9m26_pct` | EXACT_MATCH |
| L152 | `6.44%` | pct | 6.44 | 6.4400 | 0.0000 | `report_metrics::capital_and_tlac.organic_cet1_growth_pct` | EXACT_MATCH |
| L152 | `8.77%` | pct | 8.77 | 8.7700 | 0.0000 | `report_metrics::capital_and_tlac.rwa_yoy_pct` | EXACT_MATCH |
| L152 | `22.50%` | pct | 22.5 | 22.5000 | 0.0000 | `report_metrics::capital_and_tlac.tlac_2028_floor_pct` | EXACT_MATCH |
| L152 | `21.69%` | pct | 21.69 | 21.6900 | 0.0000 | `report_metrics::capital_and_tlac.tlac_post_pct` | EXACT_MATCH |
| L159 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L159 | `3.77%` | pct | 3.77 | 3.7700 | 0.0000 | `report_metrics::market_and_placement.div_yield_after_tax_pct` | EXACT_MATCH |
| L161 | `1,223.6 億元` | amount_yi | 1223.6 | 1223.6000 | 0.0000 | `raw_extracted::periods[2024FY].bank_metrics.overdue_within_3m`（原表×1000000→億） | EXACT_MATCH |
| L161 | `96.23%` | pct | 96.23 | 96.2300 | 0.0000 | `report_metrics::forensic_key_ratios.parent_assets_share_pct` | EXACT_MATCH |
| L161 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L161 | `2.88 倍` | multiple | 2.88 | 2.8800 | 0.0000 | `report_metrics::forensic_key_ratios.parent_net_profit_div_cover_x` | EXACT_MATCH |
| L161 | `17.95 倍` | multiple | 17.95 | 17.9500 | 0.0000 | `report_metrics::forensic_key_ratios.parent_retained_earnings_div_cover_x` | EXACT_MATCH |
| L163 | `538.5 億元` | amount_yi | 538.5 | 538.5100 | 0.0100 | `raw_extracted::periods[2026H1].bank_metrics.domestic_real_estate_npl`（原表×1000000→億） | EXACT_MATCH |
| L165 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L165 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L165 | `5.036%` | pct | 5.036 | 5.0360 | 0.0000 | `verified_metrics::market_valuation.dividend_yield_spread.rf_10y_pct` | EXACT_MATCH |
| L165 | `3.77%` | pct | 3.77 | 3.7700 | 0.0000 | `report_metrics::market_and_placement.div_yield_after_tax_pct` | EXACT_MATCH |
| L172 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L172 | `6.71 倍` | multiple | 6.71 | 6.7100 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L174 | `+28.17%` | pct | 28.17 | 28.1700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L174 | `+31.22%` | pct | 31.22 | 31.2100 | 0.0100 | `report_metrics::market_and_placement.ah_premium_pct` | EXACT_MATCH |
| L174 | `0.49 倍` | multiple | 0.49 | 0.5000 | 0.0100 | `report_metrics::scenarios_hkd.bear.pb_x` | EXACT_MATCH |
| L174 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L174 | `0.608 倍` | multiple | 0.608 | 0.6080 | 0.0000 | `report_metrics::market_and_placement.pb_post_x` | EXACT_MATCH |
| L180 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L180 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L181 | `4.52%` | pct | 4.52 | 4.5200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L183 | `4.53%` | pct | 4.53 | 4.5200 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L183 | `8.15%` | pct | 8.15 | 8.1500 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L184 | `4.52%` | pct | 4.52 | 4.5200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L186 | `4.52%` | pct | 4.52 | 4.5200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L186 | `8.15%` | pct | 8.15 | 8.1500 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.roe_pct.peer_median` | EXACT_MATCH |
| L188 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L188 | `+28.17%` | pct | 28.17 | 28.1700 | 0.0000 | `verified_metrics::market_valuation.target_quote.ret_1y_pct` | EXACT_MATCH |
| L188 | `+36.62%` | pct | 36.62 | 36.6200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.ret_1y_pct.peer_median` | EXACT_MATCH |
| L188 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L188 | `6.71 倍` | multiple | 6.71 | 6.7100 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_ttm` | EXACT_MATCH |
| L188 | `6.25 倍` | multiple | 6.25 | 6.2500 | 0.0000 | `verified_metrics::market_valuation.target_quote.pe_forward` | EXACT_MATCH |
| L188 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L188 | `0.602 倍` | multiple | 0.602 | 0.6020 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.pb.peer_median` | EXACT_MATCH |
| L189 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_mid_pct` | EXACT_MATCH |
| L189 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_range_pct[0]` | EXACT_MATCH |
| L189 | `11%` | pct | 11 | 11.0000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_range_pct[1]` | EXACT_MATCH |
| L189 | `9.33%` | pct | 9.33 | 9.3300 | 0.0000 | `report_metrics::valuation_anchor.roe_9m26_pct` | EXACT_MATCH |
| L189 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L189 | `31.9%` | pct | 31.9 | 31.9000 | 0.0000 | `report_metrics::valuation_anchor.market_discount_to_fair_pb_pct` | EXACT_MATCH |
| L189 | `0.889 倍` | multiple | 0.889 | 0.8890 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_9m26_x` | EXACT_MATCH |
| L189 | `0.858 倍` | multiple | 0.858 | 0.8580 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_ttm_x` | EXACT_MATCH |
| L189 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L189 | `0.889 倍` | multiple | 0.889 | 0.8890 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_9m26_x` | EXACT_MATCH |
| L189 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `report_metrics::valuation_anchor.market_pb_to_fair_pb_x` | EXACT_MATCH |
| L190 | `+2.8%` | pct | 2.8 | 2.8000 | 0.0000 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | EXACT_MATCH |
| L190 | `-17.7%` | pct | -17.7 | -17.7000 | 0.0000 | `report_metrics::scenarios_hkd.bear.upside_pct` | EXACT_MATCH |
| L190 | `+18.5%` | pct | 18.5 | 18.5000 | 0.0000 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | EXACT_MATCH |
| L190 | `0.50 倍` | multiple | 0.5 | 0.5000 | 0.0000 | `report_metrics::scenarios_hkd.bear.pb_x` | EXACT_MATCH |
| L190 | `0.72 倍` | multiple | 0.72 | 0.7200 | 0.0000 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | EXACT_MATCH |
| L190 | `0.722 倍` | multiple | 0.722 | 0.7200 | 0.0020 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | EXACT_MATCH |
| L199 | `1,000 億元` | amount_yi | 1000 | 1000.0000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.a_share_private_placement_plan.max_proceeds_rmb_million`（原表×1000000→億） | EXACT_MATCH |
| L200 | `1,000 億元` | amount_yi | 1000 | 1000.0000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.a_share_private_placement_plan.max_proceeds_rmb_million`（原表×1000000→億） | EXACT_MATCH |
| L200 | `0.843 倍` | multiple | 0.843 | 0.8430 | 0.0000 | `report_metrics::market_and_placement.placement_pb_x` | EXACT_MATCH |
| L201 | `-0.44%` | pct | -0.44 | -0.4400 | 0.0000 | `report_metrics::market_and_placement.bvps_dilution_pct` | EXACT_MATCH |
| L201 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L203 | `61.6 億美元` | amount_yi | 61.6 | 61.6000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.capital_instruments_q3_events.usd_perpetual_redeemed_sep_2026_usd_m`（原表×1000000→億） | EXACT_MATCH |
| L206 | `19.74%` | pct | 19.74 | 19.7400 | 0.0000 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | EXACT_MATCH |
| L206 | `0.54%` | pct | 0.54 | 0.5400 | 0.0000 | `report_metrics::forensic_key_ratios.std_bank_proportional_assets_share_pct` | EXACT_MATCH |
| L209 | `3,007.0 億元` | amount_yi | 3007 | 3007.0000 | 0.0000 | `raw_extracted::periods[2026H1].notes.huijin_deposits`（原表×1000000→億） | EXACT_MATCH |
| L215 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L217 | `+2.8%` | pct | 2.8 | 2.8000 | 0.0000 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | EXACT_MATCH |
| L217 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L223 | `1.25%` | pct | 1.25 | 1.2500 | 0.0000 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L224 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L224 | `+8.77%` | pct | 8.77 | 8.7700 | 0.0000 | `report_metrics::capital_and_tlac.rwa_yoy_pct` | EXACT_MATCH |
| L224 | `8.0%` | pct | 8 | 7.9900 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2026Q3_vs_2025Q3.operating_profit` | EXACT_MATCH |
| L225 | `4.71%` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L225 | `1.28%` | pct | 1.28 | 1.2700 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L225 | `5.2%` | pct | 5.2 | 5.2000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.true_ibd_ratio_pct` | EXACT_MATCH |
| L225 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L240 | `1,000 億元` | amount_yi | 1000 | 1000.0000 | 0.0000 | `raw_extracted::periods[2026Q3].notes.a_share_private_placement_plan.max_proceeds_rmb_million`（原表×1000000→億） | EXACT_MATCH |
| L240 | `+8.03%` | pct | 8.03 | 8.0300 | 0.0000 | `report_metrics::forensic_key_ratios.q3_ecl_yoy_pct` | EXACT_MATCH |
| L240 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L244 | `1.26%` | pct | 1.26 | 1.2700 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L245 | `+8.03%` | pct | 8.03 | 8.0300 | 0.0000 | `report_metrics::forensic_key_ratios.q3_ecl_yoy_pct` | EXACT_MATCH |
| L247 | `96.23%` | pct | 96.23 | 96.2300 | 0.0000 | `report_metrics::forensic_key_ratios.parent_assets_share_pct` | EXACT_MATCH |
| L248 | `99.40%` | pct | 99.4 | 99.4000 | 0.0000 | `report_metrics::forensic_key_ratios.cet1_purity_pct` | EXACT_MATCH |
| L248 | `13.40%` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L248 | `6.44%` | pct | 6.44 | 6.4400 | 0.0000 | `report_metrics::capital_and_tlac.organic_cet1_growth_pct` | EXACT_MATCH |
| L248 | `8.77%` | pct | 8.77 | 8.7700 | 0.0000 | `report_metrics::capital_and_tlac.rwa_yoy_pct` | EXACT_MATCH |
| L248 | `17.95 倍` | multiple | 17.95 | 17.9500 | 0.0000 | `report_metrics::forensic_key_ratios.parent_retained_earnings_div_cover_x` | EXACT_MATCH |
| L257 | `-17.7%` | pct | -17.7 | -17.7000 | 0.0000 | `report_metrics::scenarios_hkd.bear.upside_pct` | EXACT_MATCH |
| L257 | `1.25%` | pct | 1.25 | 1.2500 | 0.0000 | `verified_metrics::standalone_quarters_verified[2025Q3_standalone].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L257 | `0.50 倍` | multiple | 0.5 | 0.5000 | 0.0000 | `report_metrics::scenarios_hkd.bear.pb_x` | EXACT_MATCH |
| L258 | `+2.8%` | pct | 2.8 | 2.8000 | 0.0000 | `report_metrics::scenarios_hkd.base.upside_mid_pct` | EXACT_MATCH |
| L258 | `1.27%` | pct | 1.27 | 1.2700 | 0.0000 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L259 | `+18.5%` | pct | 18.5 | 18.5000 | 0.0000 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | EXACT_MATCH |
| L259 | `0.72 倍` | multiple | 0.72 | 0.7200 | 0.0000 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | EXACT_MATCH |
| L259 | `0.722 倍` | multiple | 0.722 | 0.7200 | 0.0020 | `report_metrics::scenarios_hkd.bull.pb_mid_x` | EXACT_MATCH |
| L261 | `10.5%` | pct | 10.5 | 10.5000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_mid_pct` | EXACT_MATCH |
| L261 | `10%` | pct | 10 | 10.0000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_range_pct[0]` | EXACT_MATCH |
| L261 | `11%` | pct | 11 | 11.0000 | 0.0000 | `report_metrics::valuation_anchor.cost_of_equity_range_pct[1]` | EXACT_MATCH |
| L261 | `9.33%` | pct | 9.33 | 9.3300 | 0.0000 | `report_metrics::valuation_anchor.roe_9m26_pct` | EXACT_MATCH |
| L261 | `9.01%` | pct | 9.01 | 9.0100 | 0.0000 | `verified_metrics::market_valuation.target_quote.roe_pct` | EXACT_MATCH |
| L261 | `31.9%` | pct | 31.9 | 31.9000 | 0.0000 | `report_metrics::valuation_anchor.market_discount_to_fair_pb_pct` | EXACT_MATCH |
| L261 | `0.889 倍` | multiple | 0.889 | 0.8890 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_9m26_x` | EXACT_MATCH |
| L261 | `0.858 倍` | multiple | 0.858 | 0.8580 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_ttm_x` | EXACT_MATCH |
| L261 | `0.605 倍` | multiple | 0.605 | 0.6050 | 0.0000 | `verified_metrics::market_valuation.target_quote.pb` | EXACT_MATCH |
| L261 | `0.889 倍` | multiple | 0.889 | 0.8890 | 0.0000 | `report_metrics::valuation_anchor.fair_pb_zero_growth_9m26_x` | EXACT_MATCH |
| L261 | `0.68 倍` | multiple | 0.68 | 0.6800 | 0.0000 | `report_metrics::valuation_anchor.market_pb_to_fair_pb_x` | EXACT_MATCH |
| L284 | `22.50%` | pct | 22.5 | 22.5000 | 0.0000 | `report_metrics::capital_and_tlac.tlac_2028_floor_pct` | EXACT_MATCH |
| L290 | `0.01%` | pct | 0.01 | 0.0000 | 0.0100 | `verified_metrics::periods_verified[2024FY].ratios.other_income_share_of_op_pct` | EXACT_MATCH |
| L0 | `income_mix:利息淨收入[0]=6374.05` | amount_yi | 6374.05 | 6374.0500 | 0.0000 | `raw_extracted::periods[2024FY].income_statement.net_interest_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:利息淨收入[1]=6351.26` | amount_yi | 6351.26 | 6351.2600 | 0.0000 | `raw_extracted::periods[2025FY].income_statement.net_interest_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:利息淨收入[2]=5190.54` | amount_yi | 5190.54 | 5190.5400 | 0.0000 | `raw_extracted::periods[2026Q3].income_statement.net_interest_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:手續費及佣金淨收入[0]=1093.97` | amount_yi | 1093.97 | 1093.9700 | 0.0000 | `raw_extracted::periods[2024FY].income_statement.net_fee_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:手續費及佣金淨收入[1]=1111.71` | amount_yi | 1111.71 | 1111.7100 | 0.0000 | `raw_extracted::periods[2025FY].income_statement.net_fee_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:手續費及佣金淨收入[2]=922.8` | amount_yi | 922.8 | 922.8000 | 0.0000 | `raw_extracted::periods[2026Q3].income_statement.net_fee_income`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:金融投資淨收益[0]=229.61` | amount_yi | 229.61 | 229.6100 | 0.0000 | `raw_extracted::periods[2024FY].income_statement.net_financial_investment_gains`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:金融投資淨收益[1]=348.06` | amount_yi | 348.06 | 348.0600 | 0.0000 | `raw_extracted::periods[2025FY].income_statement.net_financial_investment_gains`（原表×1000000→億） | EXACT_MATCH |
| L0 | `income_mix:金融投資淨收益[2]=462.33` | amount_yi | 462.33 | 462.3300 | 0.0000 | `raw_extracted::periods[2026Q3].income_statement.net_financial_investment_gains`（原表×1000000→億） | EXACT_MATCH |
| L0 | `nim_profit:淨息差（%）[0]=2.11` | pct | 2.11 | 2.1100 | 0.0000 | `verified_metrics::meta.historical_5y_summary.2021FY.nim_pct` | EXACT_MATCH |
| L0 | `nim_profit:淨息差（%）[1]=1.92` | pct | 1.92 | 1.9200 | 0.0000 | `verified_metrics::meta.historical_5y_summary.2021FY.nis_pct` | EXACT_MATCH |
| L0 | `nim_profit:淨息差（%）[2]=1.61` | pct | 1.61 | 1.6100 | 0.0000 | `verified_metrics::meta.historical_5y_summary.2023FY.nim_pct` | EXACT_MATCH |
| L0 | `nim_profit:淨息差（%）[3]=1.42` | pct | 1.42 | 1.4200 | 0.0000 | `verified_metrics::meta.historical_5y_summary.2021FY.npl_ratio_pct` | EXACT_MATCH |
| L0 | `nim_profit:淨息差（%）[4]=1.28` | pct | 1.28 | 1.2700 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L0 | `nim_profit:營業收入（億元）[3]=7861.26` | amount_yi | 7861.26 | 7861.2600 | 0.0000 | `verified_metrics::periods_verified[2024FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `nim_profit:營業收入（億元）[4]=8013.95` | amount_yi | 8013.95 | 8013.9500 | 0.0000 | `verified_metrics::periods_verified[2025FY].scale_yi.revenue` | EXACT_MATCH |
| L0 | `nim_profit:營業收入（億元）[5]=6671.37` | amount_yi | 6671.37 | 6671.3700 | 0.0000 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | EXACT_MATCH |
| L0 | `nim_profit:歸母淨利潤（億元）[3]=3658.63` | amount_yi | 3658.63 | 3658.6300 | 0.0000 | `verified_metrics::periods_verified[2024FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `nim_profit:歸母淨利潤（億元）[4]=3685.62` | amount_yi | 3685.62 | 3685.6200 | 0.0000 | `verified_metrics::periods_verified[2025FY].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `nim_profit:歸母淨利潤（億元）[5]=2856.4` | amount_yi | 2856.4 | 2856.4000 | 0.0000 | `verified_metrics::periods_verified[2026Q3].scale_yi.net_profit_parent` | EXACT_MATCH |
| L0 | `asset_quality:2024 年末[2]=0.73` | pct | 0.73 | 0.7400 | 0.0100 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.net_profit_parent` | EXACT_MATCH |
| L0 | `asset_quality:2024 年末[4]=4.99` | pct | 4.99 | 5.0000 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_count` | EXACT_MATCH |
| L0 | `asset_quality:2025 年末[0]=1.31` | pct | 1.31 | 1.3200 | 0.0100 | `verified_metrics::cross_period_deltas.sequential_bs_pct.2026Q3_vs_2026H1_BS.total_assets` | EXACT_MATCH |
| L0 | `asset_quality:2025 年末[1]=1.36` | pct | 1.36 | 1.3600 | 0.0000 | `verified_metrics::meta.historical_5y_summary.2023FY.npl_ratio_pct` | EXACT_MATCH |
| L0 | `asset_quality:2026 年中[1]=1.26` | pct | 1.26 | 1.2700 | 0.0100 | `verified_metrics::periods_verified[2026Q3].ratios.investment_income_share_of_op_pct` | EXACT_MATCH |
| L0 | `capital_cet1:核心一級資本充足率（CET1）[3]=13.07` | pct | 13.07 | 13.0700 | 0.0000 | `report_metrics::capital_and_tlac.cet1_pre_pct` | EXACT_MATCH |
| L0 | `capital_cet1:核心一級資本充足率（CET1）[4]=13.4` | pct | 13.4 | 13.4000 | 0.0000 | `report_metrics::capital_and_tlac.cet1_post_pct` | EXACT_MATCH |
| L0 | `capital_cet1:總資本充足率（CAR）[3]=18.5` | pct | 18.5 | 18.5000 | 0.0000 | `report_metrics::scenarios_hkd.bull.upside_mid_pct` | EXACT_MATCH |
| L0 | `capital_cet1:總資本充足率（CAR）[4]=18.83` | pct | 18.83 | 18.8300 | 0.0000 | `report_metrics::capital_and_tlac.car_post_pct` | EXACT_MATCH |
| L0 | `peer_valuation:市賬率（倍）[4]=0.553` | pct | 0.553 | 0.5600 | 0.0070 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.operating_profit` | EXACT_MATCH |
| L0 | `peer_valuation:市賬率（倍）[5]=0.531` | pct | 0.531 | 0.5400 | 0.0090 | `report_metrics::forensic_key_ratios.std_bank_proportional_assets_share_pct` | EXACT_MATCH |
| L0 | `peer_valuation:股息率（%）[0]=4.71` | pct | 4.71 | 4.7100 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.target_value` | EXACT_MATCH |
| L0 | `peer_valuation:股息率（%）[1]=4.52` | pct | 4.52 | 4.5200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L0 | `peer_valuation:股息率（%）[3]=4.53` | pct | 4.53 | 4.5200 | 0.0100 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L0 | `peer_valuation:股息率（%）[4]=4.52` | pct | 4.52 | 4.5200 | 0.0000 | `verified_metrics::market_valuation.peer_comparison.metrics.dividend_yield_pct.peer_median` | EXACT_MATCH |
| L28 | `6,671.4 億元` | amount_yi | 6671.4 | 6671.3700 | 0.0300 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L43 | `31%` | pct | 31 | 31.2100 | 0.2100 | `report_metrics::market_and_placement.ah_premium_pct` | ROUNDED_MATCH |
| L78 | `5,190.5 億元` | amount_yi | 5190.5 | 5190.5400 | 0.0400 | `raw_extracted::periods[2026Q3].income_statement.net_interest_income`（原表×1000000→億） | ROUNDED_MATCH |
| L91 | `6,671.4 億元` | amount_yi | 6671.4 | 6671.3700 | 0.0300 | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` | ROUNDED_MATCH |
| L91 | `2,209.7 億元` | amount_yi | 2209.7 | 2209.7400 | 0.0400 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.revenue` | ROUNDED_MATCH |
| L91 | `1,119.6 億元` | amount_yi | 1119.6 | 1119.5800 | 0.0200 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone].scale_yi.net_profit_parent` | ROUNDED_MATCH |
| L102 | `-9.6 億元` | amount_yi | -9.6 | -9.6200 | 0.0200 | `raw_extracted::periods[2026Q3].notes.standalone_q3_2026_reported.net_trading_income`（原表×1000000→億） | ROUNDED_MATCH |
| L102 | `197.8 億元` | amount_yi | 197.8 | 197.8400 | 0.0400 | `raw_extracted::periods[2026Q3].notes.standalone_q3_2026_reported.net_financial_investment_gains`（原表×1000000→億） | ROUNDED_MATCH |
| L104 | `2%` | pct | 2 | 1.9400 | 0.0600 | `verified_metrics::cross_period_deltas.yoy_flow_pct.2025FY_vs_2024FY.revenue` | ROUNDED_MATCH |
| L104 | `3%` | pct | 3 | 2.9200 | 0.0800 | `verified_metrics::meta.historical_5y_summary.2021FY.loan_loss_reserve_ratio_pct` | ROUNDED_MATCH |
| L113 | `320.7 億元` | amount_yi | 320.7 | 320.6700 | 0.0300 | `raw_extracted::periods[2026H1].bank_metrics.credit_card_npl`（原表×1000000→億） | ROUNDED_MATCH |
| L115 | `5,126.2 億元` | amount_yi | 5126.2 | 5126.2300 | 0.0300 | `raw_extracted::periods[2026H1].bank_metrics.overdue_loans_total`（原表×1000000→億） | ROUNDED_MATCH |
| L127 | `221.3 億元` | amount_yi | 221.3 | -221.3300 | 0.0300 | `raw_extracted::periods[2025Q3].notes.standalone_q3_2025_reported.ecl_charge`（原表×1000000→億） | ROUNDED_MATCH |
| L148 | `1.5%` | pct | 1.5 | 1.5400 | 0.0400 | `verified_metrics::periods_verified[2025H1].ratios.investment_income_share_of_op_pct` | ROUNDED_MATCH |
| L152 | `2,468.7 億元` | amount_yi | 2468.7 | -2468.7400 | 0.0400 | `raw_extracted::periods[2025FY].income_statement.operating_expenses`（原表×1000000→億） | ROUNDED_MATCH |
| L152 | `31%` | pct | 31 | 31.2100 | 0.2100 | `report_metrics::market_and_placement.ah_premium_pct` | ROUNDED_MATCH |
| L159 | `31%` | pct | 31 | 31.2100 | 0.2100 | `report_metrics::market_and_placement.ah_premium_pct` | ROUNDED_MATCH |
| L159 | `18 倍` | multiple | 18 | 17.9500 | 0.0500 | `report_metrics::forensic_key_ratios.parent_retained_earnings_div_cover_x` | ROUNDED_MATCH |
| L161 | `3,522.7 億元` | amount_yi | 3522.7 | 3522.6600 | 0.0400 | `raw_extracted::periods[2025FY].parent_income_statement.net_profit`（原表×1000000→億） | ROUNDED_MATCH |
| L161 | `1,105.9 億元` | amount_yi | 1105.9 | 1105.9300 | 0.0300 | `raw_extracted::periods[2025FY].bank_metrics.ordinary_dividend_total`（原表×1000000→億） | ROUNDED_MATCH |
| L161 | `19,852.0 億元` | amount_yi | 19852 | 19852.0200 | 0.0200 | `raw_extracted::periods[2025FY].parent_balance_sheet.retained_earnings`（原表×1000000→億） | ROUNDED_MATCH |
| L163 | `31%` | pct | 31 | 31.2100 | 0.2100 | `report_metrics::market_and_placement.ah_premium_pct` | ROUNDED_MATCH |
| L165 | `20%` | pct | 20 | 19.7400 | 0.2600 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | ROUNDED_MATCH |
| L197 | `20%` | pct | 20 | 19.7400 | 0.2600 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | ROUNDED_MATCH |
| L205 | `20%` | pct | 20 | 19.7400 | 0.2600 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | ROUNDED_MATCH |
| L206 | `307.1 億元` | amount_yi | 307.1 | 307.0700 | 0.0300 | `raw_extracted::periods[2026H1].notes.standard_bank_carrying`（原表×1000000→億） | ROUNDED_MATCH |
| L206 | `20%` | pct | 20 | 19.7400 | 0.2600 | `report_metrics::forensic_key_ratios.std_bank_stake_pct` | ROUNDED_MATCH |
| L209 | `86 億元` | amount_yi | 86 | 85.6000 | 0.4000 | `raw_extracted::periods[2026Q3].balance_sheet.deferred_tax_liabilities`（原表×1000000→億） | ROUNDED_MATCH |
| L209 | `100 億元` | amount_yi | 100 | 100.1200 | 0.1200 | `raw_extracted::periods[2026H1].income_statement.net_trading_income`（原表×1000000→億） | ROUNDED_MATCH |

## 三、底稿 JSON 未收錄項目（`UNMATCHED` — 須由審計核對附註／外部來源／情景假設）

| 行號 | 報告原文 | 類別 | 數值 | 上下文 |
|---:|---|---|---:|---|
| L22 | `+9.64%` | pct | 9.64 | > - **① 核心理由**：2026 年前九個月利息淨收入強彈 +9.64% 帶動營收加速，加上 2026 年 12 月 24 日千億元溢 |
| L24 | `210%` | pct | 210 | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 210% 以上且股價回調 |
| L24 | `200%` | pct | 200 | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 210% 以上且股價回調 |
| L24 | `90%` | pct | 90 | > - **③ 什麼會改變看法**：若 2026 全年年報顯示個人房貸不良率守穩 1.50% 以內、撥備覆蓋率維持 210% 以上且股價回調 |
| L36 | `211.64%` | pct | 211.64 | value: 1.29% ／ 211.64% |
| L37 | `5.37%` | pct | 5.37 | sub: 整體微降，但房貸不良升至 1.29%、信用卡 5.37% |
| L62 | `211.64%` | pct | 211.64 | def: 銀行提前存起來準備用來填補壞賬的「儲備金」，相當於現有壞賬的幾倍（211.64% 即存了 2.12 倍儲備金），越厚越穩。 |
| L62 | `2.12 倍` | multiple | 2.12 | def: 銀行提前存起來準備用來填補壞賬的「儲備金」，相當於現有壞賬的幾倍（211.64% 即存了 2.12 倍儲備金），越厚越穩。 |
| L64 | `100%` | pct | 100 | def: 逾期超過 90 天的貸款除以帳面承認的不良貸款；低於 100% 代表銀行對壞賬認定較嚴格，沒有把壞賬藏起來。 |
| L78 | `77.80%` | pct | 77.8 | 中國工商銀行不是高成長科技股，而是一部體量高達 **57.82 萬億元**（截至 2026 年 9 月底）的國家級金融基礎設施。它的核心商業 |
| L78 | `13.83%` | pct | 13.83 | 中國工商銀行不是高成長科技股，而是一部體量高達 **57.82 萬億元**（截至 2026 年 9 月底）的國家級金融基礎設施。它的核心商業 |
| L78 | `8.37%` | pct | 8.37 | 中國工商銀行不是高成長科技股，而是一部體量高達 **57.82 萬億元**（截至 2026 年 9 月底）的國家級金融基礎設施。它的核心商業 |
| L80 | `27.73%` | pct | 27.73 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `+63.94%` | pct | 63.94 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `+34.73%` | pct | 34.73 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `28.99%` | pct | 28.99 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `32.98%` | pct | 32.98 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `72.29%` | pct | 72.29 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L80 | `88.86%` | pct | 88.86 | 然而，若穿透資產負債表的結構變化，會發現工行這部龐大機器的「生財重心」正在悄然轉移。從 2024 年末至 2026 年 9 月底，工行總資產 |
| L82 | `39.10%` | pct | 39.1 | 負債端同樣出現結構性警訊。大行最珍貴的護城河是幾乎免息的活期存款，但工行**活期存款佔比已連續三期下滑 2.72 個百分點**（由 2024 |
| L82 | `36.38%` | pct | 36.38 | 負債端同樣出現結構性警訊。大行最珍貴的護城河是幾乎免息的活期存款，但工行**活期存款佔比已連續三期下滑 2.72 個百分點**（由 2024 |
| L82 | `61.84%` | pct | 61.84 | 負債端同樣出現結構性警訊。大行最珍貴的護城河是幾乎免息的活期存款，但工行**活期存款佔比已連續三期下滑 2.72 個百分點**（由 2024 |
| L82 | `+105.73%` | pct | 105.73 | 負債端同樣出現結構性警訊。大行最珍貴的護城河是幾乎免息的活期存款，但工行**活期存款佔比已連續三期下滑 2.72 個百分點**（由 2024 |
| L82 | `7.08%` | pct | 7.08 | 負債端同樣出現結構性警訊。大行最珍貴的護城河是幾乎免息的活期存款，但工行**活期存款佔比已連續三期下滑 2.72 個百分點**（由 2024 |
| L91 | `2.64%` | pct | 2.64 | 過去幾年內銀股飽受「息差單邊下滑、營收負增長」困擾，而工行在 2026 年交出了近年最紮實的主業反轉成績單。2026 年前九個月，工行實現營 |
| L91 | `+9.64%` | pct | 9.64 | 過去幾年內銀股飽受「息差單邊下滑、營收負增長」困擾，而工行在 2026 年交出了近年最紮實的主業反轉成績單。2026 年前九個月，工行實現營 |
| L91 | `25.14%` | pct | 25.14 | 過去幾年內銀股飽受「息差單邊下滑、營收負增長」困擾，而工行在 2026 年交出了近年最紮實的主業反轉成績單。2026 年前九個月，工行實現營 |
| L96 | `+9.64%` | pct | 9.64 | \| ├ 利息淨收入 \| 6,374.1 \| 6,351.3 \| 4,734.2 \| 5,190.5 \| +9.64% \| |
| L98 | `+26.50%` | pct | 26.5 | \| └ 金融投資與交易淨收益合計 \| 424.0 \| 533.2 \| 437.0 \| 552.8 \| +26.50% \| |
| L102 | `34.5 億元` | amount_yi | 34.5 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L102 | `190.2 億元` | amount_yi | 190.2 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L102 | `108.1 億元` | amount_yi | 108.1 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L102 | `-60.9 億元` | amount_yi | -60.9 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L102 | `-3.37%` | pct | -3.37 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L102 | `+101.16%` | pct | 101.16 | 但法證穿透也發現一個必須高度留意的「盈利水分警訊」（對應銀行業非息收益核查紅旗）：原本應當「持有到期收息」的攤餘成本債券（AC 債券），其提 |
| L104 | `200 億元` | amount_yi | 200 | 以張氏四段論客觀定性：這並非違規造假——在 **13.78 萬億元**龐大國債底倉中，百億元級收益僅對應約 2%–3% 本金的久期輪換，屬大 |
| L104 | `750.2 億元` | amount_yi | 750.2 | 以張氏四段論客觀定性：這並非違規造假——在 **13.78 萬億元**龐大國債底倉中，百億元級收益僅對應約 2%–3% 本金的久期輪換，屬大 |
| L113 | `2.30%` | pct | 2.3 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L113 | `+19.39%` | pct | 19.39 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L113 | `3.50%` | pct | 3.5 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L113 | `5.37%` | pct | 5.37 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L113 | `14.39%` | pct | 14.39 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L113 | `6.27%` | pct | 6.27 | 讀銀行財報最容易掉進的陷阱，就是只看「整體不良貸款率」。表面上，工行不良率從 2024 年末 **1.34%** 連續降至 2025 年末  |
| L115 | `+25.90%` | pct | 25.9 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L115 | `100%` | pct | 100 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L115 | `74.94%` | pct | 74.94 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L115 | `84.64%` | pct | 84.64 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L115 | `33.90%` | pct | 33.9 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L115 | `29.15%` | pct | 29.15 | 更值得警惕的是多項「前瞻預警指標」同步走弱（截至 2026 年中，三季報未披露細項）：總逾期貸款升至 **5,126.2 億元**（逾期率  |
| L120 | `2.68%` | pct | 2.68 | \| 境內房地產不良率（佔總貸款 2.68%） \| 4.99% \| 5.39% \| 6.27% \| 本期未披露 \| 持續惡化 \| |
| L120 | `5.39%` | pct | 5.39 | \| 境內房地產不良率（佔總貸款 2.68%） \| 4.99% \| 5.39% \| 6.27% \| 本期未披露 \| 持續惡化 \| |
| L120 | `6.27%` | pct | 6.27 | \| 境內房地產不良率（佔總貸款 2.68%） \| 4.99% \| 5.39% \| 6.27% \| 本期未披露 \| 持續惡化 \| |
| L122 | `3.50%` | pct | 3.5 | \| 信用卡透支不良率 \| 3.50% \| 4.61% \| 5.37% \| 本期未披露 \| 高位承壓 \| |
| L122 | `5.37%` | pct | 5.37 | \| 信用卡透支不良率 \| 3.50% \| 4.61% \| 5.37% \| 本期未披露 \| 高位承壓 \| |
| L123 | `74.94%` | pct | 74.94 | \| 逾期 90 天以上／不良偏離度 \| 74.94% \| 83.31% \| 84.64% \| 本期未披露 \| 守住紅線但收窄 \ |
| L123 | `83.31%` | pct | 83.31 | \| 逾期 90 天以上／不良偏離度 \| 74.94% \| 83.31% \| 84.64% \| 本期未披露 \| 守住紅線但收窄 \ |
| L123 | `84.64%` | pct | 84.64 | \| 逾期 90 天以上／不良偏離度 \| 74.94% \| 83.31% \| 84.64% \| 本期未披露 \| 守住紅線但收窄 \ |
| L124 | `214.91%` | pct | 214.91 | \| 撥備覆蓋率 \| 214.91% \| 213.60% \| 217.58% \| 211.64% \| 第三季環比降 5.94pp  |
| L124 | `213.60%` | pct | 213.6 | \| 撥備覆蓋率 \| 214.91% \| 213.60% \| 217.58% \| 211.64% \| 第三季環比降 5.94pp  |
| L124 | `217.58%` | pct | 217.58 | \| 撥備覆蓋率 \| 214.91% \| 213.60% \| 217.58% \| 211.64% \| 第三季環比降 5.94pp  |
| L124 | `211.64%` | pct | 211.64 | \| 撥備覆蓋率 \| 214.91% \| 213.60% \| 217.58% \| 211.64% \| 第三季環比降 5.94pp  |
| L124 | `5.94pp` | pct | 5.94 | \| 撥備覆蓋率 \| 214.91% \| 213.60% \| 217.58% \| 211.64% \| 第三季環比降 5.94pp  |
| L127 | `+494.4 億元` | amount_yi | 494.4 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `1,638.2 億元` | amount_yi | 1638.2 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `139.8 億元` | amount_yi | 139.8 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `8,820.7 億元` | amount_yi | 8820.7 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `247.6 億元` | amount_yi | 247.6 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `211.64%` | pct | 211.64 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `217.58%` | pct | 217.58 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `2.68%` | pct | 2.68 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `211.64%` | pct | 211.64 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `198.30%` | pct | 198.3 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `200.11%` | pct | 200.11 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `204.74%` | pct | 204.74 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L127 | `210%` | pct | 210 | 那麼，工行第三季歸母淨利大增 **+9.97%**，究竟有沒有靠「少提撥備粉飾利潤」？透過準備三路交叉核驗，真相必須一分為二：一方面，202 |
| L134 | `6.27%` | pct | 6.27 | body: 房地產不良率 6.27%（佔比 2.68% 尚可控），但個人房貸（1.29%）與信用卡（5.37%）不良加速暴露，關注類遷徙率跳 |
| L134 | `2.68%` | pct | 2.68 | body: 房地產不良率 6.27%（佔比 2.68% 尚可控），但個人房貸（1.29%）與信用卡（5.37%）不良加速暴露，關注類遷徙率跳 |
| L134 | `5.37%` | pct | 5.37 | body: 房地產不良率 6.27%（佔比 2.68% 尚可控），但個人房貸（1.29%）與信用卡（5.37%）不良加速暴露，關注類遷徙率跳 |
| L134 | `29.15%` | pct | 29.15 | body: 房地產不良率 6.27%（佔比 2.68% 尚可控），但個人房貸（1.29%）與信用卡（5.37%）不良加速暴露，關注類遷徙率跳 |
| L137 | `1,638 億元` | amount_yi | 1638 | body: 第三季減值同比多提 +8.03% 破除惡意少提疑慮，但核銷年化逾 1,638 億元令覆蓋率環比降 5.94pp 至 211.64 |
| L137 | `5.94pp` | pct | 5.94 | body: 第三季減值同比多提 +8.03% 破除惡意少提疑慮，但核銷年化逾 1,638 億元令覆蓋率環比降 5.94pp 至 211.64 |
| L137 | `211.64%` | pct | 211.64 | body: 第三季減值同比多提 +8.03% 破除惡意少提疑慮，但核銷年化逾 1,638 億元令覆蓋率環比降 5.94pp 至 211.64 |
| L140 | `88.86%` | pct | 88.86 | body: 88.86% 屬低違約主權債，但連續兩年上半年賣出 AC 債券獲利破百億、交易盤第三季轉虧，顯示非息收入對債牛高度敏感。 |
| L146 | `2,477 億元` | amount_yi | 2477 | > 2026 年 12 月 24 日落地的 1,000 億元溢價定增，把工行核心應急本錢由 13.07% 靜態拉升至 13.40%（超 20 |
| L148 | `14.27%` | pct | 14.27 | 對銀行而言，資本充足率就是遇上金融風暴時的「應急本錢」。截至 2026 年 9 月底，工行核心一級資本充足率（CET1）已從 2024 年末 |
| L150 | `238.3 億元` | amount_yi | 238.3 | 所幸期後迎來決定性補給：2026 年 12 月 24 日，工行順利完成 **1,000 億元** A 股定增（詳見第 8 章），全部用於補充 |
| L150 | `14.39%` | pct | 14.39 | 所幸期後迎來決定性補給：2026 年 12 月 24 日，工行順利完成 **1,000 億元** A 股定增（詳見第 8 章），全部用於補充 |
| L150 | `138.88%` | pct | 138.88 | 所幸期後迎來決定性補給：2026 年 12 月 24 日，工行順利完成 **1,000 億元** A 股定增（詳見第 8 章），全部用於補充 |
| L150 | `128.51%` | pct | 128.51 | 所幸期後迎來決定性補給：2026 年 12 月 24 日，工行順利完成 **1,000 億元** A 股定增（詳見第 8 章），全部用於補充 |
| L150 | `100%` | pct | 100 | 所幸期後迎來決定性補給：2026 年 12 月 24 日，工行順利完成 **1,000 億元** A 股定增（詳見第 8 章），全部用於補充 |
| L152 | `2,476.5 億元` | amount_yi | 2476.5 | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ROE）能守在 ** |
| L152 | `12.02%` | pct | 12.02 | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ROE）能守在 ** |
| L152 | `20.50%` | pct | 20.5 | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ROE）能守在 ** |
| L152 | `12.67 倍` | multiple | 12.67 | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ROE）能守在 ** |
| L152 | `13.52 倍` | multiple | 13.52 | 但從長遠視角看，投資者不能只靠一次注資就高枕無憂。依銀行業杜邦拆解（總資產收益率 × 槓桿乘數），工行近兩年股本回報率（ROE）能守在 ** |
| L161 | `117.6 億元` | amount_yi | 117.6 | 銀行業現金流量表受存貸款與同業往來巨幅擺動影響，不能照搬製造業「自由現金流」口徑，評估分紅安全性的真正尺子是**母行盈利造血能力、留存利潤厚 |
| L161 | `95.58%` | pct | 95.58 | 銀行業現金流量表受存貸款與同業往來巨幅擺動影響，不能照搬製造業「自由現金流」口徑，評估分紅安全性的真正尺子是**母行盈利造血能力、留存利潤厚 |
| L163 | `30.0%` | pct | 30 | 分紅紀錄與股東回報紀律堪稱國有大行標桿。2021 至 2025 年，工行連續五年將年度現金派息率精準鎖定在 **30.0%**，每 10 股 |
| L165 | `+12.5 億元` | amount_yi | 12.5 | 以 2026 年 12 月 29 日 H 股收市價 **7.985 港元**及過去十二個月每股派息 **0.32 元**計算，工行稅前股息率 |
| L180 | `211.64%` | pct | 211.64 | \| **工商銀行（01398.HK）** \| **7.985** \| **0.605** \| **6.71** \| **6.25* |
| L181 | `233.21%` | pct | 233.21 | \| 建設銀行（00939.HK） \| 10.500 \| 0.636 \| 6.95 \| 6.31 \| 4.52% \| 9.36% |
| L182 | `4.35%` | pct | 4.35 | \| 農業銀行（01288.HK） \| 7.025 \| 0.722 \| 7.39 \| 6.91 \| 4.35% \| 9.35%  |
| L182 | `289.13%` | pct | 289.13 | \| 農業銀行（01288.HK） \| 7.025 \| 0.722 \| 7.39 \| 6.91 \| 4.35% \| 9.35%  |
| L183 | `198.30%` | pct | 198.3 | \| 中國銀行（03988.HK） \| 6.125 \| 0.602 \| 7.29 \| 6.50 \| 4.53% \| 8.15%  |
| L184 | `7.68%` | pct | 7.68 | \| 交通銀行（03328.HK） \| 8.730 \| 0.553 \| 7.21 \| 6.69 \| 4.52% \| 7.68%  |
| L184 | `200.11%` | pct | 200.11 | \| 交通銀行（03328.HK） \| 8.730 \| 0.553 \| 7.21 \| 6.69 \| 4.52% \| 7.68%  |
| L185 | `7.61%` | pct | 7.61 | \| 郵儲銀行（01658.HK） \| 5.580 \| 0.531 \| 6.89 \| 6.44 \| 4.80% \| 7.61%  |
| L185 | `204.74%` | pct | 204.74 | \| 郵儲銀行（01658.HK） \| 5.580 \| 0.531 \| 6.89 \| 6.44 \| 4.80% \| 7.61%  |
| L188 | `211.64%` | pct | 211.64 | 1. **同業分位對比**：工行滾動市盈率（**6.71 倍**）與遠期市盈率（**6.25 倍**）雙雙處於六大行最低的 **0.0 百分 |
| L188 | `233.21%` | pct | 233.21 | 1. **同業分位對比**：工行滾動市盈率（**6.71 倍**）與遠期市盈率（**6.25 倍**）雙雙處於六大行最低的 **0.0 百分 |
| L188 | `289.13%` | pct | 289.13 | 1. **同業分位對比**：工行滾動市盈率（**6.71 倍**）與遠期市盈率（**6.25 倍**）雙雙處於六大行最低的 **0.0 百分 |
| L200 | `105.49 億股` | shares_yi | 105.49 | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 2.0%），工行於 |
| L200 | `700 億元` | amount_yi | 700 | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 2.0%），工行於 |
| L200 | `300 億元` | amount_yi | 300 | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 2.0%），工行於 |
| L200 | `7,800 億元` | amount_yi | 7800 | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 2.0%），工行於 |
| L200 | `+7.36%` | pct | 7.36 | - **現象與機理**：因應 2025 年 11 月升入全球系統重要性銀行第三組（2027 年起核心一級資本附加要求升至 2.0%），工行於 |
| L201 | `3,564.1 億股` | shares_yi | 3564.1 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L201 | `3,669.5 億股` | shares_yi | 3669.5 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L201 | `-2.87%` | pct | -2.87 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L201 | `33.79%` | pct | 33.79 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L201 | `32.26%` | pct | 32.26 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L201 | `66.05%` | pct | 66.05 | - **對投資者影響與定性**：總股本由 **3,564.1 億股**增至 **3,669.5 億股**，僅稀釋每股盈利 **-2.87%* |
| L203 | `2,300 億元` | amount_yi | 2300 | - **現象與機理**：工行趁境內低利率窗口，於 2026 年 7–12 月累計發行 **2,300 億元**二級資本債（12 月 3 日第 |
| L203 | `600 億元` | amount_yi | 600 | - **現象與機理**：工行趁境內低利率窗口，於 2026 年 7–12 月累計發行 **2,300 億元**二級資本債（12 月 3 日第 |
| L204 | `+48.27%` | pct | 48.27 | - **對投資者影響與定性**：解釋了三季末應付債券較 2024 年末大增 **+48.27%** 至 **3.01 萬億元**的盲評疑慮— |
| L209 | `215 億元` | amount_yi | 215 | - **現象與機理**：2026 年中中央匯金在工行的客戶存款半年大增 **+205.57%** 至 **3,007.0 億元**；工行亦配 |
| L209 | `29 億元` | amount_yi | 29 | - **現象與機理**：2026 年中中央匯金在工行的客戶存款半年大增 **+205.57%** 至 **3,007.0 億元**；工行亦配 |
| L209 | `80.9 億元` | amount_yi | 80.9 | - **現象與機理**：2026 年中中央匯金在工行的客戶存款半年大增 **+205.57%** 至 **3,007.0 億元**；工行亦配 |
| L209 | `+205.57%` | pct | 205.57 | - **現象與機理**：2026 年中中央匯金在工行的客戶存款半年大增 **+205.57%** 至 **3,007.0 億元**；工行亦配 |
| L221 | `211.64%` | pct | 211.64 | \| **撥備防線厚度（撥備覆蓋率／撥貸比）** \| 211.64% ／ 約 2.74% \| 年報覆蓋率跌破 **200%**，或撥貸比 |
| L221 | `200%` | pct | 200 | \| **撥備防線厚度（撥備覆蓋率／撥貸比）** \| 211.64% ／ 約 2.74% \| 年報覆蓋率跌破 **200%**，或撥貸比 |
| L221 | `2.50%` | pct | 2.5 | \| **撥備防線厚度（撥備覆蓋率／撥貸比）** \| 211.64% ／ 約 2.74% \| 年報覆蓋率跌破 **200%**，或撥貸比 |
| L222 | `84.64%` | pct | 84.64 | \| **零售與前瞻信貸風險（按揭不良／偏離度）** \| 按揭 1.29% ／ 偏離度 84.64% \| 按揭不良率突破 **1.50% |
| L222 | `90.0%` | pct | 90 | \| **零售與前瞻信貸風險（按揭不良／偏離度）** \| 按揭 1.29% ／ 偏離度 84.64% \| 按揭不良率突破 **1.50% |
| L223 | `108.1 億` | amount_yi | 108.1 | \| **盈利含金量（淨息差／AC 債券處置）** \| 淨息差 1.29% ／ 半年 108.1 億 \| 淨息差跌破 **1.25%** |
| L223 | `200 億` | amount_yi | 200 | \| **盈利含金量（淨息差／AC 債券處置）** \| 淨息差 1.29% ／ 半年 108.1 億 \| 淨息差跌破 **1.25%** |
| L223 | `30%` | pct | 30 | \| **盈利含金量（淨息差／AC 債券處置）** \| 淨息差 1.29% ／ 半年 108.1 億 \| 淨息差跌破 **1.25%** |
| L224 | `8.50%` | pct | 8.5 | \| **資本內生自律（核心資本與 RWA 增速）** \| 定增後 13.40% ／ RWA +8.77% \| RWA 增速持續 >8. |
| L225 | `210%` | pct | 210 | \| **高息安全邊際與基本面驗證（升級條件）** \| 0.605 倍 P/B ／ 股息率 4.71% \| 2026 年報按揭不良 ≤1 |
| L240 | `88.86%` | pct | 88.86 | - **解盲校正（+8.0 分 → 最終 69 分）**：上調源於 9M2026 淨息差企穩（1.29%）、第三季減值同比多提 +8.03% |
| L244 | `84.64%` | pct | 84.64 | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏離度 84.64%  |
| L244 | `100%` | pct | 100 | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏離度 84.64%  |
| L244 | `5.37%` | pct | 5.37 | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏離度 84.64%  |
| L244 | `6.27%` | pct | 6.27 | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏離度 84.64%  |
| L244 | `29.15%` | pct | 29.15 | \| 1. 底子（信貸資產質量） \| 13.0 \| 65.0 \| 表觀不良 1.29%、對公連降至 1.26%、偏離度 84.64%  |
| L245 | `494.4 億元` | amount_yi | 494.4 | \| 2. 防線（撥備與核銷排查） \| 13.5 \| 67.5 \| 覆蓋率 211.64% 優於中／交／郵儲、上半年 Stage 1  |
| L245 | `1,638.2 億元` | amount_yi | 1638.2 | \| 2. 防線（撥備與核銷排查） \| 13.5 \| 67.5 \| 覆蓋率 211.64% 優於中／交／郵儲、上半年 Stage 1  |
| L245 | `211.64%` | pct | 211.64 | \| 2. 防線（撥備與核銷排查） \| 13.5 \| 67.5 \| 覆蓋率 211.64% 優於中／交／郵儲、上半年 Stage 1  |
| L246 | `25.14%` | pct | 25.14 | \| 3. 面子（淨息差與盈利質量） \| 14.5 \| 72.5 \| 前九個月 NIM 企穩 1.29%、負債降本（-31 個基點）跑 |
| L247 | `138.88%` | pct | 138.88 | \| 4. 格局（資產負債與特許權） \| 13.5 \| 67.5 \| 全球最大銀行底盤、LCR 138.88%／NSFR 128.51 |
| L247 | `128.51%` | pct | 128.51 | \| 4. 格局（資產負債與特許權） \| 13.5 \| 67.5 \| 全球最大銀行底盤、LCR 138.88%／NSFR 128.51 |
| L247 | `36.38%` | pct | 36.38 | \| 4. 格局（資產負債與特許權） \| 13.5 \| 67.5 \| 全球最大銀行底盤、LCR 138.88%／NSFR 128.51 |
| L248 | `2,476.5 億元` | amount_yi | 2476.5 | \| 5. 風險（資本與 G-SIB 緩衝） \| 14.5 \| 72.5 \| CET1 純度 99.40%、定增後 13.40%（超底 |
| L258 | `210%` | pct | 210 | \| **基準情景** \| **0.60 – 0.65 倍** \| **7.89 – 8.54** \| **8.21** \| **+ |
| L285 | `100%` | pct | 100 | \| LCR / NSFR / CTI \| 流動性覆蓋率／淨穩定資金比例（監管底線均 100%）／成本收入比（營業費用 ÷ 營業收入）。  |
| L296 | `96.65%` | pct | 96.65 | - **本期未披露項目**：2026 第三季報未披露五級分類明細、逾期與重組貸款、房地產／個人住房／信用卡不良率、當期核銷轉出、AC 處置細 |
| L0 | `income_mix:淨交易及其他淨收入[0]=163.63` | amount_yi | 163.63 | charts_v1.json income_mix (淨交易及其他淨收入) |
| L0 | `income_mix:淨交易及其他淨收入[1]=202.92` | amount_yi | 202.92 | charts_v1.json income_mix (淨交易及其他淨收入) |
| L0 | `income_mix:淨交易及其他淨收入[2]=95.7` | amount_yi | 95.7 | charts_v1.json income_mix (淨交易及其他淨收入) |
| L0 | `nim_profit:營業收入（億元）[0]=8608.8` | amount_yi | 8608.8 | charts_v1.json nim_profit (營業收入（億元）) |
| L0 | `nim_profit:營業收入（億元）[1]=8423.52` | amount_yi | 8423.52 | charts_v1.json nim_profit (營業收入（億元）) |
| L0 | `nim_profit:營業收入（億元）[2]=8064.58` | amount_yi | 8064.58 | charts_v1.json nim_profit (營業收入（億元）) |
| L0 | `nim_profit:歸母淨利潤（億元）[0]=3483.38` | amount_yi | 3483.38 | charts_v1.json nim_profit (歸母淨利潤（億元）) |
| L0 | `nim_profit:歸母淨利潤（億元）[1]=3611.32` | amount_yi | 3611.32 | charts_v1.json nim_profit (歸母淨利潤（億元）) |
| L0 | `nim_profit:歸母淨利潤（億元）[2]=3639.93` | amount_yi | 3639.93 | charts_v1.json nim_profit (歸母淨利潤（億元）) |
| L0 | `asset_quality:2024 年末[3]=3.5` | pct | 3.5 | charts_v1.json asset_quality (2024 年末) |
| L0 | `asset_quality:2025 年末[4]=5.39` | pct | 5.39 | charts_v1.json asset_quality (2025 年末) |
| L0 | `asset_quality:2026 年中[3]=5.37` | pct | 5.37 | charts_v1.json asset_quality (2026 年中) |
| L0 | `asset_quality:2026 年中[4]=6.27` | pct | 6.27 | charts_v1.json asset_quality (2026 年中) |
| L0 | `capital_cet1:核心一級資本充足率（CET1）[1]=13.57` | pct | 13.57 | charts_v1.json capital_cet1 (核心一級資本充足率（CET1）) |
| L0 | `capital_cet1:總資本充足率（CAR）[0]=19.39` | pct | 19.39 | charts_v1.json capital_cet1 (總資本充足率（CAR）) |
| L0 | `peer_valuation:股息率（%）[2]=4.35` | pct | 4.35 | charts_v1.json peer_valuation (股息率（%）) |
