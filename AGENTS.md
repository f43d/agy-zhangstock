# agy-zhangstock — 張氏法證財務分析套件（Antigravity 原生版）

本倉庫是張新民「張氏法證財務分析框架」在 **Google Antigravity** 上的唯一權威版本（從 `cheungstock@271e0ff` 移植並原生化）。

## 一句話啟動

直接輸入：**「用張氏框架分析 00992」**（或任何港股／A 股代碼或公司名），亦可用 `/zhang-financial-analysis` 觸發完整 Phase 0–5 流水線。詳細 SOP 見 `.agents/skills/zhang-financial-analysis/SKILL.md`。

## 專案結構

- `.agents/rules/zhang-iron-rules.md` — 常駐六條法證鐵律、一句話觸發與 D4 審計降級規範
- `.agents/skills/zhang-financial-analysis/` — 主技能 SOP、確定性腳本（`scripts/`）、統一樣式資產（`assets/theme.css`、`assets/echarts.min.js`）與參考規範（`references/`）
- `.agents/skills/fetch-financial-reports/` — 港交所披露易財報自動下載技能
- `.agents/agents/` — 4 個專用子代理：
  - `zhang-extractor`（`flash`）：OCR 解析＋三表結構化＋`verify_financials.py` 恆等式門禁
  - `zhang-forensic`（`pro`／旗艦 Neon）：資產重構、母子公司對比、附註深挖與行業排雷
  - `zhang-market`（`flash`）：行情、估值與跨市場同業對標（免帳號公開 `scripts/fetch_market.py` → Web 備援，無須私人券商帳戶）
  - `zhang-auditor`（`flash`，嚴格唯讀）：獨立審計與行文校對（搭配 `scripts/check_numbers.py` 落實 D4 三層補償）
- `scripts/` → `.agents/skills/zhang-financial-analysis/scripts/`（相對符號連結，單一真相）
- `models.yaml` — 主編與 4 個子代理模型路由配置
- `companies/<code>_<名稱>/` — 各標的 `stance.md` 與本地 `reports/`（原始 PDF 不入 git）
- `workspace/` — 中間法證底稿（OCR 文字、JSON、審計報告；文字與 JSON 入倉，大 PDF／圖片不入倉）
- `output/` — 交付報告（Markdown、自包含互動 HTML、A4 PDF）

## 常用指令（零污染執行）

```bash
# 確定性恆等式冒煙測試
python3 scripts/verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/verify_pass.json

# 統一渲染（零參數，自動讀 workspace/report_v1.md 與 workspace/charts_v1.json）
python3 scripts/build_report.py

# 確定性數值閘門（D4 第一層）
python3 scripts/check_numbers.py
```

## 護欄

- 不得改動 `scripts/verify_financials.py` 計算邏輯；不得私自修改 `assets/theme.css`（改樣式須升版並回歸）。
- 憑證僅從環境變數或 `~/.secrets/` 讀取，永不寫入倉庫或對話。
- 本套件僅供教育性財務研究，不構成任何投資建議。
