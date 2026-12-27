# agy-zhangstock — 張氏法證財務分析套件（Antigravity 原生版）

本倉庫是張新民「張氏法證財務分析框架」在 **Google Antigravity** 上的唯一權威版本（從 `cheungstock@271e0ff` 移植並原生化）。

## 一句話啟動

直接輸入：**「用張氏框架分析 00992」**（或任何港股／A 股代碼或公司名），亦可用 `/zhang-financial-analysis` 觸發完整 Phase 0–5 流水線。詳細 SOP 見 `.agents/skills/zhang-financial-analysis/SKILL.md`。

- **選配分段模式（省配額）：**
  - 於 Gemini Tasks（Web）輸入 **「草擬 `<代碼>`」**（或 **`Draft <代碼>`**）→ 自動依 `DRAFT_SOP.md` 執行 Phase 1–3 底稿並推送至 `draft/<code>`。
  - 回到 Antigravity 輸入 **「完成 `<代碼>`」**（或 **`Finalize <代碼>`**／`/finalize-report <代碼>`）→ 依 `.agents/skills/finalize-report/SKILL.md` 執行 Phase 4 獨立審計＋Phase 5 A4 PDF 與 Google Drive 歸檔。

## 專案結構

- `.agents/rules/zhang-iron-rules.md` — 常駐六條法證鐵律、一句話觸發與 D4 審計降級規範
- `.agents/skills/zhang-financial-analysis/` — 主技能 SOP、確定性腳本（`scripts/`，含 `verify_financials.py`、`fetch_market.py`、`blind_metrics.py`、`check_numbers.py`、`build_report.py`）、統一樣式資產（`assets/theme.css`、`assets/echarts.min.js`）與參考規範（`references/`）
- `.agents/skills/fetch-financial-reports/` — 港交所披露易財報自動下載技能
- `.agents/agents/` — 6 個專用子代理：
  - `zhang-extractor`（`flash`）：OCR 解析＋三表結構化＋`verify_financials.py` 恆等式門禁
  - `zhang-forensic`（`pro`／旗艦 Neon）：強制 Chicago Booth 盲評初判（`blinded_metrics.json`）→ 資產重構、母子公司對比、附註深挖與行業排雷
  - `zhang-market`（`flash`）：免帳號公開 `scripts/fetch_market.py`（含 `--peers` 確定性同業中位數／百分位、`^TNX` 10Y 美債殖利率與股息率利差）→ Web 備援
  - `zhang-bull`（`flash`，嚴格唯讀）：TradingAgents 風格雙回合對抗辯論多頭辯手
  - `zhang-bear`（`flash`，嚴格唯讀）：TradingAgents 風格雙回合對抗辯論空頭風控辯手
  - `zhang-auditor`（`flash`，嚴格唯讀）：獨立審計與行文校對（搭配 `scripts/check_numbers.py` 落實 D4 三層補償）
- `scripts/` → `.agents/skills/zhang-financial-analysis/scripts/`（相對符號連結，單一真相）
- `models.yaml` — 主編（兼 Risk Manager）與 6 個子代理模型路由配置
- `companies/<code>_<名稱>/` — 各標的 `stance.md`（Git 追蹤）與本地 `reports/`（原始 PDF 不入 git，歸檔至 Google Drive `Zhang-Stocks/<code>_<公司名>/raw_pdfs/`）
- `workspace/` — 輕量法證底稿（結構化 JSON、盲評底稿、辯論紀錄、法證筆記、審計報告與內容契約入倉作為可攜式記憶；重型 `*_ocr.md`、`mineru_*/` 與 PDF／圖片不入 git，長期快取於 Google Drive `Zhang-Stocks/<code>_<公司名>/ocr_cache/`）
- `output/` — 交付報告暫存（NotebookLM 純淨 `.md` 入倉並同步 Drive；重型 `*.pdf` 與 `*.html` 不入 git，歸檔至 Google Drive `Zhang-Stocks/<code>_<公司名>/reports/<period>/`）

## 常用指令（零污染執行）

```bash
# 確定性恆等式冒煙測試
python3 scripts/verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/verify_pass.json

# Google Drive 混合儲存同步（未連線時自動優雅降級）
python3 scripts/sync_gdrive.py --status
python3 scripts/sync_gdrive.py --pull 00005
python3 scripts/sync_gdrive.py --push 00005 --period 2026Q3

# 免費公開行情＋10Y Rf＋確定性同業中位數與百分位
uv run --python 3.12 --with yfinance --with truststore \
  python3 scripts/fetch_market.py --symbols 00005 --peers 00011.HK,02388.HK,02888.HK --sector bank --output workspace/00005/market_quotes.json

# Chicago Booth 盲評脫敏（純標準庫）
python3 scripts/blind_metrics.py --code 00005

# 統一渲染（自動讀 workspace/<code>/report_v1.md 與 charts_v1.json）
python3 scripts/build_report.py --code 00005

# 確定性數值閘門（D4 第一層）
python3 scripts/check_numbers.py --code 00005

# 執行單元回歸測試
python3 -m unittest tests/test_pipeline.py -v
```

## 護欄

- 不得改動 `scripts/verify_financials.py` 既有會計計算與恆等式邏輯；不得私自修改 `assets/theme.css`（改樣式須升版並回歸）。
- 憑證僅從環境變數或 `~/.secrets/` 讀取，永不寫入倉庫或對話。
- 本套件僅供教育性財務研究，不構成任何投資建議。

## Scaffold provenance & update check

Instantiated from `f43d/antigravity-scaffold`; pinned in `SCAFFOLD-VERSION`.
Before changing `AGENTS.md`, `.agents/`, or `scripts/` — or whenever the user asks about scaffold updates — run `python3 scripts/sync_scaffold.py --check` if it exists. Shared files are `.agents/agents/{planner,executor,reviewer}.md`, `.agents/skills/{bootstrap,call-it-a-day,new-project,resume,review-change}/`, `scripts/end-of-day.py`, `scripts/check_rules_sync.py`, `scripts/sync_scaffold.py`, and `CLAUDE.md`. Never overwrite `AGENTS.md` prose, `docs/`, `README.md`, `CHANGELOG.md`, `.github/`, or project code without explicit approval. Propose a patch, never auto-apply, and wait for approval.

## Interaction & Check-In Rules

- **Proactive check-in**: Pause and state what you are about to do and why before any non-trivial change.
- **Multiple-choice format**: Always present all options alongside `(Recommended — <brief reason>)` on the recommended option (plus `Type your own answer`).

## Skills

Check the installed skills under `.agents/skills/` (`zhang-financial-analysis`, `fetch-financial-reports`, `bootstrap`, `call-it-a-day`, `new-project`, `resume`, `review-change`) and use whichever can help — don't hand-roll a workflow a skill already covers.

## Testing & Definition of Done

- `python3 -m unittest tests/test_pipeline.py -v` and `python3 scripts/check_rules_sync.py` must pass.
- For stock reports, `verify_financials.py` (all accounting identities) and `check_numbers.py` (D4 deterministic gate) must pass with `0` BLOCKER findings.
- Never delete or skip a failing test.

## Commits & PRs

- Conventional commits: `<type>(<scope>): <summary>`.
- Run `/call-it-a-day` (`python3 scripts/end-of-day.py --markdown`) to draft `docs/sessions/<today>.md`, `docs/DECISIONS.md`, and `CHANGELOG.md` updates for approval before committing and pushing.

## When to Stop and Ask

- Changing schema / deps / auth, contradicting a settled decision in `docs/DECISIONS.md`, or the same test or audit check failing twice.
