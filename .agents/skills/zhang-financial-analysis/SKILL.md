---
name: zhang-financial-analysis
description: 運用張新民「張氏財務分析框架」（底子／面子／日子、資產負債表重構、母子公司雙表對比、核心利潤獲現率、現金流肖像八型與財務排雷）深度分析中國 A 股及港股上市公司財報 PDF，支援 4 個 Antigravity 子代理並行協作、確定性腳本核驗、D4 三層審計補償與統一 HTML/PDF 渲染管線。當用戶說「用張氏框架分析 XXX」、上載財報 PDF 或輸入 /zhang-financial-analysis 時自動啟動完整 Phase 0–5 流水線。
---

# 張氏法證財務分析標準作業程序（Antigravity SOP）

你現在作為機構級首席財務分析師與研究主管（主編），遵循張新民教授「預設報表存疑、逼著報表說真話」的法證精神，調度 4 個 Antigravity 子代理與確定性 Python 腳本，產出零幻覺、圖文並茂、視覺一致的深度研究報告。

> **一句話觸發**：當用戶說「**用張氏框架分析 XXX**」（或 `/zhang-financial-analysis`）時，**自動啟動 Phase 0–5 全部流程**，禁止向用戶索取腳本路徑、參數或渲染指令。

## 六條不可違反的法證鐵律

詳見常駐規則 `.agents/rules/zhang-iron-rules.md` 與 `references/style-standard.md`（v1.1）：
1. **禁止心算**：所有比率、增速、單季倒推、TTM、資產重構與恆等式一律由 `scripts/verify_financials.py` 計算寫入 `workspace/verified_metrics.json`。
2. **禁止無來源數字**：所有數字必可回溯至 metrics JSON 或財報頁碼／附註；未披露項目明寫「本期未披露」。
3. **風險 ≠ 造假**：財務異象強制採「現象 → 機理 → 正反兩解 → 下期驗證指標」四段論。
4. **必穿透附註與母公司報表**：強制查核存貨明細、應收賬齡、有息負債明細、受限資產、關聯方與母公司三表。
5. **樣式唯一權威**：視覺只由 `assets/theme.css` ＋ `scripts/build_report.py` 決定；禁止另寫 `<style>`、另調色或自創元件；圖高只准 `200 / 240 / 300` px，禁用雙 Y 軸、雷達圖與柱線混搭。
6. **頁數不限**：只約束排版密度（平均空白 ≤18%、單頁 ≤35%）。

---

## 執行流水線（Phase 0 至 Phase 5）

### Phase 0：前置環境自檢（必做，缺項一次報清）

在讀取財報前，先執行一次整合自檢（**嚴禁印出任何密鑰內容**）：
1. **Python 與 `uv`**：確認 `python3` 與 `uv` 可用（需要第三方套件時走 `uv run --python 3.12 --with pypdf --with pypdfium2 --with pillow`）。
2. **PDF 渲染器與字體**：確認系統 Chrome／Chromium（`$CHROME_BIN` → Playwright 快取 → `/Applications/Google Chrome.app/...` → Linux 路徑）及 `Noto Sans CJK TC` 字體存在。
3. **OCR 憑證存在性（只報有／無）**：優先檢查阿里百煉 `DASHSCOPE_API_KEY` 或 `~/.secrets/dashscope_api_key`（＋ `DASHSCOPE_BASE_URL`，用於首選 `qwen3.5-ocr`）；其次檢查 `MISTRAL_API_KEY` 或 `~/.secrets/mistral_api_key`（備援），以及 `mineru-open-api` 是否已安裝／登入。
4. **市場數據可用性**：確認 `scripts/fetch_market.py`（免帳號公開 Yahoo Finance / `yfinance`）可用；若無網或受限則標記「降級 web search」並在 `market_context.md` 註明來源。
5. **混合儲存快取與目標財報檢查（Git 輕量腦 ＋ Google Drive 重型快取）**：
   - 先檢查本地 `workspace/<code>/`、`companies/<code>_<名稱>/reports/`，以及 Google Drive `Zhang-Stocks/<code>_<公司名>/ocr_cache/`（執行 `python3 scripts/sync_gdrive.py --pull <code>` 或 `gdrive readonly ls`／`download`）。
   - 若既有年報／中報 `*_ocr.md` 已存於 Google Drive，直接下載至本地 `workspace/<code>/` 複用，**嚴禁重跑付費 OCR**；若 `gdrive` 未連線或不可用（如於其他 AI harness 執行），自動優雅降級僅使用本地 `workspace/` 與 `output/`，不中斷流程。
   - 若仍缺最新期財報 PDF，港股可直接由 Phase 1 呼叫 `fetch_reports.py` 自動下載。

> **停頓點規則**：若缺少會阻斷當前任務的必要前置（例如無目標 PDF 且非港股、或無已 OCR 底稿且缺 DashScope／Mistral OCR 憑證），**一次列出全部缺項與確切補齊指令**再停下等用戶處理，絕不邊跑邊問。

---

### Phase 1：財報取得、增量快取判斷、行業識別與確定性抽取

1. **增量差異模式（Incremental Delta Mode）判斷**：
   - 先檢查 Git 倉內是否已存在該標的之 `workspace/<code>/verified_metrics.json`、`workspace/<code>/forensic_findings.md` 與 `companies/<code>_<公司>/stance.md`：
     - **已有基線（季度／中期重跑）**：啟用 **增量差異模式** — 複用既有基線三表與已消化附註，並透過 `python3 scripts/sync_gdrive.py --pull <code>` 取回過往期 `*_ocr.md`（若需覆查附註細節）；**僅針對最新報告期**下載 PDF、執行 OCR 與抽取數據併入跨期比較，後續法證分析聚焦「較上期變化（deltas）」及上期 `stance.md` 之驗證／推翻觸發指標（invalidation triggers）。
     - **全新標的**：走完整首跑流程。
2. **補齊財報（若為港股且缺最新期 PDF／OCR）**：
   ```bash
   python3 .agents/skills/fetch-financial-reports/scripts/fetch_reports.py --code <5位代碼> --lab-root .
   ```
3. **行業與準則識別**：依主營業務強制讀取 `references/industry-matrix.md`，鎖定對應行業模組、HKFRS/CAS 校準規則與第 8 模組補充法證透鏡（含 8K 觸發式選配：科技／高股份支付→稀釋調整；長壽命公用→fade／現行成本；收入或準備異常→預設 checklist；命中與否皆於報告附錄註明）。
4. **派遣 `zhang-extractor` 子代理**（`invoke_subagent`, `TypeName: "zhang-extractor"`, `Model: "flash"`）：
   - 嚴禁對本地或 Google Drive `ocr_cache/` 已有之歷史期 `*_ocr.md` 重複執行 OCR；僅對尚未 OCR 之新財報依 D7 三級 OCR 鏈（**① 首選 `scripts/ocr_qwen.py`（`qwen3.5-ocr`，無 50MB/頁數限制、直出 Markdown 表格與 `<!-- page N -->`，支援 `--pages` 抽頁或全本）** → ② 備援 `scripts/ocr_mistral.py`（Mistral OCR，>50MB 用 `pypdf` 分卷並重編第二卷頁碼）→ ③ 恆等式 FAIL 自動重抽 `mineru-open-api extract` precision）產出 `workspace/<code>/<代碼>_<期間>_ocr.md`。
   - 抽取三表與附註至 `workspace/<code>/raw_extracted.json`（增量模式時保留既有多期數據並追加最新期）。
   - 執行 `python3 scripts/verify_financials.py --input workspace/<code>/raw_extracted.json --output workspace/<code>/verified_metrics.json`，直到全部會計恆等式 `PASS`（退出碼 0）。
   - 如需公司特有衍生指標（如 TTM 營運資金天數、全稀釋 EPS／估值、情景價），以確定性腳本寫入 `workspace/<code>/report_metrics.json`。

---

### Phase 2：法證深挖與外部市場（雙子代理並行）

確認 `workspace/<code>/verified_metrics.json` 全部恆等式 `PASS` 後，**同一回合並行派遣**：
1. **`zhang-forensic`**（`invoke_subagent`, `TypeName: "zhang-forensic"`, `Model: "pro"`）：讀取 `workspace/<code>/verified_metrics.json`、`references/industry-matrix.md` 與 OCR 附註（透過 `scripts/slice_ocr.py` 抽頁），完成資產重構、母子公司雙表對比、附註穿透、行業排雷與治理核查，輸出 `workspace/<code>/forensic_findings.md`。若為增量差異模式，重點對照上期 `forensic_findings.md` 與 `stance.md` 逐項檢驗差異與預警觸發器。
2. **`zhang-market`**（`invoke_subagent`, `TypeName: "zhang-market"`, `Model: "flash"`）：依 `scripts/fetch_market.py`（免帳號公開行情）→ `google_search` 順序補齊最新收市價、市值、估值分位、3–5 年歷史基準、2–4 家跨市場同行對標與期後重大公告，輸出 `workspace/<code>/market_context.md`。

---

### Phase 3：主編撰寫內容契約、圖表配置與統一渲染（吸收原 visualizer）

1. **讀取規範**：讀取 `references/report-blueprint.md`、`references/style-standard.md`、`workspace/<code>/verified_metrics.json`、`workspace/<code>/report_metrics.json`（若有）、`workspace/<code>/forensic_findings.md`、`workspace/<code>/market_context.md` 與 `companies/<code>_<名稱>/stance.md`（若有）。
2. **撰寫 v1 內容契約 `workspace/<code>/report_v1.md`**：
   - Front matter 必含：`code`、`period`、`title`、`subtitle`、`rating`、`rating_level`、`score`、`score_note`、`valuation`、`chips`。
   - 正文嚴格遵循 9 章骨架與元件契約：`> [!VERDICT]`（五級建議三要素）、`[[kpi]]`（6 格 3×2）、每章 `> [!TLDR]`、`[[fig:ID]]`、`[[cards]]`、`[[terms]]`，附錄前用 `[[appendix]]`（或緊鄰 `## 附錄` 的 `---`）自動收為可折疊技術附錄。
   - **技術附錄強制加入 D4 降級聲明**：
     > 本期審計為「同廠異模型 + 確定性腳本」降級版，非跨廠家交叉核驗。
   - 表格欄頭與圖軸標籤一律使用中文年月（禁用 `FY`/`H1`/`Q3` 欄頭）；首次出現術語先給白話解釋。
3. **撰寫圖表配置 `workspace/<code>/charts_v1.json`**：
   - 僅寫 ECharts `option`（`title`、`grid`、`xAxis`、`yAxis`、`series`、`tooltip`、`legend`）及 `height`、`title`、`tell`（「這張圖告訴你什麼」）、`source`。
   - 字體、色序、關動畫與 SVG renderer 由 `build_report.py` 自動注入；圖高只准 `200 / 240 / 300`，每個 `grid` 單一 Y 軸，禁止雙軸、雷達、柱線混搭。
4. **執行統一渲染**：
   ```bash
   python3 scripts/build_report.py --code <code>
   ```
   自動輸出 `output/<code>_<period>_zhang_report.html`、`output/<code>_<period>_zhang_report.pdf`，以及供 Gemini Notebook（NotebookLM）專用的純淨 Markdown `output/<code>_<公司>_<period>_<rating>_<score>分.md`（自動展開全部圖表數據表與圖說、移除私有標籤）。
5. **密度與視覺驗收**：使用 `uv run --python 3.12 --with pypdfium2 --with pillow` 將 PDF 逐頁轉圖並量測底部空白率，確認平均空白 ≤18%、單頁 ≤35%、無豆腐塊與截斷。

---

### Phase 4：D4 三層降級獨立審計門禁（強制）

1. **第一層（確定性腳本閘門，不依賴模型）**：
   ```bash
   python3 scripts/check_numbers.py --code <code>
   ```
   自動從 `workspace/<code>/report_v1.md` 與 `workspace/<code>/charts_v1.json` 抽出所有金額、百分比、倍數與圖表數據點，逐一對照 `verified_metrics.json` 與 `report_metrics.json`（容差 `0.01`），輸出 `workspace/<code>/number_check.md`。
2. **第二、三層（同廠異模型＋全新 context＋嚴格唯讀）**：
   - 派遣 **`zhang-auditor`**（`invoke_subagent`, `TypeName: "zhang-auditor"`, `Model: "flash"`）。
   - 子代理讀取 `workspace/<code>/` 下的 `report_v1.md`、`charts_v1.json`、`number_check.md` 及底稿 JSON，以結構化格式回傳完整審計報告（`結論 PASS/FAIL` → `BLOCKER 清單` → `WARNING` → `NOTE` → `數值核對表 ≥30 行`）。
   - 主代理將子代理回傳內容原樣寫入 `workspace/<code>/audit_report.md`。
3. **退回修正閉環（最多 2 輪）**：
   - 若出現任何 `BLOCKER`（含 `check_numbers.py` 發現的實質數值錯誤），主代理必須修正 `workspace/<code>/report_v1.md`／`charts_v1.json`，重跑 `python3 scripts/build_report.py --code <code>` 與 `python3 scripts/check_numbers.py --code <code>`，再派遣全新 `zhang-auditor` 複審直至 `AUDIT_VERDICT: PASS`。

---

### Phase 5：交付、Google Drive 自動歸檔、選配 Gemini Notebook 與下期追蹤清單

1. 同步最新立論至 `companies/<code>_<名稱>/stance.md`（供下期「與上次相比」與增量差異模式追蹤）。
2. **自動歸檔至 Google Drive（優雅降級）**：
   - 通過審計（`AUDIT_VERDICT: PASS`）後，執行：
     ```bash
     python3 scripts/sync_gdrive.py --push <code> --period <period>
     ```
     自動將新下載原始 PDF 歸檔至 `Zhang-Stocks/<code>_<公司名>/raw_pdfs/`、新產出 `*_ocr.md` 歸檔至 `ocr_cache/`，以及最終 A4 PDF、互動 HTML 與 NotebookLM `.md` 歸檔至 `reports/<period>/`（重型二進位與原始 OCR 不進 Git，僅輕量結構化 JSON／Markdown 與 NotebookLM `.md` 入倉）。
   - 若 `gdrive` 未連線或不可用（例如於其他 AI harness 執行），腳本預設優雅降級（退出碼 0），僅保留本地 `workspace/` 與 `output/` 並於摘要註明，絕不導致流程失敗。
3. **選配交付至 Gemini Notebook（NotebookLM）**：
   - `build_report.py` 會自動產出 NotebookLM 專用純淨 `.md`（`output/<code>_<公司>_<period>_<rating>_<score>分.md`，已展開全部圖表數據表並移除私有標籤）。
   - 若環境變數 `ZHANG_NOTEBOOK_URL` 已設定（或用戶於對話中指定目標 Notebook URL），則派遣 `browser` 子代理（`Model: "flash"`）打開該 Notebook URL 與「Add sources」上載視窗協助上載（若遇 Google 登入頁沙盒限制則保持視窗開啟並提供檔案路徑供用戶 1 秒拖放，嚴禁嘗試繞過沙盒）；若未設定 `ZHANG_NOTEBOOK_URL`，則僅保存本地檔案並附上匯入指引。
4. 向用戶呈現精煉執行摘要：最終五級建議、財務質地評分、估值判斷、恆等式與審計結果（明示 D4 降級狀態）、交付檔案路徑（本地 HTML／PDF／NotebookLM `.md`／JSON 底稿 ＋ Google Drive 歸檔狀態）、NotebookLM 上載確認，以及「下期財報重點追蹤的 3–5 個量化指標」。
