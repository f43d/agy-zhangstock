---

## 2026-12-23 — 混合儲存架構升級（GitHub 可攜式記憶 ＋ Google Drive 長期重型快取與歸檔）

**背景**：港股／A 股年報與中報之原始 PDF、OCR 轉錄檔（`*_ocr.md`、`mineru_*/`）及渲染成品（`*.pdf`、`*.html`）體積龐大，入 Git 會膨脹倉儲與 diff 雜訊；但若丟棄則每季重跑需重複下載與付費 OCR。

**決策與落地**：
- **Google Drive 長期重型庫（`Zhang-Stocks/`）**：建立 `Zhang-Stocks/`（ID：`1e7jj7-t7Hz5oaQ81FXsJ3XUCggUsNpU3`）並掛載為專案資源，按 `<code>_<公司名>/{raw_pdfs/, ocr_cache/, reports/<period>/}` 分層歸檔。已完成 `00005_滙豐控股`（含 2026-12-23 最新重跑成品）、`00992_聯想集團` 與 `01810_小米集團－Ｗ` 全部重型與成品檔上載，並經 `gdrive readonly tree` 驗證。
- **Git 輕量可攜式記憶**：更新 `.gitignore` 排除 `workspace/**/*_ocr.md`、`workspace/mineru_*/`、`output/*.pdf`、`output/*.html`，並以 `git rm --cached` 解除追蹤（保留本地複本與 Drive 歸檔），Git 僅保留程式碼、技能、樣式資產、`stance.md`、結構化 JSON／法證底稿與 NotebookLM `.md`。
- **增量快取與自動歸檔工具**：新增純標準庫工具 `scripts/sync_gdrive.py`（`--status`、`--pull <code>`、`--push <code> --period <period>`，支援 `<code>_` 前綴匹配防異體字重複建夾、冪等 `update`/`upload`，以及未連線時優雅降級退出碼 0），同步更新 `SKILL.md`（Phase 0／Phase 1 增量差異模式／Phase 5 自動歸檔）、`AGENTS.md`、`zhang-iron-rules.md` 與 `docs/DECISIONS.md`（ADR-006）。

---

## 2026-12-23（晚間場）— `$0 Upgrade Pack (HKEX / A-Share Edition)`、PDF 頁尾生成日期與 00005.HK 端到端重跑

**背景**：將 `f43d/agy-usstock` 的 `$0 Upgrade Pack` 完整適配至港股／A 股張氏法證框架，嚴守零心算與 `$0` 零付費資料棧，並以滙豐控股（`00005.HK`）完成端到端重跑與 PDF 頁尾增強。

**決策與落地**：
- **確定性同業估值分位與 10Y 無風險利差（ADR-001）**：擴充 `scripts/fetch_market.py`（`--peers`、`--sector`、`^TNX` 免費 10Y 美債殖利率基準）與 `scripts/verify_financials.py`（純附加式 `--market-quotes`），在 Python 端確定性輸出同業中位數、相對中位數偏離（%）、標的百分位排名（0–100）、銀行業 `EV/EBITDA` 自動禁用（`null`）以及 `Dividend Yield − 10Y Rf` 利差。
- **Chicago Booth 盲評數值檢驗（ADR-002）**：新增純標準庫 `scripts/blind_metrics.py`（並強化長文敘述欄位、緊湊日期與鍵名年份脫敏，保留 `^TNX`），輸出 `workspace/<code>/blinded_metrics.json`；寫入 `SKILL.md` 與 `zhang-forensic.md` 強制 Step 0 盲評流程。
- **雙回合多空對抗辯論與 Risk Manager 裁決（ADR-003）**：新增唯讀子代理 `.agents/agents/zhang-bull.md` 與 `.agents/agents/zhang-bear.md`（`model: flash`），於 `SKILL.md` 新增 Phase 2.5（輸出 `workspace/<code>/debate_transcript.md`），由主編收斂至 Hero `> [!VERDICT]` 與第 9 章破位／升級觸發條件。
- **PDF 頁尾報告生成日期與頁碼（ADR-004）**：更新 `.agents/skills/zhang-financial-analysis/assets/theme.css`（`@page` `@bottom-left`／`@bottom-right`、`15mm` 底邊界）與 `scripts/build_report.py`（自動寫入 `報告生成日期：YYYY-MM-DD` 與 `第 X / Y 頁`），保留 `references/style-standard.md`（v1.1）9 章與 9 元件契約。
- **`00005.HK` 全鏈重跑（2026-12-23）**：收市 `HK$123.00`（`+2.84%` vs 12-21 基線）、`^TNX 5.011%`（現金息率 `4.78%`，利差 `-23.1 bps`；預測市盈率 `8.29x` 處同業 25% 分位、息率 100% 分位）、芝加哥布斯盲評 `80/100` → 解盲 `80/100`、兩輪多空對抗後維持 **持有觀察｜80 分**；`verify_financials.py` 11/11 PASS、`check_numbers.py` 87.1% 自動命中（0 BLOCKER、`AUDIT_VERDICT: PASS`）；重建 HTML（1,069 KB）、18 頁 PDF（795 KB，含頁尾日期）與 NotebookLM `.md`（27 KB）。
- **測試與文檔**：`tests/test_pipeline.py` 擴充至 **14/14 OK**；新增 `CHANGELOG.md` 與 `docs/DECISIONS.md`（ADR-001 至 ADR-004）。

**結束狀態**：已完成本機 `main` 提交（`1dd6061`、`c3250cc` 暨本筆日誌），工作區乾淨，尚未推送 `origin/main`。

---

## 2026-12-20（晚間場）— Antigravity 原生移植（agy-zhangstock）與 00992 全鏈回歸

**背景**：將凍結於 `271e0ff` 的 OpenCode 套件 `cheungstock` 移植為 Google Antigravity（macOS Apple Silicon）原生唯一權威倉庫 `f43d/agy-zhangstock`，保留完整 git 歷史與確定性資產，並以聯想 00992 完成端對端回歸驗收。

**決策與落地**：
- **原生結構重塑**：捨棄已棄用的 `.agents/workflows/`，改以 `.agents/rules/zhang-iron-rules.md`（`trigger: always_on`）＋ `AGENTS.md` 鎖定「用張氏框架分析 XXX」一句話觸發與六條鐵律；SOP 置於 `.agents/skills/zhang-financial-analysis/SKILL.md`（同時支援 `/zhang-financial-analysis`）；5 個子代理收斂為 4 個（`.agents/agents/zhang-{extractor,forensic,market,auditor}.md`，廢除 `visualizer`），路由寫入 `models.yaml`；根目錄建 `scripts` 相對符號連結維持單一真相。
- **D4 審計降級三層補償**：新增純 Python 確定性數值閘門 `scripts/check_numbers.py`（容差 0.01，輸出 `workspace/number_check.md`）＋ 同廠異變體唯讀子代理 `zhang-auditor`（Flash 檔位、全新 context、僅 `read_file`/`send_message`）＋ 於 `style-standard.md` 與報告附錄 H 明示降級。
- **macOS 平台適配**：`build_report.py` 與 `migrate_legacy.py` 改跨平台 `resolve_chromium()`（`$CHROME_BIN` → Playwright → macOS Chrome → Linux），`LD_LIBRARY_PATH` 僅限 Linux；安裝 `NotoSansCJKtc-{Regular,Bold}.otf` 至 `~/Library/Fonts/`；行情透過 `~/.zshenv` 接上 LAN `futu-proxy`（`http://192.168.1.95:8100`＋`NO_PROXY`），維持 `agent-lxc` 單點 OAuth。
- **00992 全鏈回歸（D10）**：從披露易重新下載兩份原 PDF → `pypdf` 切 1–140／141–271 分卷跑 Mistral OCR（353 頁、輸出與 `271e0ff` 逐字元一致）→ 4 個 Antigravity 自訂子代理全數實戰派遣 → `verify_financials.py` 7 期 13/13 PASS（10/10 錨點零誤差）→ 零參數 `build_report.py` 產出 18 頁 v1.1 PDF（平均空白 12.6%，前 17 頁最高 33.4%）→ D4 審計首輪檢出並修正原基線報告遺留之 **4 項 BLOCKER**（`2026-03-31` 淨負債、獲現率分母混用、`12.826 億股` 10 倍筆誤、2029 CB 轉股價值漏乘匯率 7.8）與 7 項 WARNING，第 2 輪 `AUDIT_VERDICT: PASS`（38/38 PASS）。

**教訓與後續追蹤**：
- macOS 企業網 TLS 根憑證位於 Keychain，系統 Python `urllib` 須透過 `uv run --python 3.12 --with truststore` 注入系統信任庫，不需修改原腳本或關閉 SSL 驗證。
- 本機代理 `HTTP_PROXY=127.0.0.1:...` 會攔截 LAN IP，連 `futu-proxy` 必設 `NO_PROXY=192.168.1.95`。
- 兩項原版腳本缺陷與 `compute_report_metrics.py` 欄位缺口已於基準 `816b112` 推送後以獨立修復 commit 一次補齊並實測通過：`ocr_mistral.py` 自動內嵌 `pg["tables"]`（實測 `tables_inlined=1`、零 `[tbl-` 佔位符）、`fetch_reports.py` 自動建 `reports/`（`--dry-run` 零副作用）、`compute_report_metrics.py` 輸出與 `report_metrics.json` 100% 逐字元一致。

- **D7 OCR 鏈升級（阿里百煉 `qwen3.5-ocr` 取代 Mistral 為首選）**：經用戶拍板新增 `scripts/ocr_qwen.py`（`pypdfium2` 加鎖渲染＋多線程並行打百煉 OpenAI 相容 `chat/completions`、`min_pixels=3072`、`max_pixels=2621440`、支援 `--pages` 抽頁與全本、內建 `truststore` 注入與 `<!-- page N -->` 頁碼標記）。實測 00992 中報第 5–10 頁（三大合併報表 6 頁）：7.23 秒、18,582 tokens、**¥0.0166**（推算全本 353 頁 < ¥1，較 Mistral 便宜 ~90%）、12/12 核心數字零誤差。同步更新 `SKILL.md`、`zhang-extractor.md`、`zhang-iron-rules.md`、`README.md` 與 `PORTING.md`。

**結束狀態**：基準移植 `816b112` 與腳本修復 `7b3bd0c` 已推送 `origin/main`；`ocr_qwen.py` 與 D7 升級已於本機驗證完成，工作區乾淨。

---

## 2026-12-20 — 聯想 00992 首跑 + 報告樣式標準化 v1.1（含舊報告遷移）

**背景**：用戶以同一 skill 產出的三份報告（00992、00005 plain、00005 年報+H1+Q3）排版、字階、色塊、分頁全部不同。根因不是色票（三份其實同源 `#1A73E8` 家族），而是**每次由模型直接寫 HTML＋CSS**，設計變成生成時的產物，而非渲染時的規則。

**A. 聯想集團 00992.HK 完整分析（首跑）**
- 財報：HKEX 2025/26 年報（271 頁/56.8MB）＋ 2026/27 中期報告（82 頁/8.8MB），`fetch_reports.py` 下載。
- 抽取：年報超 Mistral 單檔 50MB 上限 → `pypdf` 分卷（1–140／141–271）分別 OCR 後**頁碼重編合併**；另以 MinerU precision 取三表（表格保真）。第一次 Mistral OCR 的表格被寫成 `tbl-N.md` 外部檔而遺失，教訓：**OCR 後必須檢查 `[tbl-` 引用**。
- 核驗：7 期三表 **13/13 恆等式 PASS**（含單季倒推 Q2＝H1−Q1，與中報「三個月」欄誤差 0）；TTM 至 2026-09-30 收入 US$1,009.7 億。
- 結論：**持有觀察 / 財務質地 63/100**。核心矛盾＝經調整盈利 US$24.4 億（+170%）vs 列賬 −12.5 億（認股權證公允值 −36.0 億）；獲現率 0.68x、存貨 88.6 天、有形淨資產 −24.9 億、攤薄 22.6%。
- 獨立審計（zhang-auditor）判 **REJECT：5 個 BLOCKER**，全部成立並修正：①併購攤銷 3.92 億→全部攤銷 3.92 億／併購部分 0.32 億；②租賃負債 2025-03-31 415,414→**364,800**；③PE 10.4x→**基本 8.7x／全稀釋 10.6x**；④已付股息 6.18→**6.13 億**；⑤楊元慶 44.78%→**個人實益 6.2%**（44.78% 為一致行動「被視為」持有）。另修 7 個 WARNING（供應商融資 103.7 億→**38.2 億** 等）。審計記錄：`workspace/audit_report.md`。

**B. 報告樣式標準 v1.1（本次核心交付）**
- `references/style-standard.md`：設計令牌（字體/色/字階/間距/版面）、**9 種元件契約**、章節骨架、圖表硬規範、分頁紀律、驗收清單、舊報告遷移法。**頁數不限**（只約束空白率：平均 ≤18%、單頁 ≤35%）。
- `assets/theme.css`：唯一權威樣式表（含 legacy 兼容層）。要改風格只改此檔並升版。
- `scripts/build_report.py`：內容契約（front matter ＋ `> [!TLDR]`／`> [!VERDICT]`／`[[kpi]]`／`[[fig:ID]]`）＋ `charts_v1.json` → HTML → A4 PDF。**零參數即可執行**（自動偵測、自動命名），圖高非 200/240/300 直接報錯、雷達圖直接擋。
- `scripts/migrate_legacy.py`：舊報告換皮（替換 `<style>`＋清 inline 硬編色＋圖表層 shim＋**自動繼承舊 CSS 的圖表高度**）。踩過的坑：內嵌 echarts 會與舊 bundle 衝突（`Unexpected string`）→ 改為保留原 `<script src>`；圖高寫在舊 CSS 內，換皮後為 0。
- SKILL.md 加鐵律第 5 條「樣式唯一權威」＋ Phase 3 改為統一管線：**用戶只需說「用張氏框架分析 XXX」**，不得再索取路徑或指令。

**C. 舊報告遷移實測（stock-lab 00005）**
- plain 12→**10 頁**；年報+H1 14→19 頁（圖高還原後變長，頁數不限）；年報+H1+Q3 6→**5 頁**。
- 附帶修好兩個舊缺陷：舊版圖表 CJK 豆腐塊（canvas→**SVG**）、軸標籤 `FY2025/9M 2026`→**中文年月**。
- 未修（屬內容缺陷非樣式）：Q3 版「圖 2」三線同 grid、Y 軸標籤重疊——舊版即如此，下次重跑需改三層子圖。

**環境**：CJK 字體 `NotoSansCJKtc-{Regular,Bold}.otf` 裝入 `~/.fonts`（fc-cache）；Chromium 用 `chromium_headless_shell-1259` ＋ `LD_LIBRARY_PATH=~/.chromium-libs/usr/lib/x86_64-linux-gnu`（chrome 本體缺 libavahi）。

**結束狀態**：cheungstock ＋ stock-lab 兩倉提交並推送；`.opencode/skills/zhang-financial-analysis` 兩倉 diff -r 一致。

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
