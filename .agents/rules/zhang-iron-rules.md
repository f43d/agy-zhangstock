---
trigger: always_on
description: 張氏法證財務分析常駐鐵律、一句話觸發規則、樣式唯一權威與 D4 審計降級規範。
---

# 張氏法證財務分析 — 常駐鐵律（Antigravity Rules）

## 一句話觸發規則（最高優先）

當用戶說出 **「用張氏框架分析 <股票代碼或公司名>」**（或輸入 `/zhang-financial-analysis`）時：
- **立即啟動完整 SOP**（讀取並依序執行 `.agents/skills/zhang-financial-analysis/SKILL.md` 的 Phase 0–5）。
- **禁止**在未自檢前向用戶索取路徑、腳本參數或渲染指令。
- Phase 0 先一次檢查全部前置條件（Python/`uv`、Chrome/Chromium、Noto Sans CJK TC 字體、DashScope/Mistral/MinerU 憑證存在性、公開行情腳本、PDF 是否已存在）；若有缺失，**一次列清全部缺項**再停下，不得邊跑邊問。
- **選配交付至 Gemini Notebook（NotebookLM）**：每次執行 `build_report.py` 都會自動產出 NotebookLM 專用純淨 Markdown（`output/<code>_<公司>_<period>_<rating>_<score>分.md`）；若用戶有設定環境變數 `ZHANG_NOTEBOOK_URL`（或於對話中指定 Notebook URL），Phase 5 才自動開啟該 Notebook 協助上載，未設定時僅保存本地檔案。

## 六條不可違反的法證鐵律

1. **禁止心算**：所有比率、增速、單季倒推（Q2=H1-Q1、Q3=9M-H1、Q4=FY-9M）、TTM 滾動值、資產重構加總與會計恆等式，一律交由 `scripts/verify_financials.py` 計算並寫入 `workspace/verified_metrics.json`，禁止模型心算或估算。
2. **禁止無來源數字**：報告每一個數字必須能回溯至 `workspace/verified_metrics.json`、`workspace/report_metrics.json` 或具體財報頁碼／附註編號；財報未披露的項目必須明寫「本期未披露」，嚴禁編造。
3. **風險 ≠ 造假**：凡發現財務異象（存貨激增、應收賬齡惡化、存貸雙高、明股實債跡象等），一律以「客觀現象 → 會計／商業機理 → 正反兩種合理解釋 → 下期驗證指標」四段論陳述，不得下法律定罪結論。
4. **必穿透附註與母公司報表**：凡屬年報或中報全文，強制查核存貨明細、應收賬齡與壞賬準備、有息負債與一年內到期非流負明細、受限資產、關聯方往來、非經常性損益與母公司三表，禁止只讀合併主表。
5. **樣式唯一權威（Style Single Source of Truth）**：報告視覺**只能**由 `.agents/skills/zhang-financial-analysis/assets/theme.css` ＋ `scripts/build_report.py` 決定。**禁止**在報告 HTML 內另寫 `<style>`、另選字體、另調色或自創元件；圖表高度只准 `200 / 240 / 300` px，嚴禁雙 Y 軸、雷達圖與柱線混搭圖。
6. **頁數不限，只約束密度**：頁數由內容自然決定；只驗收排版密度（平均空白 ≤18%、單頁 ≤35%）。

## 審計降級規範（D4 強制三層補償）

本環境僅有 Gemini 系列模型，無法執行跨廠家交叉審計。每份報告**必須**執行三層補償且於報告附錄明示，**嚴禁假裝已完成跨廠家審計**：
1. **確定性數值閘門**：先執行 `python3 scripts/check_numbers.py` 產出 `workspace/number_check.md`（容差 0.01）。
2. **同廠異模型＋全新 context＋唯讀**：派遣 `.agents/agents/zhang-auditor.md`（`model: flash`，僅具 `view_file`、`send_message`，與主編旗艦 Pro 分離）。
3. **附錄強制聲明**：每份報告附錄必含：
   > 本期審計為「同廠異模型 + 確定性腳本」降級版，非跨廠家交叉核驗。

## 安全與防卡死護欄

- **上下文與長串流護欄（防 `unexpected EOF` 卡死）**：
  - 分析**新股票**前，若當前對話已累積大量歷史（非新對話），應先建議用戶開新對話或執行 `/compact`；各標的底稿一律隔離存於 `workspace/<代碼>/`（避免覆蓋既有公司回歸基準）。
  - 查閱財報 OCR 檔（`*_ocr.md`）一律先用 `python3 scripts/slice_ocr.py index/search/pages` 精準抽頁，嚴禁把整本數百 KB 財報直接讀進 LLM 上下文。
  - 撰寫長檔（如 `report_v1.md`）採分段寫入（每次 ≤2,500 tokens，配合 `Append: true`），避免單次長串流逾時斷線。
- 絕不在 repo、報告或對話中輸出任何 API key、OAuth token 或帳號密鑰（DashScope、Mistral、MinerU 等）。
- 原始財報 PDF（`companies/*/reports/*.pdf`）、分卷 PDF（`workspace/**/*.pdf`）、重型 OCR 原始轉錄（`workspace/**/*_ocr.md`、`workspace/mineru_*/`）、OCR 斷點快取（`*.cache.jsonl`）、OCR 圖片與渲染成品（`output/*.pdf`、`output/*.html`）不入 git，統一歸檔於 Google Drive `Zhang-Stocks/<code>_<公司名>/`；輕量結構化 JSON、已消化法證底稿、內容契約與 NotebookLM `.md` 入倉保留跨平台可攜式記憶。
- 教育性研究用途，非投資建議。
