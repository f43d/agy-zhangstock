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

## ADR-008：美股完全分叉至 `f43d/agy-usstock`（不硬塞張氏框架）
- **日期**：2026-12-23（`agy-usstock` commit `402582f`）
- **狀態**：已採納
- **背景**：美股 US GAAP 無常規母子公司雙表、SBC 推高 OCF、回購可致負淨資產，且 SEC EDGAR 免費提供結構化 XBRL。
- **決策**：保留 `agy-zhangstock` 專攻中港股（A 股／HKEX），另建隔離兄弟倉庫 `f43d/agy-usstock`（僅繼承視覺樣式與多代理審計紀律，底層數學全為原生 US GAAP）。

## ADR-009：延後實作 `vals-ai/finance-agent` 風格基準評測套件
- **日期**：2026-12-24
- **狀態**：延後（Deferred）
- **決策**：先於 `docs/HANDOFF.md` 留檔（`tests/eval_zhang_benchmark.py`），待需要 A/B 比較不同 LLM 或 OCR 引擎時，直接從已審計之 15 隻港股報告庫抽取 10–15 題黃金考題實作。

## ADR-010：徹底跳過 OpenBB（與 Dexter / FinRobot），維持 `$0` 輕量直連架構
- **日期**：2026-12-24
- **狀態**：已採納
- **背景**：評估免費層 OpenBB 發現其底層仍只路由回 `yfinance`、`SEC`、`FRED`；商業數據須另購月費 API（FMP / Massive）；且 OpenBB Inc. 於 2026 年 8 月宣布逐步結束運作並將 `openbb 5.0.0` 移交 `OpenBQ`（精簡 16 個擴充）。
- **決策**：兩套倉庫均不導入 `openbb`；美股採 `edgartools`＋`yfinance`＋FRED/`^TNX`，中港股維持 `fetch_reports.py`＋`yfinance`＋`^TNX` 零訂閱成本方案。

---

## 歷史基礎決策回溯（2026-11-29 至 2026-12-21，含 `cheungstock@271e0ff` 移植期）

> 更多細節請參照各歷史專檔：`docs/DESIGN.md`、`docs/DESIGN-fetch-reports.md`、`docs/ADAPTATIONS.md`、`docs/PORTING.md`、`docs/PORTING-REGRESSION.md`、`docs/SESSION-LOG.md` 與 `docs/PROJECT_STORY.md`。

## ADR-011：確立張氏「預設報表存疑＋確定性 Python」雙層防線
- **日期**：2026-11-29（`5c387fa`、`1287677`、`d30c7c2`）
- **狀態**：已採納
- **背景**：海康威視（`002415`）2026H1 網傳報告核驗揭露五大盲區（存貨產成品漏穿透、缺母公司雙表、PE 基金浮盈與政府補助誤判、利息保障倍數因匯兌分母算錯逾四倍、隱藏關聯低息與籌碼減持）。
- **決策**：嚴格執行五條法證鐵律——禁止大模型心算（一律經 `verify_financials.py`＋`compute_report_metrics.py` 計算並通過退出碼 `0` 之恆等式硬門禁）、數字必溯頁碼、風險≠造假（四段論）、強制鑽取附註與母公司報表、禁雙 Y 軸／柱線混搭／雷達圖。
- **代價與取捨**：流程較慢、腳本維護要求更高，但徹底切斷幻覺算錯與武斷指控風險。

## ADR-012：通俗化雙層寫作規範 v2＋重大事件專章
- **日期**：2026-12-19（`7e53a3e`、`094591f`）
- **狀態**：已採納
- **背景**：初版報告（`00992` `v0_legacy.pdf`）塞滿縮寫與濃縮結論，無財經基礎讀者無法看懂公司本質。
- **決策**：正文改採「一頁看懂＋一句話結論＋6 白話 KPI＋關鍵詞速查＋每章一句話＋每圖一句解讀」，強制增設重大事件章（第 8 章）與下期量化觸發表（第 9 章），所有原始附表與技術日誌收進文末可折疊附錄。
- **代價與取捨**：報告篇幅拉長至 10–18 頁、Token 消耗提高，但顯著改善零基礎可讀性。

## ADR-013：吸收 *Company Valuation Under IFRS 2e.*（`CVUFR 2e`）與港股多行業徹底重構
- **日期**：2026-12-19（`05e89c4`）
- **狀態**：已採納
- **背景**：原版 A 股框架直接套用於香港銀行、保險、零售（HKFRS 16）、電訊信託（SSU）或高速公路（IFRIC 12 / A+H）會導致嚴重失真。
- **決策**：整合 `CVUFR 2e`（Nick Antill & Kenneth Lee）法證透鏡（P0+P1＋觸發式 P2 選配 `A13/A14/A15`），並強制依 `references/industry-matrix.md` 徹底重構指標（如銀行禁存貨／毛利率／EV/EBITDA、小米修復 WVR A+B 總股本）。
- **代價與取捨**：行業配置複雜度上升，須以多行業真實標的（截至 2026-12-29 共 15 隻港股）持續回歸校驗。

## ADR-014：PDF 解析鏈演進：MinerU → Mistral → 阿里雲 `qwen3.5-ocr` 主力＋切片防卡死
- **日期**：2026-11-29（`d82c478`、`db878a0`）→ 2026-12-20~21（`409c212`、`c03dbc8`）
- **狀態**：已採納
- **背景**：百頁財報長期追蹤下 Mistral API 費用高昂；且大檔在 PDFium 上曾出現 `SIGSEGV` 與逾時掛起。
- **決策**：確立三層 OCR 鏈——第一順位改為阿里雲百煉 **`ocr_qwen.py`（`qwen3.5-ocr`）**，備援 `ocr_mistral.py` 與本地 `mineru`，並以 `slice_ocr.py` 分批切片防崩潰。
- **結果與教訓**：據專案使用紀錄節省近九成費用；但滙豐（`00005`）實戰仍抓出 3 宗 `qwen3.5-ocr` 數字誤讀（均靠恆等式硬門禁與原文對帳攔截），證明「低價 OCR＋硬門禁」優於盲信單一引擎。開源版須保留可切換 Provider 設計。

## ADR-015：移植為原生 Google Antigravity 倉庫並解耦個人綁定
- **日期**：2026-12-20~21（`f73e66d`、`816b112`、`31764b4`、`a647e3b`）
- **狀態**：已採納
- **背景**：由早期 OpenCode 專案 `cheungstock@271e0ff` 遷移至支援雲端 Remote Agents 的 Antigravity 環境。
- **決策**：建立獨立 `.agents/` 原生骨架，解耦個人券商與 Notebook 綁定，並補入 `tests/test_pipeline.py` 單元測試套件。

## ADR-016：統一視覺排版規範與雙軌輸出（PDF/HTML＋NotebookLM `.md`）
- **日期**：2026-12-20（`094591f`、`36e8ebd`、`8fb7a96`）→ 2026-12-23 起加入頁尾生成日期（見 ADR-004）
- **狀態**：已採納
- **決策**：所有報告必須由 `scripts/build_report.py` 強制注入 `assets/theme.css`（禁個別 HTML 另寫 `<style>`），採低彩度機構研報風、`tabular-nums` 等寬數字對齊與 `@page` 頁尾「報告生成日期＋第 X / Y 頁」，並同步輸出自動展開圖表數據的 NotebookLM 專用 `.md` 檔。
- **待整理備註**：`references/style-standard.md` 標示 v1.1，內嵌 HTML `<style>` 註解仍留 `zhang-theme.css (v1.0)`，下次樣式調整時統一。

## ADR-017：D4 三層補償獨立審計與同廠異模型降級透明聲明
- **日期**：2026-12-20（`f73e66d`、`816b112`）
- **狀態**：已採納
- **背景**：並非所有執行環境都同時具備跨廠家付費 API 金鑰。
- **決策**：採用「`check_numbers.py` 確定性核數（容差 `0.01`）＋嚴格唯讀 `zhang-auditor`＋跨廠核驗或明示 **D4 同廠異模型降級聲明**」，絕不虛稱已完成跨廠家異構審計。
