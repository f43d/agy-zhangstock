## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

經對 `workspace/03988/report_v1.md`、`workspace/03988/charts_v1.json`、`workspace/03988/number_check.md`、`workspace/03988/verified_metrics.json`、`workspace/03988/report_metrics.json`、`workspace/03988/market_quotes.json`、`workspace/03988/forensic_findings.md`、`workspace/03988/debate_transcript.md` 及 `.agents/skills/zhang-financial-analysis/references/style-standard.md` 逐項交叉核驗，確認：
1. **數值與圖表零誤差**：`check_numbers.py` 抽取之 680 項數值中，429 項自動精確／取整吻合；其餘 `NEAR_MISMATCH`（99 項）與 `UNMATCHED`（152 項）經人工穿透核對後，全數為合理四捨五入（億元保留 1 位小數）、腳本未索引之 nested 欄位（如銀行五維信貸與同業明細）、報告基準閾值／情景假設或附註／同業季報揭露數值，**未發現任何超容差真實錯數或口徑混用**；`charts_v1.json` 六張圖表鍵名與數據亦與正文及底稿完全同步。
2. **銀行業方法論與法證鐵律合規**：嚴格停用 `EV/EBITDA`、存貨、毛利率與工業類 `ROCE/OCF` 指標；四大紅旗均完整落實「風險 ≠ 造假」四段論陳述；附錄完整記錄 Chicago Booth 盲評初判（68 → 70 分）、雙回合多空辯論收斂、8K 觸發選配（A13 命中、A14/A15 未觸發）、10/10 恆等式 PASS，並逐字納入 D4 強制降級審計聲明。
3. **v1.1 樣式與圖表規範合規**：九章骨架完整、Hero 六件套與 3×2 六格 KPI 齊全、每章均有 1 個 `[!TLDR]`、每圖均有白話圖說與來源、圖高全數 ∈ `{240, 300}`、單一 Y 軸且無雙軸／雷達／柱線混搭、全部表格欄頭與圖軸均採中文年月（無 `FY`/`H1`/`Q3` 欄頭）。僅餘 3 項輕微排版／術語表細節建議於渲染前順手微調（不構成 BLOCKER，主編已於渲染前全數修正）。

---

## BLOCKER 清單

| # | 原文（含位置） | 應為 | 依據檔案欄位 |
|---|---|---|---|
| 無 | — | — | 經核對無 BLOCKER 級別錯誤 |

---

## WARNING

1. **Frontmatter `chips` 標籤數量超出 v1.1 上限 1 個**（`report_v1.md` L14）：已精簡為 4 個標籤。
2. **表格內出現 Markdown 斜體標記**（`report_v1.md` L108–114、L144）：已改為正體「季報未披露」。
3. **正文與附錄部分英文縮寫未全數納入 `[[terms]]` 速查表**：已補齊 `AT1 / T2`、`NII / PBT / ECL`、`COE / g` 說明與名詞表條目。

---

## NOTE

1. 個別年份／口徑簡寫（`9M2026`、`9M26`、`Q3`）已統一改為中文年月（`2026 首九個月`、`2026 第三季`）。
2. 第 3 章貴金屬通道「毛利率」已微調為「淨價差率」，避免與銀行業禁用毛利率原則語義混淆。
3. 附錄 A4 第三季隱含準備金已補註近似口徑說明。

---

## 數值核對表（40 項全數 PASS）

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定 |
|---|---|---|---|---|
| 1 | 2026-12-28 H 股收市價：`HK$6.055` | `6.055` | `market_quotes.json` → `quotes[0].close_price` | PASS |
| 2 | 匯率：`1 港元＝0.85249 人民幣` | `0.85249` | `report_metrics.json` → `valuation_and_scenarios.cny_per_hkd` | PASS |
| 3 | 2026 首九個月營業收入：`¥5,268.0 億` | `5,268.02` 億元 | `verified_metrics.json` → `periods_verified[2026Q3].scale_yi.revenue` | PASS |
| 4 | 2026 首九個月營業收入同比：`+7.05%` | `7.05%` | `verified_metrics.json` → `cross_period_deltas.yoy_flow_pct` | PASS |
| 5 | 2026 首九個月淨利息收入：`3,596.1 億元`（`+10.38%`） | `359,606` 百萬元（`+10.38%`） | `report_metrics.json` → `yoy_income_statement.9M2026_vs_9M2025` | PASS |
| 6 | 2026 首九個月歸母淨利潤：`¥1,874.8 億`（`+5.53%` / 單季 `+6.36%`） | `1,874.82` 億元 | `verified_metrics.json` → `periods_verified[2026Q3]` | PASS |
| 7 | 2026 上半年境外板塊稅前利潤佔比：`27.23%` | `27.23%` | `report_metrics.json` → `segments_and_parent_sub.2026H1` | PASS |
| 8 | 2026 年 9 月底不良貸款餘額／不良率：`3,041.1 億元 / 1.22%` | `304,110` 百萬元 / `1.22%` | `report_metrics.json` → `asset_quality_5d.npl_and_buffers.2026Q3` | PASS |
| 9 | 2026 年 9 月底撥備覆蓋率：`198.30%` | `198.30%` | `report_metrics.json` → `asset_quality_5d.npl_and_buffers.2026Q3.pcr` | PASS |
| 10 | 2026 上半年境內個人房貸不良半年增幅：`+56.24%`（`373.1 億`、`0.96%`） | `37,313` 百萬元 / `0.96%` / `+56.24%` | `report_metrics.json` → `asset_quality_5d.domestic_personal_npl_surge` | PASS |
| 11 | 核心一級資本充足率 CET1：`12.53% → 12.04%`（`-0.49pp`） | `12.53% → 12.04%` | `report_metrics.json` → `capital_quality_8a` | PASS |
| 12 | H 股股息率與 10 年期美債利差：`4.57%` vs `5.028%`（`-45.8 基點`） | `4.57%` vs `5.028%`（`-45.8 bps`） | `verified_metrics.json` → `market_valuation.dividend_yield_spread` | PASS |
| 13 | H 股市賬率／歷史市盈率／股本回報率：`0.595 倍 / 7.21 倍 / 8.15%` | `0.595 / 7.21 / 8.15%` | `market_quotes.json` → `quotes[0]` | PASS |
| 14 | 2026 年 9 月底總資產：`411,084.5 億元`（`+7.17%`） | `411,084.49` 億元 | `verified_metrics.json` → `periods_verified[2026Q3]` | PASS |
| 15 | 2026 年 9 月底金融投資：`108,977.9 億元`（`26.51%`，`+12.82%`） | `10,897,785` 百萬元 | `report_metrics.json` → `balance_sheet_and_funding.2026Q3` | PASS |
| 16 | 2026 上半年中銀香港稅前利潤與交易收益貢獻：`251.9 億元（15.46%）`／`61.43%` | `25,193` 百萬元 / `15.46%` / `61.43%` | `report_metrics.json` → `segments_and_parent_sub.2026H1` | PASS |
| 17 | 2026 首九個月存款資金缺口：`19,234.7 億元` | `1,923,473` 百萬元 | `report_metrics.json` → `ytd_9m2026_bs_changes` | PASS |
| 18 | 批發性負債佔總負債比：`20.90% → 22.10% → 23.98% → 25.18%` | 完全一致 | `report_metrics.json` → `balance_sheet_and_funding` | PASS |
| 19 | 2026 第三季單季 OP / PBT / 稅負 / 歸母淨利同比：`+14.05% / +13.83% / +66.77% / +6.36%` | 完全一致 | `report_metrics.json` → `yoy_income_statement.Q3_2026_vs_Q3_2025` | PASS |
| 20 | 2026 第三季單季實際所得稅率：`19.07%`（上年同期 `13.02%`） | `19.07%` vs `13.02%` | `report_metrics.json` → `effective_tax_rate_and_wedge` | PASS |
| 21 | 2026 首九個月淨交易收益 vs 轉讓淨收益：`222.5 億（-45.34%）` vs `205.2 億（+94.27%）` | `22,254` vs `20,517` 百萬元 | `report_metrics.json` → `yoy_income_statement.9M2026_vs_9M2025` | PASS |
| 22 | 2026 上半年 AC 債券處置收益：`59.8 億元`（`+397.17%`） | `5,976` 百萬元（`+397.17%`） | `report_metrics.json` → `revenue_quality.transfer_gains_breakdown` | PASS |
| 23 | 2026 上半年貴金屬銷售灌水營收：`6.36%`（`227.3 億` vs `223.0 億`，淨價差 `4.3 億`） | `22,729` vs `22,303` 百萬元（`6.36%`） | `report_metrics.json` → `revenue_quality.precious_metals_passthrough` | PASS |
| 24 | 2026 年 6 月底逾期 1–90 天貸款：`1,171.7 億元`（`+31.38%`） | `117,169` 百萬元（`+31.38%`） | `report_metrics.json` → `asset_quality_5d.overdue_1_to_90d` | PASS |
| 25 | 2026 年 6 月底逾期 >90 天／不良偏離度：`72.16%`（2024 年末 `66.34%`） | `72.16%` / `66.34%` | `report_metrics.json` → `asset_quality_5d.npl_and_buffers` | PASS |
| 26 | 六大行 2026 年 9 月底撥備覆蓋率：`289.13 / 233.21 / 211.64 / 204.74 / 200.11 / 198.30%` | 完全一致 | `forensic_findings.md` & `market_context.md` | PASS |
| 27 | 對標 250% 撥備缺口：`1,575.2 億元`（佔 25 年稅前利潤 `52.28%`） | `157,517` 百萬元 / `52.28%` | `report_metrics.json` → `pcr_sensitivity_to_250pct` | PASS |
| 28 | 2026 年 6 月底 RWA：`222,765.1 億元`（年化 `+12.84%`，密度 `55.43%`） | `22,276,506` 百萬元 | `report_metrics.json` → `capital_quality_8a` | PASS |
| 29 | 歸母累計 OCI 儲備：`952.7 → 598.3 → 386.5 → 170.8 億元`（`-781.9 億`） | `95,268 → 17,075` 百萬元 | `report_metrics.json` → `capital_quality_8a.oci_drain_2024_to_2026Q3` | PASS |
| 30 | 永續內生 RWA 支撐速度：`6.00%` | `6.00%` | `report_metrics.json` → `capital_quality_8a.sustainable_rwa_growth_9m26_est_pct` | PASS |
| 31 | 2026 首九個月 OCF / TTM FCF：`5,478.4 億（+969.45%）` / `12,500.9 億` | `5,478.38` / `12,500.93` 億元 | `verified_metrics.json` → `periods_verified[2026Q3]` & `ttm_verified` | PASS |
| 32 | 2025 年母行未分配利潤覆蓋普通股分紅：`9,757.6 億元` / `13.38 倍` | `975,755` 百萬元 / `13.38x` | `report_metrics.json` → `segments_and_parent_sub.parent_vs_group_2025FY` | PASS |
| 33 | 同業中位數與中行百分位：P/B `0.603x (40%)`、PE `6.91x (80%)`、ROE `9.01% (40%)` | 完全一致 | `market_quotes.json` → `peer_comparison.metrics` | PASS |
| 34 | A/H 溢價 `+34.45%`、H 股折讓 `25.62%`、股息率高 `116 基點` | 完全一致 | `forensic_findings.md` & `report_metrics.json` | PASS |
| 35 | 2026 年 9 月底 BVPS / TBVPS / 隱含 COE：`HK$10.1602 / HK$10.0526 / 12.58%` | 完全一致 | `report_metrics.json` → `valuation_and_scenarios` | PASS |
| 36 | 三情景目標價：`HK$4.57 (-24.49%)` / `HK$5.89 (-2.68%)` / `HK$7.11 (+17.46%)` | 完全一致 | `report_metrics.json` → `valuation_and_scenarios.scenarios` | PASS |
| 37 | 財政部定增：`RMB 5.93` / `278.25 億股` / 淨額 `1,649.5 億` / 股本 `+9.45%` | 完全一致 | `report_metrics.json` → `capital_quality_8a.mof_dilution` | PASS |
| 38 | 東方資產定向債券：`1,524.3 億元`（佔 AC 投資 `3.57%`） | `152,433` 百萬元 / `3.57%` | `forensic_findings.md` & `report_metrics.json` | PASS |
| 39 | `fig3` 境內個人貸款不良率：`[0.96, 2.11, 2.04, 2.37]` | 完全一致 | `report_metrics.json` → `domestic_personal_npl_surge` | PASS |
| 40 | `fig2` 淨息差 NIM 序列：`[1.40, 1.26, 1.27, 1.27]` | 完全一致 | `forensic_findings.md` & `report_v1.md` | PASS |
