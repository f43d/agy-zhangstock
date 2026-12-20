# cheungstock — 張氏法證財務分析 OpenCode Skill 套件

把 Gemini Deep Research 報告《張氏財務分析框架深度解構、海康威視跨期法證核驗與 OpenCode 多智能體 Skill 完整工程方案》（全文存檔：`docs/research-report.md`）第五章的可部署套件，忠實落地為一個 OpenCode V2 skill 套件倉。

> 教育性研究用途，非投資建議。

## 套件內容

```
.opencode/
├── skills/zhang-financial-analysis/
│   ├── SKILL.md                      # 主技能：張氏法證 SOP（Phase 0–5）
│   ├── references/industry-matrix.md # 六大行業適配 + HKFRS/CAS 校準
│   ├── references/report-blueprint.md# 8+1 報告模組藍圖（內容契約）
│   ├── references/style-standard.md  # 報告風格與排版標準 v1.1（令牌／9 元件／圖表硬規範／分頁紀律）
│   ├── assets/theme.css              # 唯一權威樣式表（含舊報告兼容層）— 改風格只改此檔
│   ├── assets/echarts.min.js         # 內嵌用圖表庫（離線自包含）
│   └── scripts/
│       ├── verify_financials.py      # 確定性核驗：四大會計恆等式、單季倒推、TTM、五道紅線、現金流八型
│       ├── build_report.py           # 統一渲染管線（零參數）：md 契約＋charts.json → HTML → A4 PDF
│       └── migrate_legacy.py         # 舊報告換皮遷移（替換樣式、清 inline 色、圖表高度繼承）
├── skills/fetch-financial-reports/
│   ├── SKILL.md                      # 披露易財報下載 SOP（與張氏管線銜接）
│   └── scripts/fetch_reports.py     # 確定性下載器：檢索分類去重下載 + 新公司骨架
└── agents/
    ├── zhang-extractor.md   # 財報 PDF → 結構化 JSON + 恆等式核驗
    ├── zhang-forensic.md    # 張氏法證：資產重構、母子公司對比、附註深挖
    ├── zhang-market.md      # 行情與同行對標（akshare-one MCP）
    ├── zhang-visualizer.md  # ECharts 互動報告 + Playwright 高保真 PDF
    └── zhang-auditor.md     # 跨廠家獨立唯讀審計（品質門禁）
opencode.jsonc                  # 專案配置：模型、MCP、權限白名單
install.sh                      # 全域安裝腳本
tests/                          # verify_financials.py 冒煙測試（PASS + FAIL 路徑）
docs/                           # 研究報告全文、設計文件、環境適配清單
```

## 報告樣式：一律走統一管線

所有報告的視覺呈現只由 `assets/theme.css` ＋ `scripts/build_report.py` 決定；**禁止**在報告 HTML 內另寫 `<style>` 或自創元件。規範全文見 `references/style-standard.md`（v1.1，頁數不限、只約束空白率）。

```sh
# 用戶只需說「用張氏框架分析 XXX」；以下指令由技能自動執行，無需下參數
python3 .opencode/skills/zhang-financial-analysis/scripts/build_report.py
# 舊報告遷移
python3 .opencode/skills/zhang-financial-analysis/scripts/migrate_legacy.py old.html new.html --pdf
```

## 安裝方式（二選一）

### A. 專案級安裝（研究工作站 repo，推薦）

把本倉的 `.opencode/` 目錄與 `opencode.jsonc` 複製到你的工作站 repo 根目錄（如 stock-lab）。OpenCode 自動發現專案級 skills/agents。這是完整形態：五個 subagent 權限白名單、MCP 配置、subagent 白名單全部生效。

```sh
cp -r cheungstock/.opencode/ /path/to/stock-lab/
cp cheungstock/opencode.jsonc /path/to/stock-lab/
```

### B. 全域安裝（本機所有會話可用）

```sh
cd cheungstock && ./install.sh
```

安裝到 `~/.agents/skills/zhang-financial-analysis/`（skill）與 `~/.config/opencode/agents/`（五個 subagent）。全域副本的 SKILL.md 中腳本路徑已自動改寫為 `~/.agents/skills/...`（repo 內保持報告原文）。新會話生效。日後本倉更新後重跑 `./install.sh` 即同步。

## 模型綁定（本機 baidu-qianfan-tokenplan 已核實）

| 角色 | 模型 | 報告原文（供日後替換） |
|---|---|---|
| 主會話 | `deepseek-v4-pro-0813` | anthropic/claude-opus-5-5 |
| zhang-extractor | `deepseek-v4.1-flash-1017` | deepseek/deepseek-v4-flash |
| zhang-forensic | `deepseek-v4-pro-0813` | deepseek/deepseek-v4-pro |
| zhang-market | `deepseek-v4.1-flash-1017` | anthropic/claude-sonnet-5-5 |
| zhang-visualizer | `glm-5.3` | anthropic/claude-sonnet-5-5 |
| zhang-auditor | `glm-5.3` | openai/gpt-6.2-astra |

審計者（GLM）與主編（DeepSeek）**跨廠家異構** — 報告的核心品質門禁要求。替換模型時改 agent 檔的 `model:` 字段即可，原文 ID 已以註釋保留。

## 依賴

- **必需**：python3（標準庫即可，零第三方依賴）、curl（披露易財報下載用）
- **PDF 解析（三級鏈，Mistral 為首選）**：① Mistral OCR（`scripts/ocr_mistral.py`，需 Mistral API key；≤50MB／≤1000 頁，$4/千頁）② `mineru-open-api extract` precision（恆等式不過時自動重抽；免費 Token：https://mineru.net/apiManage/token）③ `mineru-open-api flash-extract`（免 Token；≤10MB／≤20 頁分批）
- **A 股行情 MCP**：`uvx akshare-one-mcp`（uv 已裝即用；本機 uvx 0.13.8 實測可用）
- **可選**：`npx playwright install chromium`（高保真 PDF 匯出；未裝時 zhang-visualizer 自動跳過）
- **可選**：Tushare Pro token（`opencode.jsonc` 中改 `disabled: false` 並注入 `TUSHARE_TOKEN`）

## 驗證安裝

```sh
python3 .opencode/skills/zhang-financial-analysis/scripts/verify_financials.py \
  --input tests/sample_raw_extracted.json --output /tmp/verify.json
echo $?   # 0 = PASS
```

詳見 `tests/README.md`（含恆等式破壞的 FAIL 路徑，退出碼 2）。

## 更多文檔

- `docs/research-report.md` — 研究報告全文（約 1516 行，套件的依據）
- `docs/ADAPTATIONS.md` — 全部環境適配的逐項記錄（含原文對照與可逆性）
- `docs/DESIGN.md` — 設計文件
