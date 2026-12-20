# agy-zhangstock — 張氏法證財務分析 Antigravity 原生套件

本倉庫是張新民教授「張氏法證財務分析框架」（底子／面子／日子、資產負債表重構、母子公司雙表對比、核心利潤獲現率、現金流肖像八型與財務排雷）在 **Google Antigravity** 上的唯一權威版本（由 `cheungstock@271e0ff` 移植並原生化；`cheungstock` 已凍結不再更新）。

> 教育性研究用途，非投資建議。

---

## 三步上手（Clone 即可跑）

### 1. Clone 並在 Antigravity App 開啟工作區

```bash
git clone git@github-agy-zhangstock:f43d/agy-zhangstock.git
```

在 Google Antigravity App 打開此資料夾並信任工作區，Antigravity 會自動載入：
- 常駐規則：`.agents/rules/zhang-iron-rules.md` ＋ `AGENTS.md`
- 主技能與下載器：`.agents/skills/zhang-financial-analysis/`、`.agents/skills/fetch-financial-reports/`
- 4 個自訂子代理：`.agents/agents/zhang-{extractor,forensic,market,auditor}.md`

### 2. 安裝字體與憑證（macOS / Linux 一次完成）

```bash
# macOS：安裝 Noto Sans CJK TC（Linux 請放 ~/.fonts 並執行 fc-cache -fv）
mkdir -p ~/Library/Fonts
BASE="https://cdn.jsdelivr.net/gh/notofonts/noto-cjk@main/Sans/OTF/TraditionalChinese"
curl -fsSL "$BASE/NotoSansCJKtc-Regular.otf" -o ~/Library/Fonts/NotoSansCJKtc-Regular.otf
curl -fsSL "$BASE/NotoSansCJKtc-Bold.otf" -o ~/Library/Fonts/NotoSansCJKtc-Bold.otf

# 阿里百煉 Qwen3.5-OCR 金鑰（首選，~¥1/份；不入倉、不進對話）
mkdir -p ~/.secrets && chmod 700 ~/.secrets
read -s "?貼上 DashScope API key 後按 Enter: " KEY && printf '%s' "$KEY" > ~/.secrets/dashscope_api_key && unset KEY && chmod 600 ~/.secrets/dashscope_api_key
# 若使用百煉業務空間專屬域名，加入 ~/.zshenv：
# export DASHSCOPE_BASE_URL="https://<WorkspaceId>.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

# 選用備援：Mistral OCR 金鑰（~/.secrets/mistral_api_key，chmod 600）

# 選用：連接 LAN futu-proxy（維持單點 OAuth；不可用時自動降級 web search）
# export FUTU_PROXY_URL="http://192.168.1.95:8100"
# export NO_PROXY="${NO_PROXY:+${NO_PROXY},}192.168.1.95,127.0.0.1,localhost"
```

### 3. 一句話觸發全流程

在 Antigravity 對話框輸入：

> **用張氏框架分析 00992**

（或輸入 `/zhang-financial-analysis`）即自動啟動完整 **Phase 0–5** 流水線：環境自檢 → 披露易下載 PDF → Qwen3.5-OCR 解析 → 三表抽取與恆等式驗證 → 法證深挖＋行情對標並行 → 寫內容契約與圖表 → 零參數渲染 HTML／PDF／NotebookLM 專用 `.md` → 確定性數值閘門＋獨立唯讀審計 → 預設自動上載 `.md` 至 Gemini Notebook 並交付報告。**無需再記任何腳本路徑或參數。**

---

## 套件結構

```text
agy-zhangstock/
├── AGENTS.md                                      # 專案快速上手與護欄（常駐）
├── models.yaml                                    # 主編與 4 個子代理模型路由配置
├── scripts -> .agents/skills/zhang-financial-analysis/scripts  # 單一真相符號連結
├── .agents/
│   ├── rules/zhang-iron-rules.md                  # 六條法證鐵律、一句話觸發與 D4 降級規範
│   ├── skills/
│   │   ├── zhang-financial-analysis/
│   │   │   ├── SKILL.md                           # Phase 0–5 SOP（含 /zhang-financial-analysis）
│   │   │   ├── assets/theme.css                   # 唯一權威樣式表 v1.1（含舊報告兼容層）
│   │   │   ├── assets/echarts.min.js              # 內嵌離線圖表庫
│   │   │   ├── references/                        # style-standard / report-blueprint / industry-matrix
│   │   │   └── scripts/
│   │   │       ├── verify_financials.py           # 確定性會計恆等式、單季倒推、TTM、紅線
│   │   │       ├── ocr_qwen.py                    # 阿里百煉 Qwen3.5-OCR PDF → 帶頁碼 Markdown（首選）
│   │   │       ├── ocr_mistral.py                 # Mistral OCR PDF → 帶頁碼 Markdown（備援）
│   │   │       ├── build_report.py                # 統一渲染管線（零參數，跨 macOS/Linux）
│   │   │       ├── check_numbers.py               # D4 第一層確定性數值核對閘門
│   │   │       └── migrate_legacy.py              # 舊報告換皮遷移（跨 macOS/Linux）
│   │   └── fetch-financial-reports/
│   │       ├── SKILL.md                           # 港交所披露易財報下載 SOP
│   │       └── scripts/fetch_reports.py           # 檢索、分類、去重下載與建骨架
│   └── agents/
│       ├── zhang-extractor.md                     # flash：OCR 解析＋三表結構化＋恆等式核驗
│       ├── zhang-forensic.md                      # inherit：資產重構、母子公司雙表、附註深挖
│       ├── zhang-market.md                        # flash：futu-proxy／futu CLI／web 行情與同業對標
│       └── zhang-auditor.md                       # flash（嚴格唯讀）：D4 獨立審計與行文校對
├── companies/00992_聯想集團/                      # 標的分檔（stance.md；reports/*.pdf 不入倉）
├── workspace/                                     # 法證底稿與審計紀錄（文字與 JSON 入倉）
├── output/                                        # 交付報告（Markdown、互動 HTML、A4 PDF）
├── tests/                                         # verify_financials.py 冒煙測試（PASS + FAIL）
└── docs/                                          # PORTING.md / PORTING-REGRESSION.md / SESSION-LOG.md
```

---

## 模型路由與 D4 審計降級規範（見 `models.yaml`）

| 角色 | Antigravity 檔位 | 對應模型 | 權限與職責 |
|---|---|---|---|
| 主編（Main） | `pro`（建議 High） | Gemini Neon | 總控編排、撰寫 `report_v1.md`＋`charts_v1.json`、執行 `build_report.py` |
| `zhang-forensic` | `inherit` | Gemini Neon | 資產重構、母子公司對比、附註深挖與行業排雷 |
| `zhang-extractor` | `flash` | Gemini Helium | 分卷 OCR、抽取三表、`verify_financials.py` 恆等式門禁 |
| `zhang-market` | `flash` | Gemini Helium | 行情估值、同業對標、期後重大公告 |
| `zhang-auditor` | `flash` | Gemini Helium | **嚴格唯讀**（僅 `read_file`、`send_message`）＋全新隔離 context |

> **D4 審計降級說明**：本環境僅開放 Google Gemini 系列模型，無法進行跨廠家交叉審計。每份報告強制執行三層補償：① `scripts/check_numbers.py` 確定性數值閘門（容差 0.01）；② 同廠異變體（主編 Pro vs 審計 Flash）＋全新 context＋嚴格唯讀 `zhang-auditor`（有 BLOCKER 退回修正，最多 2 輪）；③ 報告附錄明示降級聲明，絕不假裝完成跨廠家核驗。

---

## 常用驗證與渲染指令

```bash
# 1) 確定性恆等式冒煙測試（預期退出碼 0）
python3 scripts/verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/verify_pass.json

# 2) 零參數統一渲染（自動讀 workspace/report_v1.md ＋ charts_v1.json → output/）
python3 scripts/build_report.py

# 3) D4 第一層確定性數值閘門（輸出 workspace/number_check.md）
python3 scripts/check_numbers.py

# 4) 舊報告換皮遷移至 v1.1 樣式
python3 scripts/migrate_legacy.py old.html new.html --pdf
```

---

## 更多文件

- `docs/PORTING.md` — OpenCode → Antigravity 移植架構、macOS 適配實測紀錄與已知限制
- `docs/PORTING-REGRESSION.md` — 聯想 00992 完整回歸差異表（10/10 錨點吻合＋4 項審計 BLOCKER 修正）
- `docs/SESSION-LOG.md` — 演進與實測工作日誌
- `docs/research-report.md` — 張氏法證框架方法論研究全文
