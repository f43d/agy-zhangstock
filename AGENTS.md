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
- `companies/<code>_<名稱>/` — 各標的 `stance.md`（Git 追蹤）與本地 `reports/`（原始 PDF 不入 git，歸檔至 Google Drive `Zhang-Stocks/<code>_<公司名>/raw_pdfs/`）
- `workspace/` — 輕量法證底稿（結構化 JSON、法證筆記、審計報告與內容契約入倉作為可攜式記憶；重型 `*_ocr.md`、`mineru_*/` 與 PDF／圖片不入 git，長期快取於 Google Drive `Zhang-Stocks/<code>_<公司名>/ocr_cache/`）
- `output/` — 交付報告暫存（NotebookLM 純淨 `.md` 入倉並同步 Drive；重型 `*.pdf` 與 `*.html` 不入 git，歸檔至 Google Drive `Zhang-Stocks/<code>_<公司名>/reports/<period>/`）

## 常用指令（零污染執行）

```bash
# 確定性恆等式冒煙測試
python3 scripts/verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/verify_pass.json

# Google Drive 混合儲存同步（未連線時自動優雅降級）
python3 scripts/sync_gdrive.py --status
python3 scripts/sync_gdrive.py --pull 00005
python3 scripts/sync_gdrive.py --push 00005 --period 2026Q3

# 統一渲染（自動讀 workspace/<code>/report_v1.md 與 charts_v1.json）
python3 scripts/build_report.py --code 00005

# 確定性數值閘門（D4 第一層）
python3 scripts/check_numbers.py --code 00005
```

## 護欄

- 不得改動 `scripts/verify_financials.py` 計算邏輯；不得私自修改 `assets/theme.css`（改樣式須升版並回歸）。
- 憑證僅從環境變數或 `~/.secrets/` 讀取，永不寫入倉庫或對話。
- 本套件僅供教育性財務研究，不構成任何投資建議。
