## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

**第 2 輪複審綜評**：主編已完成第 1 輪全部修訂並重新執行 `build_report.py` 與 `check_numbers.py`（確定性比對抽取 647 項數值、JSON 自動命中率 85.6%，15 項 `NEAR_MISMATCH` 與 78 項 `UNMATCHED` 經本輪逐一人工核驗均屬口徑對照或附註／外部基準數值，無任何實質誤差）。第 1 輪檢出之 **2 項 BLOCKER** 與 **3 項 WARNING／NOTE** 修正軌跡已全數驗收閉環：
1. **B1 已徹底修正**：`workspace/00005/charts_v1.json` `fig6.tell` 已將分母倒置修正為「2026 年 12 月 21 日收市價 119.6 港元距基準情景（136.1 港元）有 +13.8% 上行空間（即現價較基準情景折讓 12.1%）」，與 `report_metrics.json`（`base_chg_pct: 13.8`）及正文第 9 章完全一致。
2. **B2 已徹底修正**：`workspace/00005/report_v1.md` 附錄 B（L278、L280）2025 全年總資產已更正為 `3,233,034`、客戶存款已更正為 `1,786,828`（百萬美元），與 `raw_extracted.json` 及 11 期會計恆等式（誤差 0）完全吻合。
3. **第 1 輪 WARNING 與 NOTE 復核通過**：第 4 章已補齊 8A 紅旗③（PRA IFRS 9 過渡安排於 2025-01-01 終止、2025–2026 為純終點口徑，嚴禁與 2018 年前 IAS 39 硬比）；第 8 章已補齊 IAS 28 低於 20% 持股之五項定質指標（董事會席位、參與政策制定、重大交易、管理人員互換、提供關鍵技術資料）；第 3 章來源欄已全面改為中文「三季報」且全文表格欄頭及圖軸均無 `FY`/`H1`/`Q3`；附錄 E 已補齊備考 TNAV `US$8.91 × 7.8307 = HK$69.77` vs 未進位中間值 `HK$69.79` 之進位註記；附錄 F 名詞速查表已完整覆蓋正文所有英文縮寫（含 `Banking NII`、`NII`、`NIM`、`RoTE`/`ROE`、`ROA`、`TNAV`、`LDR`、`CIR`、`ECL`、`IFRS 9`/`IAS 39`、`LTV`、`CRE`、`CET1`、`AT1`、`RWA`、`LCR`/`HQLA`、`FVOCI`/`AC`、`VaR`、`DTA`、`MREL`、`IAS 28`、`CIB`/`IWPB`/`WTB`/`NBFI`、`Notable Items`、`POCI`）。
4. **合規與樣式總檢**：銀行業徹底重構配置合規（禁用工業存貨、毛利率、傳統資產負債率 94.30% 與傳統 OCF 獲現率），嚴守「風險 ≠ 造假」四段論；`charts_v1.json` 六張圖高度均屬 `{200, 240, 300}`、單 grid 單 Y 軸、無柱線混搭或雷達圖；Hero 六件套、6 KPI、每章 1 個 `[!TLDR]`、每圖「這張圖告訴你什麼」＋來源及附錄 G 的 D4 審計降級聲明均齊備，未引入任何新 BLOCKER。

---

## BLOCKER 清單

無

---

## WARNING

無（第 1 輪 3 項 WARNING 已全部修正且未檢出新增 WARNING）。

---

## NOTE

1. **確定性閘門 `NEAR_MISMATCH`（15 項）逐一核對結論（全數屬腳本正則跨欄誤配，非報告錯誤）**：
   - `L19` / `L245` `13.5%`：CET1 下調觸發閾值；`L86` `3.6%`：普通股權益乘數升幅 `19.31 / 18.64 - 1 = +3.59%`；`L91` `28.5%`：2026H1 交易賬 VaR 較 2025 年底升幅（`$50.0m / $38.9m - 1 = +28.53%`，見 `forensic_findings.md` L174）；`L102` `+10.7%`：客戶貸款總額 2024FY→2026Q3 增幅（`1,041,209 / 940,373 - 1 = +10.72%`）；`L141` / `L229` `4.25%`：英國監管最低槓桿率 `3.25% + 1.0%` 緩衝要求（L141）及英國央行 12 月基準利率（L229）；`L150` `7.625%`：2026 年 11 月新發 AT1 票息（見 `market_context.md` L141）；`L163` `1.48 倍`：控股母公司扣減淨利息及 AT1 票息後淨盈餘對普通股派息覆蓋倍數（`$17,178m / $11,581m = 1.483x`，見 `forensic_findings.md` L311）；`L165` `2.22 倍`：吻合 `report_metrics.json::forensic_extras.parent_and_8f.parent_2025FY.distributable_reserves_vs_2025_payout_x = 2.22`；`L184` `HK$14.84`：2027 共識預測 EPS（`market_context.md` L34）；`L225` `56.0 億美元`：馬多夫案申索上限（`scale_yi_usd.madoff_claim_max_yi = 56.0`）；`L258` `0.64%`：稀釋股數攤薄度（`172.20 / 171.11 - 1 = 0.637%`）；`L309` `HK$69.79`：未進位備考 TNAV 換算註記；`L341` `0.04%`：POCI 佔總貸款比（`350 / 1,041,209 = 0.0336% < 0.04%`）。
2. **微末進位與跨檔一致性註記**：`report_v1.md` L183 與 `report_metrics.json` L905 載列剔除須予注意項目 TTM 市盈率為 `9.14 倍`（以 `HK$119.60 ÷ HK$13.08 = 9.1437x` 計），而 `market_context.md` L33 以未進位分子（`US$1.67 × 7.8307 = HK$13.0773`）計得 `9.15x`；兩者僅屬末位 0.01x 進位差異，報告本身與 `report_metrics.json` 完全自洽。

---

## 數值核對表

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定（PASS/FAIL） |
|---:|---|---:|---|---|
| 1 | Hero L6：2026-12-21 收市價 `HK$119.60` | `119.6` | `report_metrics.json::market_and_valuation.price_hkd` | PASS |
| 2 | KPI L24：2026 首九個月 IFRS 收入 `US$563.6 億` | `563.62` 億（`56,362` 百萬） | `verified_metrics.json::periods_verified[2026Q3].scale_yi.revenue` | PASS |
| 3 | KPI L24：2026 首九個月銀行業務 NII `345.5 億`（美元） | `34,552` 百萬 | `report_metrics.json::income_quality.2026_9M.banking_nii_m` | PASS |
| 4 | KPI L25：2026 首九個月列賬 PBT `US$291.5 億`（同比 `+26.2%`） | `29,154` 百萬（vs `23,105` 百萬，`+26.18%`） | `raw_extracted.json::periods[2026Q3/2025Q3].income_statement.profit_before_tax` | PASS |
| 5 | KPI L25：2026 首九個月年化 RoTE `18.0%`（剔除項目 `18.8%`） | `18.0` / `18.8` | `report_metrics.json::roe_decomposition_9M2026.rote_ann_pct` / `rote_ex_notable_ann_pct` | PASS |
| 6 | KPI L28：近 12 個月宣派股息 `US$0.75`（現金息率 `4.91%`） | `0.75` / `4.91` | `report_metrics.json::market_and_valuation.dps_ttm_usd` / `cash_dividend_yield_pct` | PASS |
| 7 | 第 2 章 L45：2026Q3 總資產 `34,448.2 億`、客戶存款 `18,368.0 億`、存貸比 `56.07%` | `3,444.82 bn` / `1,836.80 bn` / `56.07` | `report_metrics.json::bs_structure.2026Q3` | PASS |
| 8 | 第 2 章 L51：香港業務 9M26 收入 `122.3 億`、PBT `77.0 億`、RoTE `43.3%` | `12,228` / `7,703` 百萬 / `43.3` | `report_metrics.json::segments_const_fx.2026_9M.HK` | PASS |
| 9 | 第 2 章 L52：CIB 9M26 收入 `231.8 億`（佔比 `40.77%`）、PBT `108.6 億` | `23,177` / `10,855` 百萬 / `40.77` | `report_metrics.json::segments_const_fx.2026_9M.CIB` & `forensic_extras.seg_analysis` | PASS |
| 10 | 第 2 章 L61–62：財富管理 `81.5 億`（`+12.52%`）、WTB `89.2 億`（`+7.80%`）、合計佔比 `30.02%` | `8,150` / `12.52` / `8,916` / `7.8` / `30.02` | `report_metrics.json::forensic_extras.roe_dual.wealth_and_wtb_9M26` | PASS |
| 11 | 第 3 章 L72–78：TTM 收入 `727.3 億`、列賬 PBT `359.6 億`、核心 PBT `390.0 億`、普通股淨利 `264.4 億` | `72,726` / `35,956` / `39,002` / `26,435` 百萬 | `report_metrics.json::summary_ttm_m` | PASS |
| 12 | 第 3 章 L86：普通股 ROA `0.66%` → `0.86%`、普通股權益乘數 `18.64 倍` → `19.31 倍`（`+3.6%`） | `0.66` / `0.86` / `18.64` / `19.31`（`+3.59%`） | `report_metrics.json::forensic_extras.roe_dual` | PASS |
| 13 | 第 3 章 L89–90：TTM 交易收益 `200.8 億`（`27.61%`）；9M26 資金成本 `71.5 億`（佔 `46.25%`） | `20,080` / `27.61` / `7,150` / `46.25` | `report_metrics.json::income_quality.2026Q3_TTM` & `forensic_extras.cap_extras` | PASS |
| 14 | 第 4 章 L105–108：2026Q3 Stage 3 `2.15%`（`223.4 億`）、專屬覆蓋 `34.3%`、總 ECL / Stage 3 `50.81%` | `2.15` / `22,339` 百萬 / `34.3` / `50.81` | `report_metrics.json::credit_stages.2026Q3` & `stage_coverage_reported.2026Q3` | PASS |
| 15 | 第 4 章 L112：計提／核銷比（2025FY / 2026H1 / 9M26）：`1.10 / 1.63 / 1.14 倍` | `1.1` / `1.63` / `1.14` | `report_metrics.json::provisions_writeoffs` | PASS |
| 16 | 第 4 章 L112：中國內地 CRE 敞口 `72.6 億` → `50.9 億`（`-29.87%`）、香港記賬離岸覆蓋 `42.4%` | `7,259` / `5,091` 百萬 / `-29.87` / `42.4` | `report_metrics.json::cre_metrics` & `forensic_extras.cre_extras` | PASS |
| 17 | 第 4 章 L119：香港 CRE `289.2 億`（`2.78%`）、Stage 3 `19.34%`（`55.9 億`）、LTV `83%`、覆蓋 `4.86%` | `28,924` / `2.78` / `19.34` / `5,593` / `83.0` / `4.86` | `report_metrics.json::cre_metrics` & `forensic_extras.cre_extras` | PASS |
| 18 | 第 4 章 L120：恒生銀行獨自承載全行香港商廈不良貸款比例 `54.98%` | `54.98` | `report_metrics.json::forensic_extras.cre_extras.hang_seng_share_of_hk_cre_s3_2025FY_pct` | PASS |
| 19 | 第 4 章 L125：英國 CIB 欺詐證券化 ECL `5.0 億美元`（佔 9M26 總 ECL `15.70%`） | `5.0` 億 / `15.7` | `report_metrics.json::scale_yi_usd.uk_fraud_ecl_9m26_yi` & `forensic_extras.cre_extras` | PASS |
| 20 | 第 5 章 L139–142：2026Q3 CET1 `13.9%`、LCR `132%`、英國槓桿率 `4.9%`（超 `4.25%` 要求 `0.65pp`） | `13.9` / `132.0` / `4.9` | `report_metrics.json::capital_8a.2026Q3` & `forensic_findings.md` L157 | PASS |
| 21 | 第 5 章 L149：RWA `9,223.9 億`（兩年 `+10.04%`）；H1 FVOCI `63.90%`、AC 增 `19.90%` 至 `36.10%` | `922,394` 百萬 / `10.04` / `63.9` / `19.9` / `36.1` | `report_metrics.json::capital_8a` & `forensic_extras.fi_breakdown` | PASS |
| 22 | 第 5 章 L150：H1 CET1 扣減 `23.97%`；Q3 混合資本佔比 `27.55%`；TTM AT1 票息 `13.2 億`（`5.89%`） | `23.97` / `27.55` / `1,320` 百萬 / `5.89` | `report_metrics.json::capital_8a` & `forensic_extras.cap_extras` | PASS |
| 23 | 第 5 章 L151：2027 元旦巴塞爾 3.1 預計提振 CET1 `+40–50bps`（`36.9–46.1 億美元`） | `40` / `50` / `3,689.6` / `4,612.0` 百萬 | `report_metrics.json::capital_8a.2026Q3` & `forensic_extras.cap_extras` | PASS |
| 24 | 第 6 章 L162–165：母公司附屬上繳股息 `US$238.2 億`（覆蓋 `2.06x`/`1.48x`）、減資 `US$165.7 億`、可分派儲備 `US$462.0 億`（`3.99 年`/`2.22 倍`） | `23,816` / `2.06` / `16,565` / `46,200` / `3.99` / `2.22` | `report_metrics.json::parent_metrics.2025FY` & `forensic_extras.parent_and_8f` | PASS |
| 25 | 第 6 章 L171：回購規模 2024 `113.5 億` / 2025 `90.9 億` / 2026 公布 `20.0 億`（`-78.0%`）；Q3 至 12/18 已購 `5.94 億`（`59.4%`）；TSR `5.68%` | `11,348` / `9,091` / `2,000` / `-78.0` / `593.6` / `59.4` / `5.68` | `report_metrics.json::forensic_extras.parent_and_8f` & `market_and_valuation` | PASS |
| 26 | 第 7 章 L177：總市值 `HK$20,454.6 億` / `US$2,612.1 億` | `2,045.46 bn` / `261.21 bn` | `report_metrics.json::market_and_valuation` | PASS |
| 27 | 第 7 章 L181–184：TNAV `US$9.41`（`HK$73.69`，`1.62 倍`）、備考 TNAV `US$8.91`（`HK$69.77`，`1.71 倍`）、預測 PE `8.06 倍` | `9.41` / `73.69` / `1.62` / `8.91` / `69.77` / `1.71` / `8.06` | `report_metrics.json::market_and_valuation` | PASS |
| 28 | 第 7 章 L194–197：星展 P/TBV `2.72x`（RoTE `18.6%`）、渣打 `1.38x`（`17.0%`）、中銀香港 `1.28x`（ROE `13.18%`）、巴克萊 `0.98x`（`13.8%`） | `2.72 / 18.6`、`1.38 / 17.0`、`1.28 / 13.18`、`0.98 / 13.8` | `report_metrics.json::market_and_valuation.peers` | PASS |
| 29 | 第 8 章 L210–211：交行持股 `19.03%`→`16.00%`、2025 損益 `21.0 億`、26H1 賬面 `241.4 億` vs 市值 `121.5 億`（缺口 `119.9 億`/`1.99x`）、收現率 `34.9%`、表外資產 `3,547.1 億`/負債 `3,251.2 億` | `19.03` / `16.0` / `2,104` / `24,141` / `12,149` / `11,992` / `1.99` / `34.9` / `354,706` / `325,117` | `report_metrics.json::bocom_8d` | PASS |
| 30 | 第 8 章 L215–216：恒生私有化代價 `136.4 億美元`（`1,060 億港元`）、撤銷 NCI `70.0 億`（`1.95x`）、NCI 降至 `4.0 億` | `136.4` / `1,060` / `7,001` / `1.95` / `400` | `raw_extracted.json` & `report_metrics.json::scale_yi_usd` & `bs_structure` | PASS |
| 31 | 第 8 章 L221：須予注意項目淨拖累：24FY `-18.1 億`、25FY `-67.1 億`、9M26 `-12.6 億`、TTM `-30.5 億`（`7.81%`） | `-1,813` / `-6,710` / `-1,262` / `-3,046` / `7.81` | `report_metrics.json::forensic_extras.notable_8e` | PASS |
| 32 | 第 8 章 L225：2026H1 準備撥回佔期初 `<3.8%`；馬多夫案 2025 法律準備 `11.0 億`、申索上限 `56.0 億` | `-107 / 2,806 = -3.81%` / `11.0` / `56.0` | `report_metrics.json::forensic_extras.notable_8e` & `scale_yi_usd` | PASS |
| 33 | 附錄 B L278【B2 複核】：2021–2026Q3 總資產（含 2025 全年 `3,233,034` 百萬美元） | `2,957,939` / `2,949,286` / `3,038,677` / `3,017,048` / `3,233,034` / `3,444,821` | `raw_extracted.json::periods[*].balance_sheet.total_assets` | PASS |
| 34 | 附錄 B L280【B2 複核】：2021–2026Q3 客戶存款（含 2025 全年 `1,786,828` 百萬美元） | `1,710,574` / `1,570,303` / `1,611,647` / `1,654,955` / `1,786,828` / `1,836,801` | `raw_extracted.json::periods[*].balance_sheet.customer_deposits` | PASS |
| 35 | 附錄 B L279：2021–2026Q3 客戶貸款淨額（百萬美元） | `1,045,814` / `923,561` / `938,535` / `930,658` / `988,399` / `1,029,858` | `raw_extracted.json::periods[*].balance_sheet.customer_loans` | PASS |
| 36 | 附錄 C L292–296：2026Q3 CET1 `128,100`、AT1 `22,400`、Tier 2 `26,300`、RWA `922,394`（`13.9% / 16.3% / 19.2%`） | `128,100` / `22,400` / `26,300` / `922,394` / `13.9 / 16.3 / 19.2` | `report_metrics.json::capital_8a.2026Q3` | PASS |
| 37 | 附錄 C L298–299：2025 租賃負債 `33.2 億`、後償負債 `375.8 億`、退休金淨盈餘 `+71.8 億`、母公司資產 `2,930.2 億`（`11.03x` / `19.64x`） | `3,320` / `37,581` / `7,175` / `293,020` / `11.03` / `19.64` | `report_metrics.json::forensic_extras.parent_and_8f` & `verified_metrics.json` | PASS |
| 38 | 附錄 E L309–312：熊市 `HK$90.7`（`-24.2%`, `1.30x`）、基準 `HK$136.1`（`+13.8%`, `1.95x`）、牛市 `HK$157.0`（`+31.3%`, `2.25x`） | `90.7 / -24.2 / 1.3`、`136.1 / 13.8 / 1.95`、`157.0 / 31.3 / 2.25` | `report_metrics.json::market_and_valuation.scenarios_hkd` | PASS |
| 39 | `charts_v1.json fig6.tell`【B1 複核】：現價 `119.6` 距基準 `136.1` 上行 `+13.8%`（折讓 `12.1%`）、距熊市 `90.7` 下行 `24.2%`、一致目標價 `169.94` | `(136.1-119.6)/119.6=+13.8%`；`(119.6-136.1)/136.1=-12.1%`；`-24.2%`；`169.94` | `report_metrics.json::market_and_valuation.scenarios_hkd` | PASS |
| 40 | `charts_v1.json fig1–fig5`：RoTE `[43.3,21.3,18.0,23.4]`、NIM `[1.56,1.59,1.61,1.6]`、LTV `[58.0,71.0,82.0,83.0]`、CET1 `[14.9,14.9,14.1,13.9]`、回購 `[113.5,90.9,20.0]` | 與底稿及 `number_check.md` 全數一致 | `report_metrics.json` & `number_check.md` | PASS |
