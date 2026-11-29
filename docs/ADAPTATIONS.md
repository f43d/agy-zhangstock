# 環境適配清單（ADAPTATIONS）

日期：2026-11-29 · 目標機器：`agent-lxc`（LXC 205，無 GPU、無 pip、無 sudo；Node v26 於 `~/.local/node`）

本倉的套件內容以 Gemini Deep Research 報告 §5 為原文落地（全文見 `docs/research-report.md`）。以下為對本機環境的**全部**顯式適配，每項含原文、現實、適配方式與可逆性。原文一律以註釋形式保留在改動處，方便日後換環境時還原。

## 1. 五個 Subagent 與主會話的 model 綁定

| | 報告原文（2026.11 假設陣容） | 本機綁定（`opencode models` 核實） |
|---|---|---|
| 主會話（opencode.jsonc `model`） | `anthropic/claude-opus-5-5` | `baidu-qianfan-tokenplan/deepseek-v4-pro-0813` |
| zhang-extractor | `deepseek/deepseek-v4-flash` | `baidu-qianfan-tokenplan/deepseek-v4.1-flash-1017` |
| zhang-forensic | `deepseek/deepseek-v4-pro` | `baidu-qianfan-tokenplan/deepseek-v4-pro-0813` |
| zhang-market | `anthropic/claude-sonnet-5-5` | `baidu-qianfan-tokenplan/deepseek-v4.1-flash-1017` |
| zhang-visualizer | `anthropic/claude-sonnet-5-5` | `baidu-qianfan-tokenplan/glm-5.3` |
| zhang-auditor | `openai/gpt-6.2-astra` | `baidu-qianfan-tokenplan/glm-5.3` |

- **綁定邏輯**：沿用本機全域 opencode.jsonc 既有路由慣例 — orchestrator `deepseek-v4-pro-0813`（1M context，長文中文敘事）、executor `deepseek-v4.1-flash-1017`（便宜快速、機械工作）、reviewer `glm-5.3`（與 DeepSeek **異構**交叉核驗）。報告的硬性要求「審計者與主編必須跨廠家」由 zhang-auditor(glm) vs 主編(deepseek) 滿足；forensic 與主編同模型（深度推理用途相同）。
- **可逆性**：完全可逆 — 原文 ID 以 `# 報告原文：...` 註釋保留在每個 `model:` 行；日後加入 Gemini API 或其他供應商後直接換字段值即可。

## 2. PDF 解析路徑：三級鏈（MinerU precision → MinerU flash → Mistral OCR）

- **報告原文**：本地降級鏈 MinerU（GPU 優先）→ Docling（CPU 優先）→ pdfplumber／PyMuPDF。
- **本機現實**：本地解析三者皆不可裝（無 GPU、無 pip）；雲端 CLI `mineru-open-api` 已裝（`~/.local/node/bin/`）。flash-extract 免認證但限 ≤10MB／≤20 頁；precision（`extract`）需免費 Token（`mineru-open-api auth` 交互配置，https://mineru.net/apiManage/token），≤200MB／≤600 頁。
- **適配（2026-11-29 滙豐實戰後升級）**：實戰暴露「大檔無 Token」斷檔（滙豐年報 18.6MB／377 頁超 flash 上限），加入第 3 級 `scripts/ocr_mistral.py`（Mistral OCR：POST /v1/ocr、base64 上傳、`table_format: markdown`，≤50MB／≤1000 頁；憑證從 `MISTRAL_API_KEY` 或 `~/.secrets/mistral_api_key` 讀取，不寫入倉庫不進對話）。選擇規則寫入 SKILL.md Phase 1 與 zhang-extractor.md 步驟 1；原降級鏈以括號註釋保留。zhang-extractor permissions 已含 `python3 *` allow（Mistral 腳本經 python3 調用）與 `mineru-open-api *` allow。
- **表格保真度分級**：MinerU precision（完整）> flash（佔位符）／Mistral OCR（markdown 級）；後兩級產出必須經 verify_financials.py 恆等式核驗兜底。
- **可逆性**：可逆 — 裝回本地 MinerU/Docling 後刪除適配文字、按註釋還原。

## 3. akshare-one MCP：維持報告原文啟用（適配撤銷記錄）

- **報告原文**：`uvx akshare-one-mcp`，`disabled: false`（免費 A 股雙源）。
- **部署初期情報**：以為本機無 uv 需 disabled — **已被實測推翻**：`uvx 0.13.8` 存在於 `~/.local/bin/`，且配置熱載入時 uvx 成功啟動了服務器（akshare-one 工具即時出現在本會話）。
- **最終狀態**：`disabled: false`（報告原文），服務器已驗證可啟動。tushare 維持 `disabled: true`（無 token；`{env:TUSHARE_TOKEN}` 注入結構保留，取得 token 後改 false 即用）。
- **可逆性**：不涉及改動（保持原文）；此條僅記錄情報修正過程。

## 4. opencode.jsonc 其餘字段

- `model`：見適配 #1。
- `skills` 全域路徑：報告原文 `~/.config/opencode/skills` → 本機實際生效目錄 `~/.agents/skills`（本機全域 opencode.jsonc 的 `skills.paths` 指定；pdf-converter 技能已在此路徑驗證註冊成功）。
- 其餘字段（compaction、permissions 白名單、`npx skills add` ask）全部報告原文，無改動。

## 5. Playwright（可選依賴）

- **報告原文**：zhang-visualizer 檢測到 Playwright 時匯出高保真 PDF。
- **本機現實**：未安裝，但 `npx playwright install chromium` 可裝到用戶目錄（無需 sudo）。
- **適配**：agent 檔保持原文（檢測式行為，未裝時自然跳過）；README 列出可選安裝命令。
- **可逆性**：無改動。

## 6. 腳本路徑策略（repo 原文 + install.sh 安裝時改寫）

- **問題**：SKILL.md 與 zhang-extractor.md 內 hardcoded `python3 .opencode/skills/zhang-financial-analysis/scripts/verify_financials.py` 是專案相對路徑；全域安裝（`~/.agents/skills/`）時該路徑不存在。
- **決策**（用戶批准方案）：repo 內保持報告原文不改；`install.sh` 在全域安裝副本中以 `sed` 將 **SKILL.md 與 zhang-extractor.md 兩檔**的該路徑改寫為 `~/.agents/skills/zhang-financial-analysis/scripts/verify_financials.py`。
- **可逆性**：repo 永遠是原文（單一真相）；全域副本由 install.sh 管理，重跑即重新生成。

## 7. frontmatter `---` 分隔符重建（格式修復，非適配）

Gemini 導出的報告 markdown 把 SKILL.md 與五個 agent 檔 YAML frontmatter 的 `---` 分隔符吃掉了。落地時重建 `---`（開頭/結尾各一），frontmatter 內容逐字原文。此為格式修復；證據：SKILL.md 重建後立即被 OpenCode 即時註冊成功。
