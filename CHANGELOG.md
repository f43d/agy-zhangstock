# Changelog

All notable changes to `f43d/agy-zhangstock` (including preserved upstream history from `cheungstock@271e0ff`) are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased] — 2026-12-29

### Added
- **Open-source documentation bundle**: Added `docs/PROJECT_STORY.md`, `docs/REFERENCES.md`, `.env.example`, `CONTRIBUTING.md`, and `SECURITY.md`; merged historical ADRs (`ADR-008`–`ADR-017`) into `docs/DECISIONS.md` and updated `docs/HANDOFF.md` (including deferred `vals-ai/finance-agent` rubric item `tests/eval_zhang_benchmark.py`).
- **15-stock HKEX live validation archive (Google Drive `Zhang-Stocks`)**:
  - `2026-12-23`: `01810` Xiaomi-W (70/100, WVR A+B share fix), `00005` HSBC (80/100, Bank module + 3 `qwen3.5-ocr` errata caught & corrected).
  - `2026-12-24`: `02318` Ping An (77/100, 買入, `8B`+Bank dual lens), `02328` PICC P&C (84/100, 買入, `8B`), `02628` China Life (70/100, `8B`).
  - `2026-12-25`: `00900` AEON Credit (68/100, Consumer Finance), `01373` IH Retail (64/100, HKFRS 16 Retail), `00293` Cathay Pacific (74/100, Aviation + associate look-through).
  - `2026-12-26`: `00939` CCB (73/100, Bank), `06823` HKT-SS (61/100, Telecom Trust/SSU).
  - `2026-12-27`: `00995` Anhui Expressway (76/100, Expressway A+H).
  - `2026-12-28`: `03618` CQRC Bank (70/100, Rural Commercial Bank), `03988` Bank of China (70/100, Global Bank).
  - `2026-12-29`: `01398` ICBC (69/100, Mega Bank).

### Changed
- **Repository split (2026-12-23)**: US equities separated into isolated sibling repo `f43d/agy-usstock` (commit `402582f`); `OpenBB` explicitly skipped after 2026 governance/OpenBQ review (see `docs/DECISIONS.md` ADR-010).

---

## [2026-12-27]

### Added
- **選配分段模式（草擬／完成）**：新增 `DRAFT_SOP.md`（Gemini Tasks Web 觸發「草擬 `<代碼>`」／`Draft <代碼>`）與 `.agents/skills/finalize-report/SKILL.md`（Antigravity 觸發「完成 `<代碼>`」／`Finalize <代碼>`），並於 `AGENTS.md` 註冊。

### Changed
- **管線並行提速與精準 OCR**：Phase 1 改為並行派遣 `zhang-extractor` ＋ `zhang-market` 並單次合併 `verify_financials.py --market-quotes`；`zhang-extractor.md` 針對 >80 頁財報預設採兩段式 `--pages` 目錄定位 OCR；Phase 3 並行產出 `charts_v1.json` 與 `report_v1.md`；Phase 4 先完成 D4 審計通過後再單次執行 `build_report.py` 與空白率驗收。

---

## [2026-12-23] — `$0 Upgrade Pack (HKEX / A-Share Edition)`

### Added
- **確定性同業估值分位與 10Y 無風險利差（`scripts/fetch_market.py`、`scripts/verify_financials.py`）**：
  - `fetch_market.py` 新增 `--peers`、`--sector` 與 `--rf-symbol`（預設 `^TNX`，收盤價 ÷ 10 作為免費 10Y 美債殖利率基準），於 Python 端確定性計算 `Trailing P/E`、`Forward P/E`、`P/B`、`EV/EBITDA`（銀行業依 `industry-matrix.md` 自動停用並回傳 `null`）、`Dividend Yield`、`Operating Margin`、`ROE`、`1Y Return` 之同業中位數、標的相對中位數偏離（%）與標的百分位排名（0–100），以及 `Dividend Yield − 10Y Rf` 利差（百分點與基點）。
  - `verify_financials.py` 新增純附加式 `--market-quotes` 選項，可將 `market_quotes.json` 中的確定性估值與利差區塊寫入 `verified_metrics.json`（`market_valuation`），不更動任何既有會計計算與恆等式門禁邏輯。
- **Chicago Booth 盲評數值檢驗（`scripts/blind_metrics.py`）**：
  - 新增純標準庫脫敏腳本，剝離股票代碼、公司名稱、市場與日曆日期（替換為 `Company X`、`Peer 1..N`、`Period T-k..Period T`），輸出 `workspace/<code>/blinded_metrics.json`。
  - `.agents/agents/zhang-forensic.md` 與 `SKILL.md` 新增強制 Step 0 盲評流程，要求法證分析師先對純數字給出盲評初判再解盲核對附註。
- **`TradingAgents` 風格雙回合多空對抗辯論與 Risk Manager 裁決**：
  - 新增唯讀子代理 `.agents/agents/zhang-bull.md` 與 `.agents/agents/zhang-bear.md`（`model: flash`），並於 `SKILL.md` 新增 Phase 2.5 兩回合對抗辯論流程（輸出 `workspace/<code>/debate_transcript.md`）。
  - Phase 3 主編兼任 Risk Manager，將多空辯論收斂至 Hero `> [!VERDICT]` 與第 9 章量化破位／升級觸發條件，完整保留 `references/style-standard.md`（v1.1）9 章版型與 9 元件契約。
- **PDF 頁尾報告生成日期與頁碼（`assets/theme.css`、`scripts/build_report.py`）**：
  - 於 `@page` 新增 `@bottom-left`（顯示報告標題與 `報告生成日期：YYYY-MM-DD`，支援 front matter `created_at`／`date` 覆寫，預設當日）與 `@bottom-right`（`第 X / Y 頁`），底部邊界調整為 `15mm`。
- **回歸測試、架構紀錄與 `00005.HK` 端到端重跑**：
  - `tests/test_pipeline.py` 新增 `blind_metrics.py`、確定性同業中位數／百分位／銀行 `EV/EBITDA` 禁用／10Y Rf 股息利差，以及 `verify_financials.py --market-quotes` 附加合併單元測試（14/14 通過）。
  - 以升級後完整流程重跑 `00005.HK`（滙豐控股，基準日 `2026-12-23`，收市 `HK$123.00`，`^TNX 5.011%`，`AUDIT_VERDICT: PASS`，維持「持有觀察｜80 分」），並重建 HTML、PDF（含頁尾生成日期）與 NotebookLM `.md`。
  - 新增 `docs/DECISIONS.md`（ADR-001 至 ADR-005）與本 `CHANGELOG.md`。
- **`f43d/antigravity-scaffold`（`v1.0.0`）專案骨架對齊**：
  - 引入 `SCAFFOLD-VERSION`、`CLAUDE.md`、共享子代理（`planner`／`executor`／`reviewer`）、共享技能（`bootstrap`／`call-it-a-day`／`new-project`／`resume`／`review-change`）、標準庫維運腳本（`end-of-day.py`、`check_rules_sync.py`、`sync_scaffold.py`）與 `docs/{HANDOFF.md,sessions/}` 規範。

### Changed
- 強化 `scripts/blind_metrics.py`：新增長文敘述欄位脫敏（`PROSE_REDACT_KEYS`）、緊湊日期（`COMPACT_DATE_RE`）與鍵名年份替換，並保留 `benchmark_rf_10y.symbol`（`^TNX`）。
- 更新 `.agents/agents/zhang-market.md`、`models.yaml`（v1.2）與 `AGENTS.md` 以反映新增子代理、腳本與 `$0 Upgrade Pack` 流程。

---

## [Antigravity Port & Hardening] — 2026-12-20 to 2026-12-21

### Added
- `f73e66d` — Phase 2–3 native Google Antigravity scaffold (`.agents/`), D4 `check_numbers.py`, and macOS adaptation.
- `816b112` — Phase 4–5 `00992` full regression, D4 audit PASS, and Phase 5 handoff docs.
- `409c212` — Aliyun `qwen3.5-ocr` primary OCR script (`ocr_qwen.py`) and updated D7 3-tier parsing chain (~90% reported cost reduction vs. Mistral OCR).
- `8fb7a96` — Automatic NotebookLM-ready Markdown export in `build_report.py` wired into default Phase 5 flow.
- `31764b4` — Decoupled personal broker/notebook bindings and added Antigravity Remote Agents setup.
- `a647e3b` — Unit test suite (`tests/test_pipeline.py`) and hardened verification gates after cloud code review.

### Fixed
- `7b3bd0c` — Inlined Mistral OCR tables, auto-created `reports/`, and synced `compute_report_metrics.py`.
- `36e8ebd` — Column-level table alignment, `th.num` headers, bold and negative-number formatting in `build_report.py`.
- `c03dbc8` — Eliminated PDFium `SIGSEGV`, added `slice_ocr.py` OCR slicing and anti-hang guardrails.

---

## [Upstream `cheungstock` Milestones] — 2026-11-29 to 2026-12-20

### Added
- `5c387fa` → `0485ede` — Initial repo skeleton, archived 60-page Deep Research report (`docs/research-report.md`), core skill extraction (§5.2–5.4), five OpenCode subagents with machine-verified model IDs, smoke tests (`pass` + `fail-exit-2`), `install.sh`, and initial `README.md`.
- `8aec91f` — `fetch-financial-reports` skill (HKEXnews downloader with dedup + auto-scaffold, HSBC live-tested).
- `d82c478` → `db878a0` — Three-tier PDF parsing chain (later inverted to Mistral OCR first-choice, MinerU precision auto-retry on identity FAIL, Flash for small files).
- `1ef7d19` — Session log documenting Mistral-first chain, HKEXnews API findings, and sync discipline.
- `7e53a3e` — Plain-language writing standard v2 (with mandatory Major Events chapter).
- `05e89c4` — Framework P0+P1 forensic lenses + P2 triggerable add-ons (`CVUFR 2e` absorption, synced with `stock-lab`).
- `094591f` — Report style standard v1.1 + unified rendering pipeline; `00992` Lenovo first run.
- `271e0ff` — `migrate_legacy.py` for legacy-to-v1.1 report migration.

### Fixed
- `9960628` — Fixed misplaced agent frontmatter closing delimiter.
- `938c831` — Fixed `SKILL.md` metadata YAML indentation.
- `5e691a2` — Restored MinerU adaptations, covered extractor in `install.sh` path rewrite, cleaned `__pycache__`.
