# 獨立審計報告 — 聯想集團 00992.HK（Antigravity D4 三層補償回歸）

| 項目 | 內容 |
|---|---|
| 審計對象 | `workspace/report_v1.md`、`workspace/charts_v1.json` → `output/00992_2026H1_zhang_report.{html,pdf}` |
| 確定性閘門（第一層） | `scripts/check_numbers.py` → `workspace/number_check.md`（Round 2：`total=444`, `exact=133`, `rounded=125`） |
| 獨立審計員（第二層） | `zhang-auditor`（`.agents/agents/zhang-auditor.md`，`model: flash`，嚴格唯讀：`read_file`/`send_message`，全新隔離 context） |
| 第 1 輪結論 | **FAIL**（檢出原基線報告遺留 4 項 BLOCKER＋7 項 WARNING，全部修正並重跑 `build_report.py` 與 `check_numbers.py`） |
| 第 2 輪結論 | **PASS**（0 BLOCKER，38/38 抽核 PASS） |

---

## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

**Round 2 複核總結**：
1. **第一輪 4 項 BLOCKER 全數清零**：
   - 第 5 章 `2026-03-31` 槓桿表：`計入認股權證負債後淨現金` 為 `+1.5 億`（精算 `+1.457 億`）、`再加租賃負債` 為 `-2.7 億`（精算 `-2.697 億`），與 `2026-09-30` 之 `-31.6 億` / `-35.4 億` 雙期口徑完全一致。
   - 第 6 章獲現率對照表：`張氏核心利潤獲現率`（`0.76 / 2.00 / 0.68 / 0.82`）與 `經營現金流÷經調整歸母利潤`（`0.76 / 1.96 / 0.82 / 0.91`）兩行完全分拆，且正文與 `[!TLDR]` 均明確區分雙口徑，無分母混用。
   - 第 7 章總股本：`128.26 億股`（`128.3 億股`），基本口徑市值 `HK$2,427 億`（`US$311 億`）及經調整市盈率 `8.7 倍` 與全稀釋 `10.6 倍`（`157.2 億股`）計算吻合。
   - 第 8 章 2029 可換股債券回購：本金 `2.25 億美元`（附錄 D `US$225,042 千`）按換股價 `HK$8.37` 及 `7.8` 匯率折合可轉約 `2.10 億股`（`2.097 億股`），按參考股價 `HK$24.88` 計之內含轉股價值約 `US$6.69 億`，與現金回購總代價 `US$6.60 億`（`US$659,823 千`）實質相當，超出本金差額約 `US$4.35 億`。
2. **`charts_v1.json` 合規性**：`fig1`–`fig6` 高度分別為 `200 / 300 / 300 / 200 / 200 / 200`（全數 ∈ `{200, 240, 300}`），無雙 Y 軸、無雷達圖、無同格柱線混搭，座標軸全數使用中文年月，圖說（`tell`）與來源（`source`）齊備。
3. **方法論與合規性**：核心利潤三支柱閉環無誤（與公司經調整溢利對賬差額 `85,075` 千美元全數對上）；利息保障倍數已拆出保理成本（`7.9 倍` vs 純債務租賃約 `19 倍`）；附註穿透存貨明細、應收賬齡、母公司報表（附註 36(a)）、認沽期權明股實債；異常項目均採「現象→機理→正反兩解→下期驗證」，無「財務造假」定罪字眼；附錄 H 已載明 D4 降級聲明。

---

## BLOCKER 清單

| # | 原文（含位置） | 應為 | 依據檔案欄位 |
|---|---|---|---|
| — | 無 | 無 | — |

### 附：Round 1 已修正之 4 項 BLOCKER 軌跡

| # | Round 1 原文（誤，承襲自 `271e0ff`） | Round 2 修正後 | 依據檔案欄位 |
|---|---|---|---|
| R1-B1 | 第 5 章 `2026-03-31` 計入權證淨負債 `-0.9 億`、再加租賃 `-1.3 億` | `+1.5 億`（精算 `+1.46 億`）／`-2.7 億`（精算 `-2.70 億`） | `raw_extracted.json::periods[2026FY]`（現金 `49.84` − 貸款 `47.41` − 權證 `0.97` − 租賃 `4.15`） |
| R1-B2 | 第 6 章獲現率同列混用 `OCF÷經調整`（`0.76/1.96/0.91`）與 `OCF÷張氏核心`（`0.68`） | 分拆兩行：張氏核心 `0.76/2.00/0.68/0.82`；經調整 `0.76/1.96/0.82/0.91` | `verified_metrics.json` & `report_metrics.json::cash_quality` |
| R1-B3 | 第 7 章 L255 股數 `12.826 億股`（10 倍筆誤） | `128.26 億股` | `report_metrics.json::per_share_and_valuation.shares_outstanding`（`12,826,044,682`） |
| R1-B4 | 第 8 章 L298 2029 CB 轉股價值算式漏乘匯率 `7.8`（誤算為 `US$0.86 億`、差額 `US$5.7 億`） | 約 `2.10 億股`、轉股價值約 `US$6.69 億`（貼近回購價 `US$6.60 億`），超本金差額約 `US$4.35 億` | `forensic_findings.md` §7(g) & 匯率換算驗算 |

---

## WARNING

1. **租賃負債口徑差異之註記建議（第 5 章 L171 vs L176 & 附錄 B L398）**：L171「真實有息負債／總資產」之 `8.8%`（`2026-03-31`）與 `7.9%`（`2026-09-30`）取自 `verified_metrics.json` `true_ibd_ratio_pct`（僅計入非流動租賃負債 `3.05 億`／`2.72 億`）；計入流動＋非流動全額租賃（`4.15 億`／`3.78 億`）則為 `9.0%`／`8.0%`（差約 `0.14pp`），不影響結論。
2. **營運資金變動雙口徑銜接說明（第 6 章 L217 vs 第 4 章 L122–124）**：第 6 章營運資金淨佔用 `US$21.5 億`（存貨 `+88.7`、應收 `+73.9`、應付 `+141.1`）含其他應收／應付及匯兌調整（`report_metrics.json::working_capital_cash_drag_h1fy2027`），與第 4 章純貿易應收／應付變動（`+52.8 億`／`+94.3 億`）口徑不同，可於後續版本加註括號說明。

---

## NOTE

1. **圖表放置位置（`report_v1.md` L111）**：`[[fig:fig3]]` 置於第 3 章分隔線後，後續排版可視閱讀節奏微調至第 2 章內。
2. **券商目標價區間漲幅口徑微差**：正文 L310 按實數 `29.3–46.8` 寫 `55%–147%`，`fig6.tell` 按整數 `29–47` 寫 `53%–148%`。
3. **百分點寫法**：L143「`+2.82 個百分點`」可統一為 `+2.82pp`；正文及附錄表格欄頭均已合規使用中文年月。
4. **認股權證調整後股數與現金流入**：`11.5 億份`（原行使價 `HK$12.31`）調整至 `HK$11.51` 後對應 `12.30 億股`，全數行使可收約 `US$18.15 億`（報告約 `US$18 億`），邏輯自洽。

---

## 數值核對表

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定（PASS/FAIL） |
|---|---|---|---|---|
| 1 | 近 12 個月收入 `US$1,009.7 億`（L30、`fig1` `1009.73`） | `1009.7299` 億 / `100973.0` 百萬 | `verified_metrics::ttm_verified[2027H1_TTM].scale_yi.revenue` / `report_metrics::ttm_to_2026_09_30.revenue_usd_m` | PASS |
| 2 | 2026 年 4–9 月收入同比 `+45.6%`（L30） | `45.56%` | `verified_metrics::cross_period_deltas.yoy_flow_pct.2027H1_vs_2026H1.revenue` | PASS |
| 3 | 近 12 個月經調整歸母利潤 `US$35.8 億`（L31、`fig5` `35.833`） | `3583.3` 百萬 | `report_metrics::ttm_to_2026_09_30.adj_parent_profit_usd_m` | PASS |
| 4 | 近 12 個月列賬歸母利潤 `-US$1.82 億`（L31） | `-1.8212` 億 / `-182.1` 百萬 | `verified_metrics::ttm_verified[2027H1_TTM].scale_yi.net_profit_parent` / `report_metrics::per_share_and_valuation.reported_ttm_parent_usd_m` | PASS |
| 5 | 2026 年 4–9 月列賬歸母利潤 `-12.48 億`（L84、`fig2` `-12.4846`） | `-12,484,580` 千（`-12.4846` 億） | `raw_extracted::periods[2027H1].income_statement.net_profit_parent` | PASS |
| 6 | 2026 年 4–9 月經調整歸母利潤 `24.36 億`（L85、`fig2` `24.3569`） | `2,435,694` 千（`24.3569` 億） | `report_metrics::adjusted_profit_reported.H1FY2027` | PASS |
| 7 | 2026 年 4–9 月張氏核心經營利潤（毛利−三費）`39.2 億`／`6.85%`（L100、L441） | `3,918,688` 千（`6.853%`） | `report_metrics::extra.core_gross_minus_3exp_usd_k` | PASS |
| 8 | 2026 年 4–9 月張氏核心經營利潤（含經常性其他）`33.7 億`（L101、L443） | `3,373,557` 千（`33.7356` 億） | `report_metrics::extra.core_after_recurring_other_usd_k` | PASS |
| 9 | 2026 年 4–9 月張氏核心稅前利潤 `29.33 億`（L86、L101、L445） | `2,933,211` 千（`29.3321` 億） | `report_metrics::extra.core_after_finance_usd_k` | PASS |
| 10 | 2026 年 4–9 月毛利率 `16.25%`（L103 `16.3%`、L375 `16.25%`） | `16.25%` | `verified_metrics::periods_verified[2027H1].ratios.gross_margin_pct` | PASS |
| 11 | 2026 年 4–9 月有效稅率（對經調整稅前）`20.2%`（L105） | `20.19%` | `report_metrics::extra.tax_rate_on_adj_pretax_h1_pct` | PASS |
| 12 | 基建業務（ISG）2026 年 4–9 月利潤率 `9.41%`（L59 `9.4%`、L427、`fig3`） | `9.41%` | `report_metrics::extra.isg_margin_h1_pct` | PASS |
| 13 | 存貨週轉天數 `49.9 / 60.9 / 88.6` 天（L125、L418–420、`fig4`） | `49.9 / 60.9 / 88.6` | `report_metrics::working_capital_days.{FY2025,FY2026,TTM_to_2026H1}.inventory_days` | PASS |
| 14 | 現金週轉週期 `29.0 / 24.9 / 37.5` 天（L128、L418–420、`fig4`） | `29.0 / 24.9 / 37.5` | `report_metrics::working_capital_days.{FY2025,FY2026,TTM_to_2026H1}.cash_conversion_cycle_days` | PASS |
| 15 | 90 天以上應收 `5.90 → 15.34 億`（`+160%`）（L141） | `589,663 → 1,534,141` 千（`+160.2%`） | `report_metrics::receivables_ageing.over_90d_hkd` | PASS |
| 16 | 逾期佔應收總額 `4.18% → 7.00%`（L143） | `4.18% → 7.0%` | `report_metrics::receivables_ageing.overdue_share_of_ar_pct` | PASS |
| 17 | 商譽＋不確定年期商標 `US$66.1 億`／佔總資產 `8.65%`（L149） | `6,613.0` 百萬／`8.65%` | `report_metrics::per_share_and_valuation.goodwill_plus_trademark_usd_m`, `goodwill_pct_of_assets` | PASS |
| 18 | 2025-03-31 商譽佔總資產 `11.15%`（L150） | `11.15%`（`4,933,000 / 44,230,812`） | `verified_metrics::periods_verified[2025FY].red_amber_flags` / `raw_extracted::periods[2025FY]` | PASS |
| 19 | 有形淨資產 `-US$24.9 億`（L151、L260） | `-2,491.4` 百萬（`6,391,821 - 8,883,205`） | `report_metrics::per_share_and_valuation.tangible_equity_usd_m` | PASS |
| 20 | 真實有息負債／總資產 `8.8%`（`2026-03-31`）／`7.9%`（`2026-09-30`）（L171） | `8.83%` / `7.89%` | `verified_metrics::periods_verified[{2026FY,2027H1}].ratios.true_ibd_ratio_pct` | PASS |
| 21 | 非受限現金／短期有息負債 `5.6 倍`（`2026-03-31`）／`17.8 倍`（`2026-09-30`）（L172） | `5.56` / `17.79` | `verified_metrics::periods_verified[{2026FY,2027H1}].ratios.unrestricted_cash_to_st_debt_x` | PASS |
| 22 | 利息保障倍數（核心 EBIT÷含保理利息 `US$4.27 億`）`7.9 倍`（L173） | `7.87` 倍 / 利息 `427,268` 千 | `report_metrics::extra.interest_cover_core_h1_x` / `raw_extracted::periods[2027H1].income_statement.interest_expenses` | PASS |
| 23 | 公司口徑淨現金 `+2.4 億`（`2026-03-31`）／`+5.3 億`（`2026-09-30`）（L174） | `242,493` 千／`530.2` 百萬 | `raw_extracted::periods[2026FY]` 計算 / `report_metrics::extra.net_cash_company_usd_m` | PASS |
| 24 | 計入認股權證後淨現金／（負債）`+1.5 億`（`2026-03-31`）／`-31.6 億`（`2026-09-30`）（L175） | `+1.457 億`（`242,493 - 96,819` 千）／`-3,161.4` 百萬 | `raw_extracted::periods[2026FY]` 計算 / `report_metrics::extra.net_debt_incl_warrant_usd_m` | PASS |
| 25 | 再加租賃負債後淨負債 `-2.7 億`（`2026-03-31`）／`-35.4 億`（`2026-09-30`）（L176） | `-2.697 億`（`+145,674 - 415,414` 千）／`-3,539.4` 百萬 | `raw_extracted` & `report_v1.md` L398 計算 / `report_metrics::extra.net_debt_incl_warrant_lease_usd_m` | PASS |
| 26 | 母公司控制性投資純槓桿倍數 `2.81 倍`（L187） | `2.81` | `verified_metrics::periods_verified[2026FY].parent_vs_consolidated.control_investment_pure_leverage_x` | PASS |
| 27 | 經營現金流 `11.0 / 40.2 / 19.9 / 32.5 億`（L207） | `10.9982 / 40.2371 / 19.9007 / 32.5169` 億 | `verified_metrics::periods_verified` & `ttm_verified[2027H1_TTM].scale_yi.ocf` | PASS |
| 28 | 自由現金流 `-0.5 / 21.6 / 12.1 / 14.7 億`（L209、`fig5` `14.744`） | `-0.5133 / 21.6473 / 12.0656 / 14.744` 億 | `verified_metrics::periods_verified` & `ttm_verified[2027H1_TTM].scale_yi.free_cash_flow` | PASS |
| 29 | 張氏核心利潤獲現率 `0.76 / 2.00 / 0.68 / 0.82`（L211） | `0.76 / 2.0 / 0.68 / 0.82` | `verified_metrics::{periods_verified,ttm_verified}.ratios.core_profit_cash_realization_x` | PASS |
| 30 | 經營現金流÷經調整歸母利潤 `0.76 / 1.96 / 0.82 / 0.91`（L212） | `0.76 / 1.96 / 0.82 / 0.91` | `report_metrics::cash_quality.{FY2025,FY2026,H1FY2027,TTM}_ocf_over_adj` | PASS |
| 31 | 已發行總股數 `128.26 億股`／基本經調整 PE `8.7 倍`（L256–257） | `12,826,044,682` 股／`8.68` 倍 | `report_metrics::per_share_and_valuation.shares_outstanding`, `pe_on_adj_ttm_basic_x` | PASS |
| 32 | 全稀釋股數 `157.2 億股`（`+22.6%`）／全稀釋 PE `10.6 倍`（L258） | `15,723.3` 百萬股／`22.6%`／`10.64` 倍 | `report_metrics::per_share_and_valuation.{fully_diluted_shares_m,dilution_pct_so_far,pe_on_fully_diluted_adj_x}` | PASS |
| 33 | 市賬率 `4.9 倍`（每股淨資產 `HK$3.89`）（L259） | `4.87` 倍／`HK$3.887` | `report_metrics::per_share_and_valuation.{pb_x,bvps_hkd}` | PASS |
| 34 | 全稀釋 `EV/EBIT` `7.3 倍`（`EV US$380 億` ÷ `51.96 億`）（L261） | `7.31` 倍（`38.0` 十億 ÷ `5196.3` 百萬） | `report_metrics::per_share_and_valuation.{ev_usd_bn_fully_diluted,ev_over_adj_ebit_ttm_x}`, `extra.adj_op_ttm_usd_m` | PASS |
| 35 | 自由現金流轉換率 `41%`／`P/FCF` `21.1 倍`（L262、L269、`fig5`） | `41.1%`／`21.1` 倍 | `report_metrics::per_share_and_valuation.{fcf_conversion_ttm_pct,p_fcf_ttm_x}` | PASS |
| 36 | 熊／基準／牛情景股價 `HK$9.9 / 21.4 / 34.7`（L276–278、`fig6`） | `9.9 / 21.4 / 34.7` | `report_metrics::scenarios.{bear,base,bull}.price_hkd` | PASS |
| 37 | 2029 CB 回購可轉股數 `約 2.10 億股`、轉股價值 `US$6.69 億`、超本金差額 `US$4.35 億`（L299、L462） | `2.097` 億股（`2.25042×7.8÷8.37`）、`6.689` 億（`2.097×24.88÷7.8`）、`4.348` 億（`6.59823-2.25042`） | `forensic_findings.md` §7(g) & 附錄 D `US$659,823 千`／`US$225,042 千` 驗算 | PASS |
| 38 | 2026 全年股息 `42.2 港仙`／息率 `2.23%`／派息率 `32.8%`（L237–239） | `42.2` 港仙／`2.23%`／`32.8%` | `report_metrics::extra.{div_yield_fy26_pct,payout_ratio_fy26_pct}` | PASS |
