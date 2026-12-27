## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

**第 2 輪複審總評**：已完成 `workspace/00995/report_v1.md`、`workspace/00995/charts_v1.json`、`workspace/00995/number_check.md`、`workspace/00995/verified_metrics.json`、`workspace/00995/report_metrics.json`、`workspace/00995/raw_extracted.json`、`workspace/00995/market_quotes.json`、`workspace/00995/forensic_findings.md`、`workspace/00995/notes_excerpt.md`、`workspace/00995/market_context.md` 及相關 OCR 原檔之逐項隔離複核。第 3 章盈利品質表（L81–L89）、第 4 章資產負債表重構表（L110–L119）、第 6 章現金流與分紅覆蓋表（L162–L169）、7 張圖表（`fig1`–`fig7`）全部數據點與配置、六條法證鐵律、D4 強制降級聲明、8K 選配紀錄、盲評對照與 v1.1 樣式契約均全數吻合，**無 BLOCKER 缺陷**。

---

## BLOCKER 清單

| # | 原文（含位置） | 應為 | 依據檔案欄位 |
|---|---|---|---|
| — | 無 | — | — |

---

## WARNING

1. **`[[terms]]` 名詞速查表尚有 2 個技術縮寫未收錄**（`report_v1.md` L118、L278、L310–L325）：正文中段出現 `公募 REIT`（L118）、附錄 A 出現 `CROCI`（L278），建議於 `[[terms]]` 補齊 `REIT（不動產投資信託基金）` 與 `CROCI（現金資本回報率）` 兩條白話解釋，以完全滿足 `style-standard.md` §7「名詞速查表覆蓋所有縮寫」之檢核。
2. **第 3 章雙圖章內編號命名習慣**（`report_v1.md` L75、L93 及 `charts_v1.json`）：`style-standard.md` §3 載明「第 3、6 章可各多 1 張，並在章內標明『圖 A／圖 B』」，本報告於第 3 章採用流水號 `圖 2` 與 `圖 3`（與統一渲染器圖表編號一致，不影響渲染與可讀性，可依需求維持或加註圖 A／圖 B）。
3. **2026 首九個月通行費同比 `-2.43%` 與季報含稅明細 `-2.42%` 之微小進位差異**（`report_v1.md` L65）：報告採用不含稅通行費同比 `-2.43%`（與 `report_metrics.json` `37.0726 / 37.9943 - 1 = -2.4261%` 精確一致），而 `00995_2026Q3_ocr.md` p.12–13 路段含稅合計披露 `-2.42%`（`381,976 / 391,468 - 1 = -2.4247%`）。雖兩者各自精確且差值僅 0.01pp，建議於附註或括弧中略作「不含稅口徑」標註以免讀者比對季報表格時產生 0.01pp 疑惑。

---

## NOTE

1. **「兩年」跨期時間區間表述**（`report_v1.md` L7、L27、L107、L112、L119）：報告多處將 2024 年底至 2026 年 9 月底（實際為 21 個月／近兩年）之累計變化（如負債率 +19.29pp、有息負債 +86.44%、廣義經營資產佔比 -14.70pp）簡稱為「兩年」，屬常見閱讀白話簡稱，數值本身精確無誤。
2. **2026 首九個月「17.47 億元」雙重巧合之口徑辨識**（`report_v1.md` L25、L84、L87）：2026 首九個月 `張氏核心利潤（僅扣利息）` 為 `17.4667` 億元、`歸母淨利潤` 為 `17.4743` 億元，四捨五入恰巧均為 `17.47` 億元；報告已於第 3 章盈利品質表分列兩行並於第 3 章正文清楚對比「歸母淨利 +18.29% vs 核心利潤 -5.02%」，概念區隔清晰，無混用疑義。
3. **小數位數格式**：`style-standard.md` §5.1 建議金額保留 1 位小數，而本報告正文與表格遵循 `check_numbers.py` ±0.01 精度規範採用 2 位小數（如 `17.47 億元`、`318.89 億元`），對法證對數零誤差更有利，建議維持現狀。
4. **`number_check.md` 自動掃描之 `NEAR_MISMATCH` / `UNMATCHED` 複核結果**：第一層腳本所列 76 項 `NEAR_MISMATCH` 與 107 項 `UNMATCHED` 均已逐一人工複核，全數係因腳本比對引擎未索引深層巢狀欄位（如 `fvtpl_pre_tax_yi`、`2026Q3_9M_kf_np`、`scenarios_hkd_per_share`）或數據源自附件通函／財報附註明細（如 2026Q3 分路段同比、深高速 OCI 浮虧 `-2.89 億`、寧宣杭負債率 `98.22%`、2027 計劃 `CapEx 43.92 億`）所致，無實質錯數。

---

## 數值核對表

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定（PASS/FAIL） |
|---:|---|---:|---|---|
| 1 | 2026-12-24 H 股收市價 HK$14.78／匯率 0.8524 | 14.78 / 0.852393 | `report_metrics::placement_and_valuation.market_pricing.price_h_hkd`, `fx.rmb_per_hkd` | PASS |
| 2 | A 股收市價 RMB 18.55／A/H 溢價 +47.24%（H 折讓 32.08%） | 18.55 / 47.24 / 32.08 | `report_metrics::placement_and_valuation.market_pricing` | PASS |
| 3 | 第 2 章：2025 全年各路段通行費合計 50.82 億元（508,231 萬元） | 508231 萬元 | `report_metrics::toll_expiry_cliff.total_2025_road_rev_wan_sum` | PASS |
| 4 | 第 2 章：合寧佔比 29.26%、高界+廣宣 28.89%、2029 前累計 59.87% | 29.26 / 28.89 / 59.87 | `report_metrics::toll_expiry_cliff` | PASS |
| 5 | 第 2 章：2026Q3 單季通行費 -8.50%（高界 -29.17%、安慶大橋 -20.30%、泗許 -18.46%、廣宣 -12.35%、寧宣杭 +15.41%） | -8.50 / -29.17 / -20.30 / -18.46 / -12.35 / +15.41 | `report_metrics::ifric12_ex_construction` & `00995_2026Q3_ocr.md` p.12, p.14 | PASS |
| 6 | 第 3 章表（L81）：表觀營業總收入 76.98 / 67.22 / 53.86 / 32.27 / 50.61 / 63.97 | 76.9806 / 67.2157 / 53.8553 / 32.2658 / 50.6051 / 63.9656 | `verified_metrics::periods_verified[*].scale_yi.revenue` & `ttm_verified[2026Q3_TTM]` | PASS |
| 7 | 第 3 章表（L82）：剔除建造服務後核心營收 45.65 / 51.76 / 38.94 / 25.37 / 38.05 | 45.6454 / 51.7649 / 38.9413 / 25.3678 / 38.0495 | `report_metrics::ifric12_ex_construction[*].ex_construction_rev_yi` | PASS |
| 8 | 第 3 章表（L83）：剔除建造服務後真實毛利率 60.09% / 56.90% / 57.04% / 55.92% / 56.74% | 60.09 / 56.9 / 57.04 / 55.92 / 56.74 | `report_metrics::ifric12_ex_construction[*].ex_construction_gm_pct` | PASS |
| 9 | 第 3 章表（L84）：張氏核心利潤（僅扣利息費用）23.69 / 24.37 / 18.39 / 11.55 / 17.47 / 23.44 | 23.694 / 24.3677 / 18.3896 / 11.5459 / 17.4667 / 23.4448 | `verified_metrics::periods_verified[*].scale_yi.core_profit_int_only` & `2026Q3_TTM` | PASS |
| 10 | 第 3 章表（L85）：投資收益與公允價值變動合計 0.37 / 0.84 / 0.91 / 2.22 / 6.11 / 6.04 | 0.3726 / 0.8389 / 0.9114 / 2.2216 / 6.1106 / 6.0381（2025FY-2025Q3+2026Q3） | `raw_extracted::periods[*].income_statement.investment_income` | PASS |
| 11 | 第 3 章表（L86）：FVTPL 稅前公允價值收益 -0.32 / 0.11 / 0.32 / 1.18 / 4.20 | -0.3185 / 0.1068 / 0.3198 / 1.1823 / 4.1957 | `report_metrics::earnings_quality.fvtpl_pre_tax_yi` | PASS |
| 12 | 第 3 章表（L87）：表觀歸母淨利潤 19.10 / 18.77 / 14.77 / 10.08 / 17.47 / 21.48 | 19.0978 / 18.7745 / 14.7723 / 10.0818 / 17.4743 / 21.4765 | `verified_metrics::periods_verified[*].scale_yi.net_profit_parent` & `2026Q3_TTM` | PASS |
| 13 | 第 3 章表（L88）：扣非歸母淨利 17.89 / 13.74 / 9.11 / 14.21 / 18.37 | 17.8881 / 13.7369 / 9.1114 / 14.2145 / 18.3657 | `report_metrics::earnings_quality.non_recurring_and_kf_yi` | PASS |
| 14 | 第 3 章表（L89）：核心利潤佔營業利潤比重 87.45% / 83.91% / 95.11% / 77.36% / 73.83% / 69.84% | 87.45 / 83.91 / 95.11 / 77.36 / 73.83 / 69.84 | `verified_metrics::periods_verified[*].ratios.core_profit_share_of_op_pct` & `2026Q3_TTM` | PASS |
| 15 | 第 3 章（L96）：2026Q3 單季表觀淨利 +43.21%（7.40 億）、核心利潤 -14.26%、剔 FVTPL 稅前 +0.52%（簡化淨利 -1.41%） | 43.21 / 7.4002 / -14.26 / 0.52 / -1.41 | `report_metrics::earnings_quality` & `verified_metrics::cross_period_deltas` | PASS |
| 16 | 第 3 章（L97）：FVTPL 佔 PBT 17.54%（單季 30.67%）、佔總投資收益 68.66%、2025 實際稅率 28.68% | 17.54 / 30.67 / 68.66 / 28.68 | `report_metrics::earnings_quality` | PASS |
| 17 | 第 4 章表（L111–112）：總資產 275.38 / 304.44 / 321.76 / 318.89；廣義經營資產佔比 96.66% / 94.68% / 83.31% / 81.96% | 275.3809 / 304.4384 / 321.7617 / 318.893；96.66 / 94.68 / 83.31 / 81.96 | `verified_metrics::periods_verified[*].scale_yi` & `report_metrics::bs_structure_and_leverage` | PASS |
| 18 | 第 4 章表（L113）：特許經營權等無形資產 191.12 / 195.99 / 197.40 / 200.29（佔總資產 62.81%） | 191.118 / 195.993 / 197.396 / 200.290（62.81%） | `raw_extracted::periods[*].balance_sheet.concession_intangible_assets` / `intangible_assets_ex_goodwill` | PASS |
| 19 | 第 4 章表（L114）：貨幣資金（含受限／定存）46.45 / 52.47 / 42.03 / 34.79（3M+ 定存/受限 24.87→1.11 億） | 46.4497 / 52.471 / 42.0329 / 34.7912（24.8664→1.1108） | `verified_metrics::periods_verified[*].scale_yi.monetary_funds` & `raw_extracted[*].balance_sheet.restricted_cash` | PASS |
| 20 | 第 4 章表（L115）：投資資產合計 9.19（3.34%）/ 16.19（5.32%）/ 53.69（16.69%）/ 57.52（18.04%） | 9.1914 / 16.19 / 53.6877 / 57.5212 | `verified_metrics::periods_verified[*].scale_yi.investment_assets` & `report_metrics` | PASS |
| 21 | 第 4 章表（L116–118）：2026-09-30 聯營 35.07 / FVOCI 8.81 / FVTPL 13.64（2024–2026H1 各明細均對齊） | 35.0693 / 8.8108 / 13.6411（及前各期 1.66/4.80/34.74；0.08/3.40/8.79；7.45/7.98/10.16） | `raw_extracted::periods[*].balance_sheet` & `report_metrics::bs_structure_and_leverage.2026Q3_investment_breakdown_yi` | PASS |
| 22 | 第 4 章表（L119）：真實有息負債 82.18 / 145.57 / 153.66 / 153.20（兩年 +86.44%、+71.03 億） | 82.175 / 145.567 / 153.6567 / 153.2048（+86.44%、+71.0298） | `verified_metrics::periods_verified[*].scale_yi.true_ibd_incl_lease` & `report_metrics` | PASS |
| 23 | 第 4 章（L127–128）：山東高速成本 30.19 億、分紅 1.42 億（4.70%）；深高速成本 11.64 億、浮虧 -2.89 億（-24.83%）；母公司留存收益 113.14 億（10.03 倍） | 3018.71M / 1.42 億（4.70%）；11.64 億 / -2.89 億（-24.83%）；113.138 億（10.03 倍） | `notes_excerpt.md` L50–51 & `report_metrics::parent_and_governance` | PASS |
| 24 | 第 5 章（L141–147）：負債率 34.89%→56.85%→54.18%；短債比 3.63 倍；保障 10.63 倍；2027 CapEx 43.92 億（CapEx/D&A 3.28 倍） | 34.89 / 56.85 / 54.18 / 3.63 / 10.63 / 43.9189 / 3.28 | `verified_metrics[2026Q3].ratios` & `report_metrics::concession_capex_fcf` | PASS |
| 25 | 第 6 章（L158）：統一中國準則核心利潤獲現率 1.28 / 1.33 / 1.45 / 1.49 / 1.52 倍（擬港準則 1.40 倍） | 1.28 / 1.33 / 1.45 / 1.49 / 1.52（1.40） | `report_metrics::cas_vs_hkfrs_normalization` | PASS |
| 26 | 第 6 章表（L164–166）：OCF 27.98 / 32.62 / 30.66；CapEx 23.69 / 22.02 / 13.38 / 43.92；FCF 4.29 / 10.60 / 17.28 / -13.26 | 27.9827 / 32.6198 / 30.6567；23.6882 / 22.0219 / 13.3772 / 43.9189；4.2946 / 10.598 / 17.2795 / -13.2622 | `verified_metrics` & `report_metrics::concession_capex_fcf` | PASS |
| 27 | 第 6 章表（L167–168）：年度分紅 10.32（2024 建議）/ 11.28（2025 建議）/ 11.02（2027 扣非 60%）；FCF 覆蓋 0.42x / 0.94x / 1.53x / 缺口 -24.28 億 | 10.3199 / 11.2767 / 11.0194；0.42 / 0.94 / 1.53 / -24.2816 | `raw_extracted[2025FY].notes` & `report_metrics::concession_capex_fcf` | PASS |
| 28 | 第 6 章（L177）：擴股後 17.62 億股，扣非 60% 派息 0.6255 元（股息率 4.96%）vs 表觀 60% 派息 0.7315 元（5.81%） | 17.6168 億股 / 0.6255 / 4.96 / 0.7315 / 5.81 | `report_metrics::placement_and_valuation.placement_20261217` | PASS |
| 29 | 第 7 章表（L189–196）：6 家港股同業估值與中位數／百分位（PB 1.623x 第 100 分位、中位數 0.631x；股息率 5.24% 第 20 分位、中位數 7.13%） | 1.623 (100.0) / 0.631；5.24 (20.0) / 7.13 | `market_quotes.json` & `verified_metrics::market_valuation` | PASS |
| 30 | 第 7 章（L203）：對美債 10Y（5.028%）利差 +21.2 bps；對中國 10Y（1.56%）利差 +368.0 bps | 5.028 / 21.2 / 1.56 / 368.0 | `report_metrics::placement_and_valuation.market_pricing` & `verified_metrics` | PASS |
| 31 | 第 7 章 & 附錄 C（L206–208、L295–297）：悲觀／中性／樂觀 PE 對應價 HK$9.78 / HK$12.84 / HK$15.90（-33.8% / -13.1% / +7.6%） | 9.78 / 12.84 / 15.90（-33.8 / -13.1 / +7.6） | `report_metrics::placement_and_valuation.scenarios_hkd_per_share` | PASS |
| 32 | 第 8 章事件一（L217–219）：定增 53,087,876 股 @ HK$13.03（折讓 -14.05%）、募資 HK$6.92 億（RMB 5.90 億）、總股本 +3.11%、EPS 攤薄 -3.01% | 53087876 / 13.03 / -14.05 / 691.74M / 589.63M / 3.11 / -3.01 | `report_metrics::placement_and_valuation.placement_20261217` & `ann_20261217_hshare_ocr.md` | PASS |
| 33 | 第 8 章事件四（L235–237）：寧宣杭增資 7,140 萬元、負債率 98.22%、淨利率 1.24%、佔 Q3 現金 2.05% | 7,140 萬 / 98.22% / 1.24% / 2.05% | `report_metrics::parent_and_governance` & `ann_20261222_nxh_ocr.md` | PASS |
| 34 | 第 8 章事件五（L241）：交控財務公司存款/授信上限 60 億（1.72x 現金）、已歸集 3.19 億（7.58%）；關聯採購 9.35 億（41.91%） | 60 億 / 1.72x / 3.1861 億 / 7.58% / 9.3502 億 / 41.91% | `report_metrics::parent_and_governance` & `raw_extracted` | PASS |
| 35 | 附錄 B（L285–289）：盲評 70/88/90/62（72–78，中樞 75）→ 解盲 73/85/82/64（76/100） | 70/88/90/62 (72–78) → 73/85/82/64 (76) | `forensic_findings.md` Step 0 & Step 7.1 | PASS |
| 36 | 附錄 D（L302）：CAS vs HKFRS 歸母淨利差 0.21 萬（2025FY）／77.54 萬（2026H1）；淨資產差 2,673.16 萬／2,563.04 萬 | 0.21 / 77.54 / 2673.16 / 2563.04 | `report_metrics::cas_vs_hkfrs_normalization` | PASS |
| 37 | 圖表 `fig1`（h=300）：路費到期佔比 `[30.98, 28.89, 14.24, 25.89]`；2026Q3 同比 `[-29.17, -20.30, -18.46, -12.35, 15.41]` | 30.98, 28.89, 14.24, 25.89；-29.17, -20.30, -18.46, -12.35, 15.41 | `charts_v1.json::fig1`, `report_metrics`, `00995_2026Q3_ocr.md` | PASS |
| 38 | 圖表 `fig2`（h=300）：表觀與剔除建造營收及毛利率 5 期序列（35.63%→42.66% vs 60.09%→56.74%） | 35.63, 36.71, 43.82, 43.97, 42.66 vs 60.09, 54.53, 56.9, 55.92, 56.74 | `charts_v1.json::fig2`, `report_metrics::ifric12_ex_construction` | PASS |
| 39 | 圖表 `fig3`（h=240）：表觀淨利 `[18.77, 10.08, 17.47, 7.40]`、扣非 `[17.89, 9.11, 14.21, 5.10]`、FVTPL `[0.11, 1.18, 4.20, 3.01]` | 18.77, 10.08, 17.47, 7.40 / 17.89, 9.11, 14.21, 5.10 / 0.11, 1.18, 4.20, 3.01 | `charts_v1.json::fig3`, `report_metrics::earnings_quality` | PASS |
| 40 | 圖表 `fig4`（h=300）：經營/投資佔比 `[96.66..81.96]` / `[3.34..18.04]`；有息債/貨幣資金 `[82.18..153.20]` / `[46.45..34.79]` | 96.66..81.96 / 3.34..18.04 / 82.18..153.20 / 46.45..34.79 | `charts_v1.json::fig4`, `report_metrics::bs_structure_and_leverage` | PASS |
| 41 | 圖表 `fig5`（h=300）：資產負債率 `[34.89, 53.25, 56.85, 54.18]`；CapEx/D&A `[2.30, 1.65, 0.86, 1.00, 3.28]` | 34.89, 53.25, 56.85, 54.18 / 2.30, 1.65, 0.86, 1.00, 3.28 | `charts_v1.json::fig5`, `verified_metrics`, `report_metrics` | PASS |
| 42 | 圖表 `fig6`（h=300）：統一 CAS 獲現率 `[1.28, 1.33, 1.45, 1.49, 1.52]`；FCF `[4.29, 10.60, 17.28, -13.26]` | 1.28, 1.33, 1.45, 1.49, 1.52 / 4.29, 10.60, 17.28, -13.26 | `charts_v1.json::fig6`, `report_metrics::cas_vs_hkfrs_normalization` & `concession_capex_fcf` | PASS |
| 43 | 圖表 `fig7`（h=300）：同業 PB `[1.623..0.382]`、股息率 `[5.24..7.82]`、美債 5.03%、中債 1.56% | 1.623..0.382 / 5.24..7.82 / 5.028 / 1.56 | `charts_v1.json::fig7`, `market_quotes.json` | PASS |
