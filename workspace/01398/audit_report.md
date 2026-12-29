## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

**複審總評**：中國工商銀行（`01398.HK`）2026Q3 修訂版報告（`workspace/01398/report_v1.md`）與圖表契約（`workspace/01398/charts_v1.json`）已完整修復前輪審計發現的 1 項 BLOCKER 與 3 項 WARNING：
1. 第 3 章核心損益表（`report_v1.md` L99）2025 年前九個月「信用減值損失」已精確修正為 `1,261.4` 億元，對應 2026 年前九個月 `1,509.3` 億元與同比 `+19.65%`，與 `raw_extracted.json`（`-126140` 百萬元 vs `-150928` 百萬元）零誤差吻合。
2. 第 7 章（L174）已補列定增後靜態每股淨資產 `11.19 元`（折合 `13.14 港元`）與靜態市賬率 `0.608 倍`，牛市情景中樞（L190、L259）已明確標註按 `0.72 倍`（貼近農行 `0.722 倍`）計為 `9.46 港元`（`+18.5%`）。
3. 附錄 A2（L251）已移除內部流程代號，A5（L274–291）已補齊報告出現之縮寫定義（`IFRS`、`CAS`、`NIM`、`NIS`、`NII`、`PPOP`、`PBT`、`ECL`、`AC`、`FVOCI`、`FVTPL`、`CET1`、`Tier 1`、`CAR`、`RWA`、`G-SIB`、`TLAC`、`LCR`、`NSFR`、`CTI`、`ROAA`、`ROE`、`ROAE`、`P/B`、`P/E`、`BVPS`、`EPS`、`EV/EBITDA`、`LPR`、`DR001`、`^TNX`、`bp`、`pp`、`TTM`、`AH`、`IAS 28`、`OCF`、`ICF`、`FCF`、`FX`）。
4. 全文 6 張圖表高度全數 ∈ `{240, 300}`、無雙 Y 軸／雷達圖／柱線混搭、X 軸與表格欄頭全數採用中文年月、9 章骨架與每章 1 個 `[!TLDR]` 齊全、嚴格規避銀行業禁用指標並落實 D4 降級強制聲明，**`BLOCKER` 為 `0` 項**，准予通過進入渲染交付流程。

## BLOCKER 清單

| # | 原文（含位置） | 應為 | 依據檔案欄位 |
|---|---|---|---|
| 無 | — | — | — |

## WARNING

1. **「國債底倉」與「AC 債券總底倉」口徑表述可再精準**（`report_v1.md` L104）：
   - 原文寫道「在 **13.78 萬億元**龐大國債底倉中，百億元級收益僅對應約 2%–3% 本金的久期輪換」。
   - 依 `raw_extracted.json::periods[2026Q3].balance_sheet.debt_investments`（`13,784,566` 百萬元 = `13.78 萬億元`），該數字實為「**攤餘成本（AC）金融投資組合總額**」（其中政府及央行債佔 `88.86%`、約 `12.25 萬億元`，財政部國債及特別國債於 2026 年中為 `5.46 萬億元`）。建議後續版本微調為「在 **13.78 萬億元**龐大攤餘成本（AC）債券底倉（近九成為政府與央行債）中」，避免與第 2 章（L80）的 `5.46 萬億元` 國債及特別國債餘額產生表面讀解差異。

## NOTE

1. **損益表「金融投資與交易淨收益合計」同比小數捨入差異**（`report_v1.md` L98）：
   - 表中列示 `437.0` 億元 → `552.8` 億元，同比 `+26.50%`；按 1 位小數呈現值計算 `(552.8 - 437.0) / 437.0 = +26.4989%`（取整 `+26.50%`），若按原始百萬元（`43,704` vs `55,283`）計算則為 `+26.4941%`（取整 `+26.49%`），差額 `0.006pp` 落在 `0.01pp` 容差內，屬正常捨入邊界，不影響結論。
2. **附錄用語口徑一致性**（`report_v1.md` L240）：
   - 附錄 A2 仍出現一處 `9M2026`（「上調源於 9M2026 淨息差企穩」），雖非表格欄頭或圖表軸標籤，建議統一寫為「2026 年前九個月」以維持全文中文年月紀律。
3. **確定性腳本 `check_numbers.py` 命中率註記**（`number_check.md` L13）：
   - 第一層腳本對 495 項數字自動匹配 243 項（`49.1%`），其餘 `NEAR_MISMATCH`（80 項）多為腳本將獨立指標（如 `1.29%` 淨息差／不良率、銀行業同業指標或情景區間上下緣）誤對映至其他相近數值所致；`UNMATCHED`（172 項）主要為附註明細（房貸／信用卡／房地產不良率、遷徙率、LCR/NSFR、Stage 1/2/3、同業數據與期後事件），經人工逐項交叉核對 `raw_extracted.json`、`forensic_findings.md` 及 `market_context.md`，已確認全數有據可查。

## 數值核對表

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定（PASS/FAIL） |
|---|---|---|---|---|
| 1 | Hero：收市價 `7.985 港元`（L5, L10） | `7.985` | `market_quotes.json::quotes[0].close_price` | PASS |
| 2 | Hero：市賬率 `0.605 倍`（定增前，L10, L48） | `0.605` | `verified_metrics.json::market_valuation.target_quote.pb` | PASS |
| 3 | Hero：稅前股息率 `4.71%`（L10, L44） | `4.71` | `verified_metrics.json::market_valuation.dividend_yield_spread.target_dividend_yield_pct` | PASS |
| 4 | Hero：10 年期美債殖利率 `5.036%`（L10） | `5.036` | `verified_metrics.json::market_valuation.benchmark_rf_10y.yield_pct` | PASS |
| 5 | Hero：滾動市盈率 `6.71 倍`（L48） | `6.71` | `verified_metrics.json::market_valuation.target_quote.pe_ttm` | PASS |
| 6 | Hero：近 1 年股價漲幅 `+28.17%`（L22） | `28.17` | `verified_metrics.json::market_valuation.target_quote.ret_1y_pct` | PASS |
| 7 | KPI：2026 前九個月營收 `6,671.4 億元`／同比 `+9.19%`（L28–29） | `6671.37` ／ `9.19` | `verified_metrics.json::periods_verified[2026Q3].scale_yi.revenue`、`yoy_flow_pct` | PASS |
| 8 | KPI：2026 前九個月歸母淨利潤 `2,856.4 億元`／同比 `+5.83%`（L32–33） | `2856.4` ／ `5.83` | `verified_metrics.json::periods_verified[2026Q3].scale_yi.net_profit_parent`、`yoy_flow_pct` | PASS |
| 9 | KPI：2026Q3 單季歸母淨利同比 `+9.97%`（L33, L91） | `9.97` | `verified_metrics.json::cross_period_deltas.yoy_flow_pct.2026Q3_standalone_vs_2025Q3_standalone.net_profit_parent` | PASS |
| 10 | 第 2 章：2026Q3 總資產 `57.82 萬億元`（較 2024 末 `+18.44%`）（L78, L80） | `578234.37 億` ／ `+18.438%` | `verified_metrics.json::periods_verified[2026Q3].scale_yi.total_assets`（vs `488217.46`） | PASS |
| 11 | 第 2 章：2026Q3 客戶存款 `39.75 萬億元`／客戶貸款總額 `32.23 萬億元`（L78） | `39753110` ／ `32234230`（百萬元） | `raw_extracted.json::periods[2026Q3].balance_sheet.customer_deposits`、`bank_metrics.gross_loans` | PASS |
| 12 | 第 2 章：純金融投資 `19.07 萬億元`（佔總資產 `32.98%`，較 24 末 `+34.73%`）（L78, L80） | `19069019` 百萬元 ／ `32.98%` ／ `+34.73%` | `raw_extracted.json::periods[2026Q3].balance_sheet.financial_investments_total`（vs `2024FY` `14153576`） | PASS |
| 13 | 第 2 章：2026Q3 活期存款佔比 `36.38%`（較 24 末 `39.10%` 降 `2.72pp`）（L82） | `36.38` ／ `39.1` | `raw_extracted.json::periods[2026Q3, 2024FY].bank_metrics.demand_deposit_share_pct` | PASS |
| 14 | 第 3 章：2026 前九個月淨息差 `1.29%`／利息淨收入 `5,190.5 億元`（`+9.64%`，佔增量 `81.25%`）（L91, L96） | `1.29` ／ `519054` 百萬元 ／ `9.64` ／ `81.25` | `raw_extracted.json::periods[2026Q3]`、`report_metrics.json::forensic_key_ratios.nii_share_of_9m26_rev_growth_pct` | PASS |
| 15 | 第 3 章損益表：2025 前九個月「信用減值損失」`1,261.4 億元` vs 2026 前九個月 `1,509.3 億元`（`+19.65%`）（L99） | `-126140` vs `-150928` 百萬元（`+19.651%`） | `raw_extracted.json::periods[2025Q3, 2026Q3].income_statement.ecl_charge` | PASS |
| 16 | 第 3 章：AC 債券處置淨收益 24 全年 `34.5` → 25 全年 `190.2` 億元（`+452.03%`）、26H1 `108.1 億元`（L102） | `34.46` ／ `190.23` ／ `452.03` ／ `108.08` | `report_metrics.json::forensic_key_ratios.ac_disposal_*` | PASS |
| 17 | 第 3 章：2026Q3 單季淨交易收入 `-9.6 億元`、金融投資淨收益 `197.8 億元`（`+101.16%`）（L102） | `-962` ／ `19784` 百萬元（vs `9835`） | `raw_extracted.json::periods[2026Q3].notes.standalone_q3_2026_reported` | PASS |
| 18 | 第 4 章：2026 年中房地產不良率 `6.27%`（不良額 `538.5 億元`，佔總貸款 `2.68%`）（L113, L120） | `6.27` ／ `53851` 百萬元 ／ `2.68%` | `raw_extracted.json::periods[2026H1].bank_metrics.domestic_real_estate_*` | PASS |
| 19 | 第 4 章：2026 年中個人房貸不良率 `1.29%`（不良額 `743.2 億元`，`+19.39%`）、信用卡 `5.37%`（`320.7 億元`）（L113） | `1.29` ／ `74320` ／ `5.37` ／ `32067` | `raw_extracted.json::periods[2026H1].bank_metrics.personal_mortgage_*`、`credit_card_*` | PASS |
| 20 | 第 4 章：逾期貸款 `5,126.2 億元`（`1.60%`）、逾期 90+ 偏離度 `84.64%`、關注遷徙率 `29.15%`（L115） | `512623` ／ `1.6` ／ `84.64` ／ `29.15%` | `raw_extracted.json::periods[2026H1].bank_metrics`、`forensic_findings.md` L117 | PASS |
| 21 | 第 4 章：撥備覆蓋率 `214.91%` → `213.60%` → `217.58%` → `211.64%`（Q3 `-5.94pp`）（L124） | `214.91` ／ `213.6` ／ `217.58` ／ `211.64` | `raw_extracted.json::periods[2024FY..2026Q3].bank_metrics.provision_coverage_pct` | PASS |
| 22 | 第 4 章：2026Q3 單季總信用減值 `239.1 億元` vs 2025Q3 `221.3 億元`（`+8.03%`）（L127） | `239.1` ／ `221.33` ／ `8.03` | `report_metrics.json::forensic_key_ratios.q3_ecl_*` | PASS |
| 23 | 第 5 章：2026Q3 RWA `30.48 萬億元`（`+8.77%`）、定增前 CET1 `13.07%` → 定增後 `13.40%`（`+32.8bp`）（L148, L150） | `304782.78 億` ／ `8.77` ／ `13.07` ／ `13.4` ／ `32.8` | `report_metrics.json::capital_and_tlac` | PASS |
| 24 | 第 5 章：CET1 純度 `99.40%`、LCR `138.88%`、NSFR `128.51%`（L150） | `99.4` ／ `138.88` ／ `128.51` | `report_metrics.json::forensic_key_ratios.cet1_purity_pct`、`raw_extracted.json::periods[2026Q3].bank_metrics` | PASS |
| 25 | 第 5 章：內生資本增速 `6.44%`（缺口 `-2.33pp`）、2028 TLAC 定增後 `21.69%`（缺口 `2,468.7`／`2,476.5 億元`）（L152） | `6.44` ／ `-2.33` ／ `21.69` ／ `2468.74` | `report_metrics.json::capital_and_tlac`、`forensic_findings.md` L238 | PASS |
| 26 | 第 6 章：母行總資產佔比 `96.23%`、母行淨利 `3,522.7 億元`（股息覆蓋 `2.88 倍`）、未分配利潤 `19,852.0 億元`（`17.95 倍`）（L161） | `96.23` ／ `352266` ／ `2.88` ／ `1985202` ／ `17.95` | `raw_extracted.json::periods[2025FY]`、`report_metrics.json::forensic_key_ratios` | PASS |
| 27 | 第 6 章：港股通稅後股息率 `3.77%`、相對美債 `-0.33pp`（`-32.6bp`）、相對境內定存 `+376bp`（L165） | `3.77` ／ `-0.33` ／ `-32.6` ／ `376.0` | `report_metrics.json::market_and_placement` | PASS |
| 28 | 第 7 章：定增後靜態 BVPS `11.19 元`（`13.14 港元`）、靜態 P/B `0.608 倍`、AH 溢價 `+31.22%`（L174） | `11.19` ／ `13.14` ／ `0.608` ／ `31.21`（匯率精算 `31.22%`） | `report_metrics.json::market_and_placement`、`market_context.md` L17 | PASS |
| 29 | 第 7 章：六大行橫向對標表市賬率與同業中位數 `0.602 倍`（工行 `60.0` 分位）、滾動 PE `6.71 倍`（`0.0` 分位）（L180–188） | `0.602` (`60.0`) ／ `6.71` (`0.0`) | `verified_metrics.json::market_valuation.peer_comparison` | PASS |
| 30 | 第 7 章：經濟利潤錨理論公允 P/B `0.889 倍`（9M ROE `9.33%`）／`0.858 倍`（TTM `9.01%`）、現價折價 `31.9%`（L189, L261） | `0.889` ／ `0.858` ／ `31.9` | `report_metrics.json::valuation_anchor` | PASS |
| 31 | 第 7 章：情景目標價（熊市 `6.57`／基準 `7.89–8.54` 中樞 `8.21`／牛市 `9.20–9.86` 中樞 `9.46 港元`，`0.72 倍`）（L190, L257–259） | `6.57` ／ `8.21` ／ `9.46`（`pb_mid_x = 0.72`） | `report_metrics.json::scenarios_hkd` | PASS |
| 32 | 第 8 章：千億定增價 `9.48 元`（`0.843 倍` P/B）、發 `105.49 億股`、EPS 稀釋 `-2.87%`、BVPS 攤薄 `-0.44%`（L200–201） | `9.48` ／ `0.843` ／ `105.4852` ／ `2.87` ／ `-0.44` | `report_metrics.json::market_and_placement` | PASS |
| 33 | 第 8 章：標準銀行持股 `19.74%`（賬面 `307.1 億元`、佔合併資產 `0.54%`）、匯金存款 `3,007.0 億元`（`+205.57%`）（L206, L209） | `19.74` ／ `30707` ／ `0.54` ／ `300700` | `report_metrics.json::forensic_key_ratios`、`raw_extracted.json::periods[2026H1].notes` | PASS |
| 34 | 圖表契約：圖 1 `income_mix` 2026 前九個月序列 `[5190.54, 922.80, 462.33, 95.70]`（`charts_v1.json` L22–47） | 合計 `6671.37`（`519054, 92280, 46233, 9050+520`） | `raw_extracted.json::periods[2026Q3].income_statement` | PASS |
| 35 | 圖表契約：圖 2–6 圖高與數列（`nim_profit` `h=300`、`capital_cet1` `[14.10, 13.57, 13.21, 13.07, 13.40]`、`dividend_trend` `[2.933..1.511]`）（`charts_v1.json`） | 完全一致 | `verified_metrics.json`、`report_metrics.json`、`market_context.md` | PASS |
