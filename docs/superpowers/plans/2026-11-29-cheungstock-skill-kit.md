# 實施計劃：張氏財務分析 Skill 套件倉（cheungstock）落地

日期：2026-11-29
設計文件：`docs/DESIGN.md`（已批准，含用戶三項決策 A/B/C）
執行者：本會話代理（inline 執行）

## 已確定的事實（核實完畢，不需再查）

- **來源**：`/tmp/opencode/uploads/8deaac41-fc5f-4bdb-b58e-d3f923bf32a9/張氏股票框架.md`（1516 行）
  - §5.2 SKILL.md 內文 ≈ 行 314–441（fenced block 內）
  - §5.3 檔案 A industry-matrix.md ≈ 行 448–548；檔案 B report-blueprint.md ≈ 行 551–600
  - §5.4 verify_financials.py = 行 608–1085（```python fence 內，逐字源碼）
  - §5.5 五個 agent 檔 = 行 1090–1425（每個 `#### N. 路徑` 標題起至下一個 `###`/`####`）
  - §5.6 opencode.jsonc = 行 1428–1496
  - 行號以 fence/標題實際位置微調，抽取後以「內容完整性」驗收（首尾行正確、無夾帶報告敘述文字）
- **Model 綁定（沿用本機全域路由慣例，已獲用戶批准 A）**：
  | 角色 | model ID |
  |---|---|
  | zhang-extractor | `baidu-qianfan-tokenplan/deepseek-v4.1-flash-1017` |
  | zhang-forensic | `baidu-qianfan-tokenplan/deepseek-v4-pro-0813` |
  | zhang-market | `baidu-qianfan-tokenplan/deepseek-v4.1-flash-1017` |
  | zhang-visualizer | `baidu-qianfan-tokenplan/glm-5.3` |
  | zhang-auditor | `baidu-qianfan-tokenplan/glm-5.3`（與 DeepSeek 主編異構，即本機 reviewer 慣例） |
- **全域註冊路徑（V2 官方文檔核實）**：skill → `~/.agents/skills/`（本機 `skills.paths` 指定，pdf-converter 已驗證）；agents → `~/.config/opencode/agents/<name>.md`
- **MinerU**：`mineru-open-api` flash-extract 本會話已實測可用（認證已通）
- **遠端**：`github-cheungstock:f43d/cheungstock.git`（deploy key 已由用戶加入 repo write key）

## 任務分解（每任務含驗收 + commit）

### Task 1 — repo 骨架與 git 初始化
- `git init -b main`（工作目錄 `/home/agent/work/opencode-cheungstock`）
- 建目錄：`.opencode/skills/zhang-financial-analysis/{references,scripts}`、`.opencode/agents/`、`docs/`、`tests/`
- 寫 `LICENSE`（MIT，版權 f43d）、`.gitignore`（`workspace/`、`__pycache__/`、`*.pyc`）
- `docs/research-report.md` ← 報告 markdown 全文原樣複製（1516 行存檔，不作任何改動）
- 驗收：`git status` 乾淨後 commit「chore: repo skeleton + archived research report」

### Task 2 — 抽取四個核心內容檔（skill 本體）
從報告 markdown 按行號範圍抽取 fenced block 內容，寫入：
- `.opencode/skills/zhang-financial-analysis/SKILL.md`（含 frontmatter + Phase 0–5）
- `.opencode/skills/zhang-financial-analysis/references/industry-matrix.md`
- `.opencode/skills/zhang-financial-analysis/references/report-blueprint.md`
- `.opencode/skills/zhang-financial-analysis/scripts/verify_financials.py`
- **Gemini 導出的轉義清理**（僅 prose 檔；python fence 內不動）：`\_`→`_`、`\.`→`.`、`\(``\)`→`(``)`、`\#`→`#`；frontmatter 的 `\-` 保留判斷（mode 值內的連字符原樣）
- 驗收：
  - `python3 -m py_compile .opencode/skills/zhang-financial-analysis/scripts/verify_financials.py` 通過
  - SKILL.md 行數 < 500（報告的漸進披露硬限制）
  - 三個 md 檔首行分別為報告指定的標題行（`# 張氏法證財務分析標準作業程序（SOP）`、`# 張氏財務分析：多行業特別配置與跨準則校準矩陣`、`# 張氏財務分析報告標準藍圖（8+1 模組）與視覺規範`）
  - `grep -c '\\_' `三檔 = 0（無殘留轉義）
- commit「feat: skill core files extracted from research report §5.2–5.4」

### Task 3 — 抽取五個 agent 檔 + opencode.jsonc，替換 model ID
- `.opencode/agents/zhang-{extractor,forensic,market,visualizer,auditor}.md` ← 報告行 1090–1425 對應段落（frontmatter `description/mode/model/permissions/steps` + body，V2 語法原樣）
- model 字段替換為上表實際 ID；**原文 ID 以 YAML 註釋保留**：`# 報告原文：deepseek/deepseek-v4-flash`
- `opencode.jsonc` ← 報告 §5.6，適配：akshare-one-mcp 保持條目但 `enabled: false` 加註釋「需 uv」；tushare 維持 disabled（`{env:TUSHARE_TOKEN}` 引用保留）
- 驗收：五檔 frontmatter 可被 YAML 解析（用 `python3 -c` 簡易檢查或目視核對縮排）；`opencode.jsonc` 過 `node -e` JSONC 寬鬆檢查或目視；每檔 `model:` 行含 `baidu-qianfan-tokenplan/`
- commit「feat: five subagents + project config with machine-verified model IDs」

### Task 4 — MinerU 適配 + ADAPTATIONS.md
- SKILL.md Phase 1 與 zhang-extractor.md 中 PDF 解析說明改為：
  `mineru-open-api flash-extract <pdf> --pages N-M -o <輸出前綴_pN-M>`；>20 頁按 20 頁分批、檔名帶 `_p{range}` 後綴防覆蓋；原降級鏈（本地 MinerU→Docling→pdfplumber）以註釋保留
- 寫 `docs/ADAPTATIONS.md`：逐項記錄全部適配（model 綁定表、MinerU、akshare disabled、腳本路徑策略、Playwright 可選依賴安裝命令 `npx playwright install chromium`），每項含「原文 / 本機現實 / 適配 / 可逆性」
- 驗收：ADAPTATIONS.md 覆蓋設計文件適配表的 5 項 + 腳本路徑策略項
- commit「docs: environment adaptations recorded」

### Task 5 — verify_financials.py 冒煙測試（PASS + FAIL 路徑）
- 讀腳本源碼確認輸入 schema（meta + periods[]）與四恆等式欄位後，構造 `tests/sample_raw_extracted.json`：≥5 期（如 2025Q1/H1/Q3/FY + 2026Q1），單位用元，四恆等式全部閉合、存貨明細齊全
- PASS：`python3 .../verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/opencode/cheungstock/smoke_out.json` → 退出碼 0，輸出含核心利潤/獲現率/紅線探針欄位
- FAIL：複製樣本人為破壞一處恆等式（如資產總額 +1000）→ 退出碼 **2**，錯誤訊息指明失敗恆等式
- `tests/README.md` 記錄兩個命令與預期退出碼，供日後回歸
- commit「test: smoke tests for verify_financials (pass + fail-exit-2)」

### Task 6 — install.sh（全域安裝，用戶決策 B：全套可用）
- `install.sh`（bash，無 sudo）：
  1. skill 三檔+腳本 → `~/.agents/skills/zhang-financial-analysis/`
  2. 五個 agent → `~/.config/opencode/agents/`
  3. 全域副本的 SKILL.md 中腳本路徑 `.opencode/skills/...` 改寫為 `~/.agents/skills/zhang-financial-analysis/scripts/...`（repo 內保持原文 — 用戶決策 C：repo 原文 + install.sh 同步改寫）
  4. 覆蓋前列印將寫入的檔案清單；`set -euo pipefail`；結尾提示「新會話生效」
- 立即執行一次本機全域安裝
- 驗收：`ls ~/.agents/skills/zhang-financial-analysis/scripts/verify_financials.py` 存在；`ls ~/.config/opencode/agents/zhang-*.md` = 5 檔；全域 SKILL.md 的路徑改寫 `grep` 確認
- commit「feat: install.sh for global skill + agent registration」

### Task 7 — README 完整化
- `README.md`：套件來源（研究報告）、目錄結構、兩種安裝方式（工作站 repo 複製 `.opencode/` vs `./install.sh` 全域）、模型綁定表、可選依賴（Playwright、uv→akshare）、教育性研究用途聲明
- 驗收：README 的安裝指令與 install.sh 實際行為一致
- commit「docs: README with install paths and model bindings」

### Task 8 — 推送 GitHub
- `git remote add origin github-cheungstock:f43d/cheungstock.git`
- `git push -u origin main`
- 驗收：`git ls-remote origin` HEAD 與本地一致；GitHub 頁面可見（用戶目視確認）
- commit 無（推送本身）

### Task 9 — 註冊驗證（新會話）
- `opencode run`（於任意目錄新會話）詢問 skill 與 subagent 可見性，確認 zhang-financial-analysis 與五個 zhang-* agents 已註冊
- 若 agents 未註冊：按 V2 文檔排錯（路徑/frontmatter 語法），修正後重跑
- 驗收：新會話同時列出 skill 與 agents
- 完成後向用戶匯報，並提示 stock-lab 工作站 repo 是下一個獨立項目

## 風險與預防
- **抽取夾帶報告敘述**：每檔以「報告指定的首行標題」為驗收錨點；Python 檔以 py_compile 為硬驗收
- **`\_` 清理誤傷**：只清 prose 檔；清理後 `grep -c '\\_'` 必須為 0 但 fence 內代碼不通過該清理（python 檔原樣抽取）
- **YAML frontmatter 縮排損壞**：報告 markdown 的 frontmatter 是縮排式列表，抽取時保持原縮排；驗收以 V2 文檔字段名核對
- **退出碼 2 未實現**：FAIL 測試是硬驗收，不通過不推送
