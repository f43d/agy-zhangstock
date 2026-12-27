---
name: finalize-report
description: 選配分段流程 Stage 2 — 拉取由 Gemini Tasks（或外部執行器）產出的 draft/<code> 分支，執行 D4 確定性數值閘門、派遣嚴格唯讀隔離上下文的 zhang-auditor 子代理、修正 BLOCKER、執行統一 A4 PDF／HTML／NotebookLM 渲染與空白率視覺驗收、更新 stance.md、同步歸檔至 Google Drive 並建立 PR。當用戶輸入「Finalize <代碼>」或「/finalize-report <代碼>」時觸發。
---

# 收尾張氏財務分析報告（選配分段流程 — Stage 2）

> **適用時機：** 僅當 Stage 1（`DRAFT_SOP.md`）已將 `workspace/<code>/` 推送至 `draft/<code>` 分支時使用。單一標的常規分析仍建議直接用「用張氏框架分析 `<代碼>`」。
> **建議 Antigravity UI 模型：** `Gemini Helium (Medium)`，大幅節省配額同時完整保留 D4 獨立審計與 Chrome A4 PDF 排版品質。

## 一句話觸發

- **`Finalize <代碼>`** ／ **`/finalize-report <代碼>`** ／ **`Finalize draft/<代碼>`**

---

## 執行步驟（僅跑 Phase 4 獨立審計與 Phase 5 交付歸檔）

1. **拉取並切換草稿分支：**
   ```bash
   git fetch origin
   git checkout draft/<code>
   git pull --ff-only origin draft/<code>
   ```
   確認 `workspace/<code>/verified_metrics.json`、`workspace/<code>/report_v1.md` 與 `workspace/<code>/charts_v1.json` 齊備；若有缺項，一次列清並停下。

2. **Phase 4 第一層 — 確定性數值閘門：**
   ```bash
   python3 scripts/check_numbers.py --code <code>
   ```
   檢視 `workspace/<code>/number_check.md`。

3. **Phase 4 第二層 — 獨立唯讀審計（`zhang-auditor`）：**
   - 派遣 `zhang-auditor`（`TypeName: "zhang-auditor"`, `Model: "flash"`，嚴格唯讀、全新隔離 context）。
   - 將其完整審計報告存檔於 `workspace/<code>/audit_report.md`。

4. **統一渲染與視覺空白率驗收：**
   ```bash
   python3 scripts/build_report.py --code <code>
   ```
   - 確認產出 `output/<code>_<period>_zhang_report.pdf`、`output/<code>_<period>_zhang_report.html` 與 NotebookLM 專用 Markdown `output/<code>_<公司>_<period>_<rating>_<score>分.md`。
   - 驗收 PDF 頁面：無豆腐塊／截斷、SVG 圖表清晰、平均底部空白 ≤18%、單頁 ≤35%。

5. **修訂迴圈（最多 2 輪）：**
   - 若 `number_check.md`、`zhang-auditor` 或排版密度驗收有任何 `BLOCKER`，修訂 `workspace/<code>/report_v1.md` 或 `workspace/<code>/charts_v1.json`，重跑 `check_numbers.py`、`build_report.py` 與 `zhang-auditor` 直至 `AUDIT_VERDICT: PASS`。

6. **Phase 5 — 更新立場檔、混合儲存歸檔與開啟 PR：**
   - 更新 `companies/<code>_<名稱>/stance.md`（日期、收市價、評級、核心指標與下期驗證／破位觸發指標）。
   - 若已連線 Google Drive，執行 `python3 scripts/sync_gdrive.py --push <code> --period <period>` 將 PDF／HTML／NotebookLM MD 歸檔至 `Zhang-Stocks/<code>_<公司名>/reports/<period>/`（未連線則優雅降級保留於本地 `output/`）。
   - 執行 `python3 -m unittest tests/test_pipeline.py -v` 確認管線回歸通過。
   - 提交更新後的 `workspace/<code>/`、`companies/<code>_<名稱>/stance.md` 與 NotebookLM `.md`（重型 `*.pdf`／`*.html` 維持 gitignore），推送 `draft/<code>` 並開啟 PR 合併至 `main`。
   - 向用戶彙報交付路徑、Drive 連結（若有）、審計結論與下期追蹤指標。
