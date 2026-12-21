# agy-zhangstock — 張氏法證財務分析 Antigravity 原生套件

本倉庫是張新民教授「張氏法證財務分析框架」（底子／面子／日子、資產負債表重構、母子公司雙表對比、核心利潤獲現率、現金流肖像八型與財務排雷）在 **Google Antigravity** 上的唯一權威版本（由 `cheungstock@271e0ff` 移植並原生化；`cheungstock` 已凍結不再更新）。

> 教育性研究用途，非投資建議。

---

## 三步上手（本地或 Antigravity 雲端皆可跑，零券商帳號依賴）

### 方式 A：Antigravity 雲端（Remote Agents，推薦 — 電腦關機照跑）

1. 在 Antigravity App（或手機／瀏覽器打開 `antigravity.google.com`）點 **New Project → Remote**，透過 GitHub OAuth 掛載本倉庫。
2. 雲端容器會自動執行倉庫內的 `.agents/environment.json`（`scripts/setup_cloud_env.sh`），自動裝好 `uv`、`Noto Sans CJK TC` 中文字體與 Chromium。
3. 在 **Project Settings → Environment → Environment variables** 填入你自己的 OCR API 金鑰即可開跑（完全不依賴任何私人券商帳戶）：
   - `DASHSCOPE_API_KEY`（阿里百煉 `qwen3.5-ocr`，首選，~¥1/份；選填 `DASHSCOPE_BASE_URL`）
   - 或 `MISTRAL_API_KEY`（Mistral OCR，備援）
   - （選填）`ZHANG_NOTEBOOK_URL`：若想自動開啟個人 Gemini Notebook 協助上載 `.md`，填入你的 Notebook URL。

### 方式 B：本地 macOS / Linux

```bash
git clone https://github.com/<your-org>/agy-zhangstock.git
```

在 Google Antigravity App 打開此資料夾並信任工作區，一次完成字體與 OCR 金鑰設定：

```bash
# macOS：安裝 Noto Sans CJK TC（Linux 可直接執行 bash scripts/setup_cloud_env.sh）
mkdir -p ~/Library/Fonts
BASE="https://cdn.jsdelivr.net/gh/notofonts/noto-cjk@main/Sans/OTF/TraditionalChinese"
curl -fsSL "$BASE/NotoSansCJKtc-Regular.otf" -o ~/Library/Fonts/NotoSansCJKtc-Regular.otf
curl -fsSL "$BASE/NotoSansCJKtc-Bold.otf" -o ~/Library/Fonts/NotoSansCJKtc-Bold.otf

# 阿里百煉 Qwen3.5-OCR 金鑰（首選，~¥1/份；不入倉、不進對話）
mkdir -p ~/.secrets && chmod 700 ~/.secrets
read -s "?貼上 DashScope API key 後按 Enter: " KEY && printf '%s' "$KEY" > ~/.secrets/dashscope_api_key && unset KEY && chmod 600 ~/.secrets/dashscope_api_key

# 選用備援：Mistral OCR 金鑰（~/.secrets/mistral_api_key，chmod 600）
# 選用：個人 NotebookLM 目標連結（export ZHANG_NOTEBOOK_URL="https://notebook.google.com/notebook/<id>"）
```

### 一句話觸發全流程

在 Antigravity 新對話輸入：

> **用張氏框架分析 00992**

（或輸入 `/zhang-financial-analysis`）即自動啟動完整 **Phase 0–5** 流水線：環境自檢 → 披露易下載 PDF → Qwen3.5-OCR 解析 → 三表抽取與恆等式驗證 → 法證深挖＋免帳號公開行情對標並行 → 寫內容契約與圖表 → 零參數渲染 HTML／PDF／NotebookLM 專用 `.md` → 確定性數值閘門＋獨立唯讀審計 → 交付報告（若已設 `ZHANG_NOTEBOOK_URL` 則自動開啟協助上載）。**無需再記任何腳本路徑或參數。**

---

## 套件結構

```text
agy-zhangstock/
├── AGENTS.md                                      # 專案快速上手與護欄（常駐）
├── models.yaml                                    # 主編與 4 個子代理模型路由配置
├── scripts -> .agents/skills/zhang-financial-analysis/scripts  # 單一真相符號連結
├── .agents/
│   ├── environment.json                           # Antigravity 雲端（Remote Agents）自動初始化配置
│   ├── rules/zhang-iron-rules.md                  # 六條法證鐵律、一句話觸發與防卡死護欄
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
│   │   │       ├── slice_ocr.py                   # 零膨脹 OCR 索引與精準抽頁工具
│   │   │       ├── fetch_market.py                # 免帳號公開行情與跨市場同業估值（yfinance）
│   │   │       ├── setup_cloud_env.sh             # 雲端 Linux 字體／Chromium／uv 一鍵初始化
│   │   │       ├── build_report.py                # 統一渲染管線（零參數，跨 macOS/Linux）
│   │   │       ├── check_numbers.py               # D4 第一層確定性數值核對閘門
│   │   │       └── migrate_legacy.py              # 舊報告換皮遷移（跨 macOS/Linux）
│   │   └── fetch-financial-reports/
│   │       ├── SKILL.md                           # 港交所披露易財報下載 SOP
│   │       └── scripts/fetch_reports.py           # 檢索、分類、去重下載與建骨架
│   └── agents/
│       ├── zhang-extractor.md                     # flash：OCR 解析＋三表結構化＋恆等式核驗
│       ├── zhang-forensic.md                      # inherit：資產重構、母子公司雙表、附註深挖
│       ├── zhang-market.md                        # flash：公開行情（yfinance／web）與跨市場同業對標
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
