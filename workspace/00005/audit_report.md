## 結論

AUDIT_VERDICT: PASS

本期審計為「同廠異模型（主編 Pro vs 審計 Flash）+ 確定性腳本」降級版，非跨廠家交叉核驗。

**2026-12-23 `$0 Upgrade Pack` 全流程重跑審計綜評**：本次依新版 SOP 完整重跑 `00005.HK`，涵蓋即時免金鑰行情與 4 家銀行同業確定性中位數／分位數（`fetch_market.py --peers 02888,02388,BARC.L,D05.SI --sector bank`）、`^TNX` 10 年期美債無風險利差（`-23.1 bps`）、`verify_financials.py --market-quotes`（11 期會計恆等式全數 PASS）、Chicago Booth 脫敏盲評（`blind_metrics.py` → `blinded_metrics.json`，初評 80 分，解盲維持 80 分）、兩輪多空對抗辯論（`debate_transcript.md`）與風險經理裁決映射，並執行 `build_report.py` 與 `check_numbers.py`（確定性比對抽取 **675** 項數值、JSON 自動命中率升至 **87.1%**（`508 EXACT + 80 ROUNDED`），**14** 項 `NEAR_MISMATCH` 經逐一人工核驗全數屬腳本正則跨欄誤配，**零 BLOCKER**）。

---

## BLOCKER 清單

無

---

## WARNING

無

---

## NOTE

1. **確定性閘門 `NEAR_MISMATCH`（14 項）逐一核對結論（全數屬腳本正則跨欄誤配，非報告錯誤）**：
   - `L19` / `L246` `13.5%`：CET1 下調觸發閾值。
   - `L27` / `L139` `0.5pp`：2027 元旦巴塞爾 3.1 預計 CET1 回補上限（`+0.4–0.5pp`）。
   - `L91` `28.5%`：2026H1 交易賬 VaR 較 2025 年底升幅（`$50.0m / $38.9m - 1 = +28.53%`）。
   - `L141` / `L230` `4.25%`：英國監管最低槓桿率 `3.25% + 1.0%` 緩衝（L141）及英國央行 12 月基準利率（L230）。
   - `L150` `7.625%`：2026 年 11 月新發 AT1 票息（見 `market_context.md`）。
   - `L163` `1.48 倍`：控股母公司扣減淨利息及 AT1 票息後淨盈餘對普通股派息覆蓋倍數（`$17,178m / $11,581m = 1.483x`）。
   - `L165` `2.22 倍`：吻合 `report_metrics.json::forensic_extras.parent_and_8f.parent_2025FY.distributable_reserves_vs_2025_payout_x = 2.22`。
   - `L184` `HK$14.84`：2027 共識預測 EPS（`market_context.md`）。
   - `L226` `56.0 億美元`：馬多夫案申索上限（`scale_yi_usd.madoff_claim_max_yi = 56.0`）。
   - `L248` `1.58 倍`：股價回調至 `HK$110` 觸發線對應之備考市賬率（`110 / 69.83 = 1.575x ≈ 1.58x`）。
   - `L343` `0.04%`：POCI 佔總貸款比（`350 / 1,041,209 = 0.0336% < 0.04%`）。
2. **升級組件與版式護欄核驗**：
   - `references/style-standard.md`（v1.1）與 `assets/theme.css` 均未改動；9 章結構、6 張圖表與 9 大版式元件維持原樣。
   - `EV/EBITDA` 依 `industry-matrix.md` 於銀行業強制禁用（`disabled: true / null`）；全部同業中位數、百分位與 `Div Yield − 10Y Rf` 利差均由 `fetch_market.py` 與 `verify_financials.py` 確定性計算，零心算。

---

## 核心新增數值核對表（2026-12-23 重跑增量）

| # | 報告數字與口徑 | 底稿值 | 依據檔案／欄位 | 判定 |
|---:|---|---:|---|---|
| 1 | Hero L6：2026-12-23 收市價 `HK$123.00`、匯率 `7.8370` | `123.0` / `7.837` | `report_metrics.json::market_and_valuation` | PASS |
| 2 | 第 7 章 L177：總市值 `HK$21,036.1 億` / `US$2,684.2 億` | `2,103.61 bn` / `268.42 bn` | `report_metrics.json::market_and_valuation` | PASS |
| 3 | 第 7 章 L181–182：財報 P/TBV `1.67 倍`（`HK$73.75`）、備考 `1.76 倍`（`HK$69.83`） | `1.67` / `73.75` / `1.76` / `69.83` | `report_metrics.json::market_and_valuation` | PASS |
| 4 | 第 7 章 L183–184：TTM PE `10.12x`（YF `10.15x`，中位 `10.785x`，25% 分位）、Forward PE `8.29x`（中位 `9.345x`，`-11.29%`，25% 分位） | `10.15 / 10.785 / 25.0`、`8.29 / 9.345 / -11.29 / 25.0` | `verified_metrics.json::market_valuation.peer_comparison` | PASS |
| 5 | 第 7 章 L185：現金息率 `4.78%`（同業 100% 分位，中位 `3.59%`）、`^TNX 5.011%`、利差 `-0.23%`（`-23.1 bps`）、TSR `5.53%` | `4.78 / 100.0 / 3.59`、`5.011 / -0.23 / -23.1`、`5.53` | `verified_metrics.json::market_valuation` & `report_metrics.json` | PASS |
| 6 | 第 7 章 L198：市淨率 `1.546x` 較同業中位 `1.253x`（`+23.38%`，75% 分位）；`EV/EBITDA` 禁用 | `1.546 / 1.253 / 75.0`、`disabled: true` | `verified_metrics.json::market_valuation.peer_comparison` | PASS |
| 7 | 附錄 E & `fig6`：熊市 `HK$90.8`（`-26.2%`）、基準 `HK$136.2`（`+10.7%`，折讓 `9.7%`）、牛市 `HK$157.1`（`+27.7%`） | `90.8 / -26.2`、`136.2 / 10.7 / 9.7`、`157.1 / 27.7` | `report_metrics.json::market_and_valuation.scenarios_hkd` | PASS |
