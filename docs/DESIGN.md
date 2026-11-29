# 設計文件：張氏財務分析 Skill 套件倉（cheungstock）

日期：2026-11-29
狀態：待用戶批准

## 意圖與緣由

把 Gemini Deep Research 報告《張氏財務分析框架深度解構、海康威視跨期法證核驗與 OpenCode 多智能體 Skill 完整工程方案》中第五章的完整部署套件，落地為一個獨立 GitHub 倉庫（skill 套件倉），作為日後微調、升級、補充研究資料的唯一源頭。它與未來的 stock-lab 研究工作站倉（實際數據與報告）嚴格分開 — 如同 f43d/project-scaffold 之於實際編程項目。

## 目標

1. 忠實還原報告 §5.1–5.7 的完整套件：SKILL.md、references 兩檔、verify_financials.py、五個 subagent、opencode.jsonc
2. 對本 LXC 環境做最小必要的適配（見「適配」節），適配點全部顯式記錄，不悄悄改動
3. 完整研究報告 markdown 原文存入 `docs/`，作為日後微調的依據
4. 推送到用戶預備的 GitHub repo（repo 專用 deploy key）

## 非目標

- 不建立 stock-lab 工作站（另一個項目，本倉推送後再議）
- 不修改 verify_financials.py 的算法邏輯（報告源碼原樣落地）
- 不配置 tushare MCP（無 token；opencode.jsonc 中保持 disabled）
- 教育性研究用途，非投資建議

## 目錄結構

```
cheungstock/
├── README.md                       # 套件說明、安裝方式（複製到工作站 repo 根目錄）
├── LICENSE                          # MIT
├── opencode.jsonc                  # 報告 §5.6 原文（適配後，見下）
├── .opencode/
│   ├── skills/zhang-financial-analysis/
│   │   ├── SKILL.md                # 報告 §5.2 原文（frontmatter + Phase 0–5）
│   │   ├── references/industry-matrix.md     # 報告 §5.3 檔案 A 原文
│   │   ├── references/report-blueprint.md    # 報告 §5.3 檔案 B 原文
│   │   └── scripts/verify_financials.py     # 報告 §5.4 源碼原樣落地
│   └── agents/
│       ├── zhang-extractor.md      # 報告 §5.5 五檔原文（model 字段適配）
│       ├── zhang-forensic.md
│       ├── zhang-market.md
│       ├── zhang-visualizer.md
│       └── zhang-auditor.md
├── docs/
│   ├── DESIGN.md                   # 本文件
│   ├── research-report.md          # 研究報告 markdown 全文（1516 行原文存檔）
│   └── ADAPTATIONS.md              # 環境適配清單：每項改動的原因與可逆性
└── tests/
    └── sample_raw_extracted.json    # 構造一組恆等式可通過的樣本數據
                                     # + 跑 verify_financials.py 冒煙測試的說明
```

## 環境適配（每項都寫入 ADAPTATIONS.md）

報告假設的環境與本 LXC（`agent-lxc`，無 GPU、無 pip、無 sudo）不同，適配如下：

| # | 報告原文 | 本機現實 | 適配方式 |
|---|---|---|---|
| 1 | subagent model：deepseek-v4-flash、claude-sonnet-5-5、gpt-6.2-astra 等（2026.11 假設陣容） | 實際可用 provider/model 以 `opencode models` 核實（本機至少有 glm-5.3） | 安裝時逐檔替換為實際 ID；原文 ID 以註釋形式保留在檔內，方便日後換模型時對照 |
| 2 | PDF 解析：本地 MinerU（GPU）→ Docling（CPU）→ pdfplumber 降級鏈 | 三者皆不可裝；已裝 MinerU 雲端 CLI（`mineru-open-api`，flash-extract 模式，10MB/20頁/批） | SKILL.md Phase 1 與 zhang-extractor.md 的解析說明改為：`mineru-open-api flash-extract <pdf> --pages N-M -o 分批明確檔名`（>20頁文件按 20 頁分段、檔名帶 `_p{range}` 後綴防覆蓋）；原降級鏈以註釋保留 |
| 3 | opencode.jsonc：akshare-one-mcp 以 `uvx` 啟動 | uv 未安裝且不可 sudo | akshare-one 保持配置但 `disabled: true` 並註明「需先安裝 uv」；tushare 維持 disabled |
| 4 | 技能目錄 `.opencode/skills/`（專案級） | 本機全域生效目錄是 `~/.agents/skills/`（pdf-converter 已驗證可註冊） | 套件倉內維持 `.opencode/` 佈局（這是工作站 repo 消費的標準形狀）；同時在本 LXC 全域安裝一份到 `~/.agents/skills/zhang-financial-analysis/` 供現有會話即時使用（README 說明兩種安裝位置） |
| 5 | Playwright 匯出 PDF | 未安裝；可 `npx playwright install chromium` 裝到用戶目錄（無需 sudo） | zhang-visualizer.md 保持原文；README 列為可選依賴安裝命令 |

## 安裝與驗證步驟（獲批後執行）

1. 按目錄結構寫入全部檔案（內容取自報告 markdown 原文，適配點照上表）
2. `opencode models` 核實可用模型 → 替換五個 agent 的 model 字段
3. 構造樣本數據跑 `python3 verify_financials.py` 冒煙測試（恆等式 PASS 路徑 + 故意錯數 FAIL 路徑/退出碼 2）
4. `python3 -m py_compile` 驗證腳本語法
5. git init、commit、經 repo 專用 deploy key 推送 GitHub
6. 全域安裝副本到 `~/.agents/skills/zhang-financial-analysis/`，新會話驗證註冊

## 待用戶回答

- GitHub repo 名稱與 deploy key 檔名（`~/.ssh/<name>_deploy`），公鑰是否已加為 write deploy key
- 全域安裝（~/.agents/skills）是否也要做，還是只留在倉內

## 已否決的方案

- **每公司一 repo 的工作站**：橫向比對要跨倉協調、deploy key 數量爆炸，違反一 LXC 一項目原則
- **無 scaffold 純技能**：斷掉 TTM／下期觸發器／歷史畫像鏈，等於閹割報告的跨期引擎
- **skill 套件與工作站合一倉**：微調升級與實際研究數據互相污染；違背用戶的分倉決定
