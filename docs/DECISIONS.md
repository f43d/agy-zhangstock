# Architecture Decision Records (DECISIONS.md)

本文件記錄 `agy-zhangstock` 的關鍵架構與方法論決策（ADR），採 `/call-it-a-day` 精簡慣例維護。

## ADR-001：`$0 Upgrade Pack (HKEX / A-Share Edition)` — 零付費確定性估值與利差計算
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - 擴充 `scripts/fetch_market.py`，新增 `--peers`、`--sector` 與免費 10 年期美債殖利率基準（`^TNX` 收盤價 ÷ 10，適用於聯繫匯率下的港股股息率利差 `Dividend Yield − 10Y Rf`）。
  - 在 Python 端確定性計算 `Trailing P/E`、`Forward P/E`、`P/B`、`EV/EBITDA`（銀行業依 `references/industry-matrix.md` 自動設為 `null` 並標註禁用，改由 `P/TBV`、`ROTCE`、`NIM`、`CET1` 替代）、`Dividend Yield`、`Operating Margin`、`ROE`、`1Y Return` 之同業中位數、相對中位數偏離（%）與標的百分位排名（含端點中位秩公式，0–100）。
  - 於 `scripts/verify_financials.py` 新增純附加式 `--market-quotes` 參數，將上述確定性估值區塊併入 `verified_metrics.json`（`market_valuation`），完全不更動既有會計計算與四大恆等式核驗邏輯。
- **理由**：嚴守零心算與 `$0` 零付費資料棧（不引入 OpenBB、FMP 或 Polygon 付費金鑰），讓第 7 章（「現在貴不貴？」）全部數字可由 `check_numbers.py` 溯源。

## ADR-002：Chicago Booth 風格盲評數值檢驗（Blinded Numeric Pass）
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - 新增純 Python 標準庫腳本 `scripts/blind_metrics.py`，讀取 `workspace/<code>/verified_metrics.json`（及可選 `report_metrics.json`），遞迴移除公司名稱、股票代碼、Yahoo 代碼與日曆年份／日期（替換為 `Company X`、`Peer 1..N`、`Period T-k..Period T`），輸出 `workspace/<code>/blinded_metrics.json`。
  - 在 `SKILL.md`（Phase 1–2）與 `.agents/agents/zhang-forensic.md`（Step 0）強制要求法證偵探於看見公司名稱與管理層敘事之前，先僅依 `blinded_metrics.json` 評估純核心利潤品質、獲現率、營運資金與槓桿軌跡，並鎖定盲評初判於 `forensic_findings.md` 頂端；解盲後僅可附加「解盲校正說明」，不得回頭篡改原判。
- **理由**：對抗大型模型對知名藍籌／龍頭股的先驗敘事偏誤（brand-name halo bias），讓張新民「預設報表存疑」的法證精神落實為可稽核的結構化步驟。

## ADR-003：`TradingAgents` 風格雙回合多空對抗辯論與 Risk Manager 裁決
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - 新增 `.agents/agents/zhang-bull.md` 與 `.agents/agents/zhang-bear.md` 兩個嚴格唯讀子代理，於 `SKILL.md` 新增 **Phase 2.5** 兩回合對抗辯論（Round 1 並行立論 → Round 2 並行反駁），嚴格限定僅引用 `verified_metrics.json`、`blinded_metrics.json`、`forensic_findings.md` 與 `market_context.md`，並將完整紀錄存於 `workspace/<code>/debate_transcript.md`。
  - 兩名辯手預設配置為 `model: flash`（與 `zhang-market`、`zhang-auditor` 一致），保留 `pro`（Gemini Neon）配額予 `zhang-forensic` 與主編裁決。
  - 主編兼任 **Risk Manager**，將辯論結果直接收斂至既有 Hero `> [!VERDICT]`（五級建議＋三要素）與第 9 章量化破位／升級觸發指標，不改動 `references/style-standard.md`（v1.1）之 9 章版型與 9 元件契約。
- **理由**：在不破壞既有 9 章繁體中文 PDF/HTML 排版契約的前提下，以結構化對抗壓力測試減少單一視角盲點，並強化第 9 章修正表的可執行性。

## ADR-004：PDF 頁尾自動顯示報告生成日期與頁碼
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - 於 `.agents/skills/zhang-financial-analysis/assets/theme.css` 的 `@page` 區塊加入 `@bottom-left`（`__REPORT_FOOTER__`）與 `@bottom-right`（`第 X / Y 頁`）CSS Paged Media 頁尾樣式（`7.5pt` `#6B7280` 附 `0.5pt` `#E5E7EB` 頂線，底部邊界 `15mm`）。
  - 於 `scripts/build_report.py` 載入 `theme.css` 時自動將 `__REPORT_FOOTER__` 替換為 `{title} · 報告生成日期：{created_date}`（優先取 front matter `created_at`／`date`，預設為執行當日 `YYYY-MM-DD`）。
- **理由**：讓每份獨立傳閱或歸檔的 PDF 皆於每頁頁尾明確標示生成日期與頁數，同時相容 Chromium 列印與 WeasyPrint 渲染，且不新增任何正文 HTML 元件。

## ADR-005：採納 `f43d/antigravity-scaffold`（`v1.0.0`，`template=python`）統一專案骨架與 `/call-it-a-day` 流程
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - 引入 `SCAFFOLD-VERSION`、`CLAUDE.md`、`.agents/agents/{planner,executor,reviewer}.md`、`.agents/skills/{bootstrap,call-it-a-day,new-project,resume,review-change}/`、`scripts/{end-of-day.py,check_rules_sync.py,sync_scaffold.py}` 及 `docs/{HANDOFF.md,AI-WORKFLOW.md,CODE-COMMENTS.md,PERMANENCE.md,sessions/}`，並於 `AGENTS.md` 補齊跨專案共享規則段。
  - 為相容本倉 `scripts -> .agents/skills/zhang-financial-analysis/scripts` 相對符號連結，於 `check_rules_sync.py` 與 `end-of-day.py` 加入符號連結安全之專案根目錄回退（`Path.cwd()`／`os.getcwd()`）。
- **理由**：與 `f43d` 旗下所有 Antigravity 專案對齊統一的規則檢查、版本追蹤（`sync_scaffold.py`）與每日收工快照（`/call-it-a-day`）流程，同時保留本倉既有的張氏法證結構與符號連結設計。

## ADR-006：混合儲存架構（GitHub 輕量可攜式記憶 ＋ Google Drive 長期重型快取與歸檔）
- **日期**：2026-12-23
- **狀態**：已採納
- **決策**：
  - **GitHub（`f43d/agy-zhangstock`）— 可攜式純文字記憶**：僅追蹤程式碼、技能、樣式資產、`companies/<code>_<公司>/stance.md`、輕量結構化 JSON 與已消化法證底稿（`workspace/<code>/`）以及 NotebookLM 專用 `.md`（`output/`）。以 `.gitignore` 排除重型原始 PDF、OCR 轉錄檔（`workspace/**/*_ocr.md`、`workspace/mineru_*/`）與渲染成品（`output/*.pdf`、`output/*.html`）。
  - **Google Drive（`Zhang-Stocks/`）— 長期重型快取與歸檔**：建立並掛載專案資源 `Zhang-Stocks/`，採 `<code>_<公司名>/{raw_pdfs/, ocr_cache/, reports/<period>/}` 分層結構。
  - **標準庫同步腳本與增量差異模式**：新增 `scripts/sync_gdrive.py`（`--status`、`--pull <code>`、`--push <code> --period <period>`），支援 `<code>_` 前綴匹配（防 `匯`/`滙` 異體字重複建夾）、冪等 `update`/`upload` 與未連線時優雅降級（退出碼 0）；更新 `SKILL.md` Phase 0／1／5 導入增量差異模式（Incremental Delta Mode）與審計後自動歸檔。
- **理由**：保持 Git 倉庫輕量且跨 AI harness 100% 可攜，同時避免未來季度／中期重跑時重複下載 PDF 或重複支付 OCR 費用，且對 Google Drive 零硬依賴。

## ADR-007：選配跨平台分段流程（草擬／完成）與零折損並行提速
- **日期**：2026-12-27
- **狀態**：已採納
- **決策**：
  - 保留預設一句話全流程（「用張氏框架分析 `<代碼>`」）為單標的最高品質路徑；另增設選配兩段式流程（`DRAFT_SOP.md`「草擬 `<代碼>`」於 Gemini Tasks 獨立配額池產出底稿 → `finalize-report`「完成 `<代碼>`」回 Antigravity 執行 D4 唯讀審計、Chrome A4 PDF 渲染與 Drive 歸檔）。
  - 流水線改為 Phase 1 並行抽取＋行情、>80 頁財報兩段式 `--pages` 精準 OCR、Phase 3 並行產出圖表與正文，並於 Phase 4 審計通過後再單次渲染 PDF。
- **理由**：在不犧牲 D4 獨立審計、確定性恆等式門禁與 A4 排版品質的前提下，將單份報告耗時由 ~30 分鐘壓縮至 ~12–16 分鐘，並於 Antigravity 配額吃緊時可無縫借用 Gemini Web 獨立配額池。
