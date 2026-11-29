# 工作日誌（Session Log）

按日記錄套件演進與實測結論，供未來會話快速接上脈絡。新條目加在最上。

---

## 2026-11-29（下午場）— Mistral OCR 首選鏈落地 + 憑證開通

**背景**：滙豐首跑暴露斷檔 — 年報 18.6MB/377 頁超 MinerU flash 上限（≤10MB/≤20頁），precision 需 Token 兩頭堵。

**決策與變更**：
- `zhang-financial-analysis` 解析鏈三級化並兩度演進：初版 MinerU precision→flash→Mistral 兜底；經費用戶拍板後**反轉為 Mistral 首選**（`db878a0`）
  - ① `scripts/ocr_mistral.py`（Mistral OCR，整份一次處理 ≤50MB/≤1000頁、`<!-- page N -->` 頁碼標記、$4/千頁 ≈ $1.6/份年報；key 從 `MISTRAL_API_KEY` 或 `~/.secrets/mistral_api_key` 讀，永不進倉進對話）
  - ② MinerU precision — **恆等式 FAIL（verify_financials.py 退出碼 2）時自動重抽**（免費、表格保真度最高）；降級觸發是確定性的，非模型判斷
  - ③ MinerU flash — 無憑證小檔
- 費用結論（核證自 docs.mistral.ai 定價頁）：一份 377 頁年報 $1.51、五間公司一年全走 Mistral ≈ $10 上界；實際以 MinerU 免費層吸收大部分。

**憑證開通（用戶終端手配，不進倉）**：
- MinerU Token：`mineru-open-api auth` 配置於 agent-lxc `agent` 用戶；precision 實測成功（滙豐中期 123 頁 → markdown+images，exit 0）。注意交互 shell 需 `export LD_LIBRARY_PATH=~/.local/lib`（libatomic 依賴）。
- Mistral key：`~/.secrets/mistral_api_key`（600）。初時 402 `billing_no_api_budget_configed` — 根因是 API 預算未開（`GET /v1/billing/budget` 顯示 `api_budget: 0 / payg_enabled: false`），用戶綁卡+開 payg 後**真實 OCR 調用實測通過**（3 頁 $0.012）。

**教訓（同步紀律）**：兩輪同步只複製 `skills/` 漏了 `agents/`，致 stock-lab zhang-extractor 落後（`c64351a` 修復）。升級同步必須 skills + agents 兩目錄都複製；diff -r 兩倉 `.opencode` 作為驗收。

**結束狀態**：兩倉 local==remote（cheungstock `db878a0`、stock-lab `c64351a`）；`.opencode` 內容經 diff -r 驗證一致（除 gitignored pycache）。滙豐兩份財報已在 stock-lab `companies/00005_滙豐控股/reports/`，待 stock-lab 會話跑 Phase 1。

---

## 2026-11-29（上午場）— fetch-financial-reports 技能 + 快速上手文檔

**交付**：
- `fetch-financial-reports` 技能（`8aec91f`）：披露易下載器 — prefix.do 解析 stockId → titleSearchServlet `t1code=40000`（財務報表類伺服器端過濾）→ 標題分類（年報/中期/季績，兼容滙豐式「年報及賬目」「中期業績報告」形態）→ 期間去重 → curl 下載 `<代碼>_<期間>_<日期>.pdf` → 新公司自動建三層骨架。機械工作歸腳本、語義工作歸 agent。
- 三項硬驗收實測通過：滙豐真實下載（年報 18.1MB + 中期 7.1MB）、重跑去重（輸出「已經是最新」）、新公司 dry-run（00700 推導目錄）。
- 過程 bug 修復：JSONP 回應結尾帶 `;` 的解析、回應雙形態（callback 包裹 vs 裸 JSON）fallback、dry-run 副作用建目錄。
- stock-lab AGENTS.md 快速上手加入下載觸發詞（`e8029ad`）；install.sh 擴為安裝兩技能。

**API 勘察結論（披露易）**：titleSearchServlet rowRange 上限 200、startRow 無效（翻頁不可用）；title 參數過濾無效；唯一可靠過濾是 t1code=40000 分類碼。

---

## 2026-11-29（清晨場）— stock-lab 工作站建倉 + 快速上手

- stock-lab 倉建立（`4572ad6`）：A 路徑套件複製 + 五公司三層骨架（00005/09988/02388/00293/00941）+ WATCHLIST.md + AGENTS.md。
- AGENTS.md 頂部「快速上手」段（`b2fd66f`）：分析步驟、查舊結論、加新公司、框架升級四場景 — OpenCode 每會話自動載入，解決「幾週後忘記用法」。
- 釐清機制：OpenCode 會話記錄按目錄存於自身數據庫（非 repo）；入倉的是產出物（workspace 數據底稿、output 報告、WATCHLIST 觸發器）— 可審計的事實與結論，對話只是路徑。
