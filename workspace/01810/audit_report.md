AUDIT_VERDICT: PASS

> **D4 審計模式聲明**：本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

### 第 2 輪獨立複審總評

本輪對修訂後之小米集團－Ｗ（`01810.HK`）2026Q3 張氏法證財務分析報告（`workspace/01810/report_v1.md`）、圖表配置（`workspace/01810/charts_v1.json`）及重跑後確定性數值核對結果（`workspace/01810/number_check.md`）執行嚴格唯讀複審，確認：

1. **首輪 2 項 BLOCKER 已徹底閉環**：
   - 原 BLOCKER #1（第 4 章表 2025 年底貿易應付款項）已精確修正為 `1,107.0` 億元，完全吻合 `raw_extracted::periods[2025FY].balance_sheet.accounts_payable`（`110,699,472` 千元）。
   - 原 BLOCKER #2（第 7 章估值表 `純經營核心利潤` 列）之「基本股本（257.41 億股）」與「全稀釋（262.82 億股）」兩欄已嚴格對齊各自口徑，分別為 `51.73 倍 / 60.97 倍`（基本）與 `52.82 倍 / 62.25 倍`（全稀釋），完全吻合 `market_valuation.json` 與 `report_metrics.json`。
2. **首輪 5 項 WARNING 均已妥善修正**：
   - 第 4 章存貨較 2025 年底增額已修正雙重進位誤差為 `+273.1 億元`（`1,083.0406 - 809.8945 = +273.1461` 億元）；
   - 正文首現縮寫已補全為 `國際財務報告準則（IFRS）`、`企業價值（EV）`、`港交所（HKEX）`，第 6 章已移除融資活動現金流與自由現金流之 `(FCF)` 命名衝突，正文已全面移除內部模組代碼與 `9M` 英文縮寫，附錄 F 亦已補錄 `國際財務報告準則（IFRS）` 詞條；
   - 有形股本回報率（ROTE）雙口徑（僅扣商譽 `9.20% / 18.44%` vs 剔除全部無形與商譽 `9.48% / 18.99%`）已於第 7 章與附錄 C 明確互註；第 6 章 2026 上半年現金流肖像已統一為 `老母雞型 (++-)`；
   - 附錄 B 千元明細 2026 首九個月經營利潤（`22,754,763`）與歸母淨利（`18,061,106`）及全部五年暨近 12 個月欄位均與底稿一字不差。
3. **重跑 `number_check.md` 全數 24 項 `NEAR_MISMATCH` 逐一裁決為「誤報／口徑精確吻合」**：628/812 項直接通過確定性閘門，其餘 24 項 `NEAR_MISMATCH`（含 6 項 `fig6` 數據、3 項林斌套現 `37.9 億港元`、營運指標、遠期觸發線及估值倍數）均已交叉核對 `market_valuation.json`、`forensic_extras.json` 與 `raw_extracted.json` 確認無誤；6 張圖表高度全數 ∈ `{240, 300}`、無雙 Y 軸／雷達圖／同格柱線混搭、軸標籤全中文年月；強制 D4 降級聲明及「風險 ≠ 造假」四段論合規齊備。

---

## 一、BLOCKER 清單

| # | 原文（含位置） | 應為 | 依據檔案欄位 |
|---|---|---|---|
| — | 無 | 無 | 本輪複審未發現任何數值錯誤、口徑錯位、方法論違規或硬性樣式違規 |

---

## 二、WARNING 清單

無。首輪 5 項 WARNING 均已閉環修正，全文與圖表未見新增中度問題。

---

## 三、NOTE 清單

1. **「人工智能（AI）」首現配對可選優化**（`report_v1.md` L7、L31）：Hero `conclusion`（L7）及後續章節直接使用 `AI`，而 L31「如何讀本報告」寫作「新能源汽車與人工智能」時未順帶括註 `（AI）`。雖 `AI` 屬日常通用縮寫不影響普通讀者理解，若追求極致「首現白話＋（術語）」一致性，可在 L7 或 L17／L31 首次提及處補為 `人工智能（AI）`。
2. **第 6 章現金流肖像符號行內代碼格式**（`report_v1.md` L180）：表格內 `蠻牛型 (`+-+`)` 等括號內正負號使用反引號包覆，渲染時會呈等寬字體；實務中可維持現狀或改為純文本 `（+-+）` 以統一全表字族。
3. **Hero `score_note` 扣分舉例與總扣分加總**（`report_v1.md` L12）：`score_note` 列舉主要四項扣分（`-8.5`、`-9.5`、`-4.0`、`-4.5`，合計 `-26.5 分`），未一併寫出第 4 維度（格局 `-3.5 分`），與附錄 A 總扣分 `-30.0 分` 無衝突（因屬「主要扣分」摘要），可視需要維持精簡。
4. **單序列圖表語義配色備註**（`charts_v1.json` `fig1`–`fig6`）：`fig1` 下半圖單序列毛利率（`#1E8E3E`）、`fig2` 下半圖警示下跌線（`#D93025`）及 `fig4`/`fig5`/`fig6` 柱狀圖採用語義色票標示正負／情景狀態，未違背無雙軸與單格單圖紀律，視覺判讀更直觀。

---

## 四、獨立數值核對表（共 45 項，含首輪修訂覆核與 `number_check.md` 全數 24 項 `NEAR_MISMATCH` 裁決）

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定（PASS/FAIL） |
|---|---|---|---|---|
| 1 | 【首輪 BLOCKER #1 覆核】Ch4 L113：2025 年底貿易應付款項 `1,107.0` 億元 | `110,699,472` 千元（`1,106.9947` 億） | `raw_extracted::periods[2025FY].balance_sheet.accounts_payable` | PASS |
| 2 | 【首輪 BLOCKER #2 覆核】Ch7 L208：基本股本（257.41 億股）純經營核心市盈率（稅前／稅後）`51.73 倍 / 60.97 倍` | `51.73` / `60.97` | `market_valuation::current_multiples.multiples.pe_core_pretax_basic` & `pe_core_aftertax_basic` | PASS |
| 3 | 【首輪 BLOCKER #2 覆核】Ch7 L208：全稀釋（262.82 億股）純經營核心市盈率（稅前／稅後）`52.82 倍 / 62.25 倍` | `52.82` / `62.25` | `report_metrics::report_summary_metrics.pe_core_pretax_diluted_x` & `pe_core_aftertax_diluted_x` | PASS |
| 4 | 【首輪 WARNING 覆核】Ch4 L103：2026 年 9 月底存貨較 2025 年底增加 `+273.1 億元`（`+33.73%`） | `273.15` 億元 / `33.73%`（`1083.0406 - 809.8945 = 273.1461`） | `report_metrics::report_summary_metrics.inv_jump_9m_yi` & `inv_jump_9m_pct` | PASS |
| 5 | 【首輪 WARNING 覆核】Ch7 L215 & 附錄 C：ROTE 雙口徑（僅扣商譽 `9.20% / 18.44%`；剔除全部無形與商譽 `9.48% / 18.99%`） | `9.2` / `18.44`；`9.48` / `18.99` | `market_valuation::antill_lee_8_1` & `forensic_extras::module_8_roce_rote_rd_restatement` | PASS |
| 6 | 【首輪 WARNING 覆核】Ch6 L180：2026 上半年現金流肖像 `老母雞型 (++-)` | `code: "++-"`, `老母雞型` | `verified_metrics::periods_verified[2026H1].cash_flow_portrait` | PASS |
| 7 | 【首輪 WARNING 覆核】附錄 B：2026 首九個月經營利潤 `22,754,763` 千元、歸母淨利 `18,061,106` 千元 | `22,754,763` / `18,061,106` | `raw_extracted::periods[2026Q3].income_statement.operating_profit` & `net_profit_parent` | PASS |
| 8 | 【`NEAR_MISMATCH` 裁決】Ch2 L61：物聯網連接設備 `12.04 億` 台 | `12.04 億`（`check_numbers` 誤配至 `other_aiot.rev_k=12.09`） | `forensic_findings.md` L134（2026Q3 公告營運口徑） | PASS（誤報／非誤差） |
| 9 | 【`NEAR_MISMATCH` 裁決】Ch2 L61：五件以上忠誠用戶增速 `+18.7%` | `+18.7%`（`check_numbers` 誤配至 `sbc_share=18.62`） | 2026Q3 業績公告營運數據（非 JSON 收錄欄位） | PASS（誤報／非誤差） |
| 10 | 【`NEAR_MISMATCH` 裁決】Ch3 L95：下期驗證純經營核心利潤率目標 `4.0%` 以上 | 前瞻驗證閾值（`check_numbers` 誤配至 `-4.07`） | 非歷史報表值，屬四段論「下期驗證」觀察門檻 | PASS（誤報／非誤差） |
| 11 | 【`NEAR_MISMATCH` 裁決】Ch4 L130：2026 上半年供應商預付款 `45.4 億` 元 | `45.36` 億元（四捨五入取 1 位小數為 `45.4`） | `forensic_extras::module_8h_prepayments_other_ar.2026H1_breakdown.prepayments_to_suppliers_yi` | PASS（誤報／四捨五入吻合） |
| 12 | 【`NEAR_MISMATCH` 裁決】Ch5 L144 & 附錄 E：2026 年 9 月底產品質保準備 `119.7 億元` | `119.70` 億元（`8,387,448 + 3,582,896 = 11,970,344` 千元） | `forensic_extras::module_8f_liabilities_3way.2026Q3.provisions_total_yi` | PASS（誤報／精確吻合） |
| 13 | 【`NEAR_MISMATCH` 裁決】Ch5 L163：印度受限資金佔管理層現金儲備 `1.76%` | `1.7576%`（`34.60725 ÷ 1969.0 = 1.7576%`） | `raw_extracted::periods[2026Q3].notes.india_restricted_cash_k` ÷ `cash_reserve_reported_yi` | PASS（誤報／計算吻合） |
| 14 | 【`NEAR_MISMATCH` 裁決】Ch7 L201：RSU 與期權攤薄調整 `+5.41 億股` | `540,716,000` 股（`5.4072` 億股） | `market_valuation::quote_and_shares.rsu_options_dilutive_q3` | PASS（誤報／精確吻合） |
| 15 | 【`NEAR_MISMATCH` 裁決】Ch7 L209：全稀釋市賬率 `2.04 倍` | `2.041` 倍（`5558.16 ÷ 2722.74`） | `market_valuation::current_multiples.multiples.pb_diluted` | PASS（誤報／精確吻合） |
| 16 | 【`NEAR_MISMATCH` 裁決】Ch7 L210：企業價值／營收（廣義非受限現金）`0.91 倍` | `0.912` 倍（`3940.65 ÷ 4322.19`） | `market_valuation::current_multiples.multiples.ev_sales_broad` | PASS（誤報／精確吻合） |
| 17 | 【`NEAR_MISMATCH` 裁決】Ch7 L211：狹義現金口徑 EV／稅前純核心利潤 `52.89 倍` | `52.89` 倍（`5565.53 ÷ 105.23`） | `market_valuation::current_multiples.multiples.ev_core_profit_pretax_narrow` | PASS（誤報／精確吻合） |
| 18 | 【`NEAR_MISMATCH` 裁決】Ch7 L215：TTM 理論無成長有形市賬率上限 `0.92 倍`（k=10%） | `0.92` 倍（`k=11%` 為 `0.836` 即 `0.84 倍`） | `market_valuation::current_multiples.antill_lee_8_1.theoretical_ptbv_k10_ttm` | PASS（誤報／精確吻合） |
| 19 | 【`NEAR_MISMATCH` 裁決】Ch7 L215：2025 全年理論無成長有形市賬率上限 `1.84 倍`（k=10%） | `1.844` 倍（`k=11%` 為 `1.677` 即 `1.68 倍`） | `market_valuation::current_multiples.antill_lee_8_1.theoretical_ptbv_k10_25fy` | PASS（誤報／精確吻合） |
| 20 | 【`NEAR_MISMATCH` 裁決】Ch7 L222：蘋果公司收市價 `US$342.01` | `US$342.01` | `market_valuation::peers[1].close_price` | PASS（誤報／精確吻合） |
| 21 | 【`NEAR_MISMATCH` 裁決】Ch8 L240/257/258：林斌配售套現 `37.9 億港元` | `37.88` 億港元（四捨五入 `37.9`） | `report_metrics::report_summary_metrics.post_q3_events.linbin_sale_hkd_yi` | PASS（誤報／四捨五入吻合） |
| 22 | 【`NEAR_MISMATCH` 裁決】附錄 A L293：近 12 月扣 SBC 後經調整淨利 `188.55 億元` | `188.55` 億元 | `forensic_extras::module_8i_sbc_forensic.2026Q3_TTM.non_ifrs_ex_sbc_yi` | PASS（誤報／精確吻合） |
| 23 | 【`NEAR_MISMATCH` 裁決】`charts_v1.json fig6`：2021/2022/2023/2025 年底市賬率 `[2.81, 1.69, 2.16, 3.4]` | `2.81 / 1.69 / 2.16 / 3.4`（2024 為 `4.22`，2026 12 月為 `2.0`） | `market_valuation::historical_5y[*].pb_close` | PASS（誤報／精確吻合） |
| 24 | 【`NEAR_MISMATCH` 裁決】`charts_v1.json fig6`：基準／牛市情景目標價 `31.08` / `42.54` 港元 | `31.08` / `42.54`（熊市 `20.92`） | `market_valuation::scenarios.base/bull.sotp.target_price_basic_hkd` | PASS（誤報／精確吻合） |
| 25 | Hero KPI 1：2026 首九個月總收入 `3,153.0 億元`（同比 `-7.36%`） | `3,153.0275` 億元 / `-7.36%` | `verified_metrics::periods_verified[2026Q3].scale_yi.revenue` & `cross_period_deltas` | PASS |
| 26 | Hero KPI 2：2026 首九個月歸母淨利 `180.6 億元`（`-48.54%`）、純核心 `73.3 億`（`2.33%`） | `180.6111` 億 / `-48.54%` / `73.3267` 億 / `2.33%` | `report_metrics::income_quality.2026_9M` & `verified_metrics` | PASS |
| 27 | Hero KPI 3：2026 第三季單季 OCF `-230.3 億`、首九個月 `-209.8 億` | `-230.3451` 億 / `-209.8427` 億 | `verified_metrics::standalone_quarters_verified[2026Q3_standalone]` & `periods_verified[2026Q3]` | PASS |
| 28 | Ch2 區域結構：2026 首九個月境外收入佔比 `37.98%`（較 2025 全年 `+4.95pp`） | `37.98%` vs `33.03%`（差 `+4.95pp`） | `report_metrics::segments.2026_9M.region.row_share_pct` & `2025FY` | PASS |
| 29 | Ch2 單機經濟學：2026Q3 手機 ASP `1,486.1 元`（`+39.83%`）、單部毛利 `136.2 元`（`+15.75%`） | `1486.1` / `39.83%` / `136.2` / `15.75%` | `forensic_extras::unit_economics.smartphone_25q3_vs_26q3` | PASS |
| 30 | Ch2 汽車及 AI：2026 首九個月交付 `286,030 輛`、經營虧損 `91.0 億元`（H1 `-57.0`、Q3 `-34.0`） | `286030` / `-9100.0M` / `-5700.0M` / `-3400.0M` | `report_metrics::ev_metrics` | PASS |
| 31 | Ch3 多期盈利：近 12 月財務淨額 `0.3 億`、Q3 單季 `-19.7 億` | `30,432` 千元（`0.304` 億）/ `-1,972,597` 千元（`-19.73` 億） | `report_metrics::income_quality.2026Q3_TTM` & `2026Q3_standalone.net_finance_income_k` | PASS |
| 32 | Ch3 研發資本化重述：3 年攤銷後近 12 月純核心利潤 `161.5 億`、ROCE `13.56%`（原 `12.63%`） | `161.46` 億 / `13.56%` / `12.63%` | `forensic_extras::module_8_roce_rote_rd_restatement.2026Q3_TTM` | PASS |
| 33 | Ch3 基金負債對沖：Q3 基金負債增值 `30.8 億`（佔 `97.02%`）、9M `42.3 億`（佔 `91.51%`） | `30.77` 億（`97.02%`）/ `42.33` 億（`91.51%`） | `forensic_extras::module_8f_fund_finance_impact` | PASS |
| 34 | Ch4 存貨明細：2026 年 9 月底原材料毛額 `589.0 億`（`+145.69%`，佔 `53.14%`）、製成品 `418.8 億`（`-16.39%`） | `589.03` 億（`+145.69%`，`53.14%`）/ `418.83` 億（`-16.39%`） | `report_metrics::inventory_analysis.2026Q3` & `module_8g_inventory_forensic` | PASS |
| 35 | Ch4 營運週轉天數：2026Q3 單季 DIO `103.8 天`、DSO `16.7 天`、DPO `124.6 天`、CCC `-4.1 天` | `103.8` / `16.7` / `124.6` / `-4.1` | `report_metrics::working_capital_days.2026Q3_standalone_avg` | PASS |
| 36 | Ch5 雙口徑現金差：報表廣義 `2,051.6 億` vs 管理層 `1,969.0 億`，差異 `82.6 億` | `2051.65` / `1969.00` / `82.65` | `forensic_extras::module_8f_liabilities_3way.2026Q3.cash_stress_test` | PASS |
| 37 | Ch5 極端壓力測試：扣受限 `42.3 億` 與廣義全債務 `728.8 億` 後淨現金 `1,197.9 億` | `1969.0 - 42.34 - 728.78 = 1197.88` 億 | `forensic_extras::module_8f_liabilities_3way.2026Q3.cash_stress_test` | PASS |
| 38 | Ch5 非受限淨現金與比率：對比借款及租賃淨現金 `1,504.4 億`（佔市值 `27.63%`）、真實有息負債率 `9.46%` | `1504.36` 億 / `27.63%` / `9.46%` | `market_valuation::ev_bridge_rmb_yi` & `report_summary_metrics` | PASS |
| 39 | Ch6 雙表穿透：2025 年底母公司總資產 `1,059.7 億`、預付 `555.8 億`（`+142.96%`）、累計虧損 `-107.7 億`、股份溢價 `1,019.0 億` | `1059.71` / `555.84` / `+142.96%` / `-107.67` / `1018.97` | `forensic_extras::parent_vs_consolidated_forensic.2025FY` | PASS |
| 40 | Ch6 回購對沖：截至 12/11 回購 `135.7 億港元`（計劃 `67.8%`）、Q3 攤薄股數同比淨減 `2.50%` | `135.7` 億 / `67.8%` / `-2.50%` | `report_metrics::report_summary_metrics` & `module_8i_sbc_overhang` | PASS |
| 41 | Ch7 股本與市值：HKEX 基本 `257.41 億股`（A `44.19` ＋ B `213.22`）、總市值 `6,358.1 億港元`／`5,443.8 億人民幣` | `257.4116` 億股 / `6358.07` 億港元 / `5443.81` 億人民幣 | `market_valuation::quote_and_shares` | PASS |
| 42 | Ch7 其他估值倍數：IFRS 市盈率 `22.12 / 22.59 倍`、經調整市盈率 `23.14 / 23.63 倍`、扣 SBC 市盈率 `28.87 倍` | `22.12 / 22.59`、`23.14 / 23.63`、`28.87` | `market_valuation::multiples` & `report_summary_metrics` | PASS |
| 43 | Ch8 治理權重：雷軍經濟權益 `23.49%`、總投票權 `63.96%`（槓桿 `2.72 倍`）、與林斌合計 `73.55%` | `23.49%` / `63.96%` / `2.72` / `73.55%` | `forensic_extras::wvr_governance` | PASS |
| 44 | 附錄 A 評分總計：`21.0 + 11.5 + 10.5 + 16.5 + 10.5 = 70.0 分`（B+ 級） | `70.0`（各維度精確一致） | `forensic_extras::zhang_5dim_scoring` | PASS |
| 45 | 圖表數據核對 `fig2`：7 季純經營核心利潤 `[99.6, 89.3, 67.2, 31.9, 29.5, 22.5, 21.4]` 與利潤率 `[8.95, 7.7, 5.94, 2.73, 2.97, 2.06, 1.99]` | `99.64, 89.32, 67.19, 31.91, 29.49, 22.47, 21.36` & 對應比率 | `report_metrics::income_quality` | PASS |
