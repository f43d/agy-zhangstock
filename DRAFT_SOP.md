# 選配分段流程 — Stage 1：僅產出法證與報告底稿（供 Gemini Tasks ／外部執行器使用）

> **選配省配額模式：** 分析單一標的且 Antigravity 配額充裕時，請直接在 Antigravity 使用預設一句話啟動（**「用張氏框架分析 `<代碼>`」**），流程最簡且品質最高。
> 僅在想把高 token 消耗的深度分析與撰稿階段（Phase 1–3）分流至 **Gemini Tasks（Web 獨立配額池）** 時才使用本文件，完成後回到 Antigravity 執行 **`Finalize <代碼>`** 收尾。

## 啟動指令（於 Gemini Tasks Web 連接 `f43d/agy-zhangstock` 後輸入）

> **`Follow DRAFT_SOP.md for <代碼>`** *(例如：`Follow DRAFT_SOP.md for 00700`)*

---

## 必讀規範（執行前先讀完）

1. `AGENTS.md`
2. `.agents/rules/zhang-iron-rules.md`
3. `.agents/skills/zhang-financial-analysis/SKILL.md`
4. `.agents/skills/zhang-financial-analysis/references/industry-matrix.md`
5. `.agents/skills/zhang-financial-analysis/references/style-standard.md`
6. `.agents/skills/zhang-financial-analysis/references/report-blueprint.md`

---

## 執行步驟（僅跑 Phase 1 → Phase 3 底稿，不渲染 PDF）

1. **建立／切換草稿分支：**
   ```bash
   git checkout -b draft/<code>
   ```
   *(若本地或遠端已有 `draft/<code>`，直接切換並延續既有底稿。)*

2. **檢查既有結構化與 OCR 快取（決定起點）：**
   - **情況 A（最常見，已於 Antigravity 先跑完 OCR／抽取）：** 若 `workspace/<code>/verified_metrics.json` 與 `workspace/<code>/blinded_metrics.json` 已存在，**直接跳至步驟 3**。
   - **情況 B（無既有 `verified_metrics.json`）：** 若具備目標財報 `*_ocr.md` 或 OCR 憑證，先抽取 `workspace/<code>/raw_extracted.json`，執行：
     ```bash
     python3 scripts/verify_financials.py --input workspace/<code>/raw_extracted.json --output workspace/<code>/verified_metrics.json
     python3 scripts/blind_metrics.py --code <code>
     ```
     確認全部會計恆等式 `PASS`（退出碼 0）。若缺乏原始 PDF／OCR 憑證，立即回報缺項並停下（可先於 Antigravity `Helium Low` 跑 1 分鐘 Phase 1 抽取並推上 `draft/<code>`）。

3. **Phase 2 — 強制盲評初判 → 解盲法證深挖 ＋ 外部市場對標：**
   - **Step 0（Chicago Booth 盲評）：** 先**只讀** `workspace/<code>/blinded_metrics.json`，於看見公司名與管理層敘事前寫出盲評初判並固定於 `workspace/<code>/forensic_findings.md` 頂端。
   - **市場對標：** 執行 `scripts/fetch_market.py --symbols <code> --peers <同業清單> --sector <auto|bank|general> --output workspace/<code>/market_quotes.json`，補跑一次 `verify_financials.py --market-quotes workspace/<code>/market_quotes.json`，並整理 `workspace/<code>/market_context.md`。
   - **解盲法證：** 讀取 `verified_metrics.json`、`references/industry-matrix.md` 與附註（查閱大型 `*_ocr.md` 一律使用 `python3 scripts/slice_ocr.py` 抽頁），完成資產重構、母子公司對比、行業排雷與「解盲校正說明」，寫入 `workspace/<code>/forensic_findings.md`。

4. **Phase 2.5 — 雙回合多空對抗辯論：**
   - 依據確定性底稿完成 Round 1 立論與 Round 2 反駁（嚴禁心算與「風險＝造假」定罪語氣），彙整至 `workspace/<code>/debate_transcript.md`。

5. **Phase 3 — 撰寫內容契約與圖表設定（v1.1 樣式標準）：**
   - 嚴格遵循 `references/style-standard.md` 與 `references/report-blueprint.md` 撰寫：
     - `workspace/<code>/report_v1.md`（必含 D4 降級聲明、中文年月欄頭、固定元件契約）
     - `workspace/<code>/charts_v1.json`（圖高僅 `200 / 240 / 300`，單一 Y 軸，禁雙軸／雷達／柱線混搭）

6. **移交前確定性數值閘門：**
   ```bash
   python3 scripts/check_numbers.py --code <code>
   ```
   - 修正 `report_v1.md` 或 `charts_v1.json` 內任何數值差異，直到 `check_numbers.py` 為 `0` BLOCKER。

7. **停於 PDF 渲染與獨立審計之前 — 提交並推送草稿分支：**
   - **不要**在此執行獨立 `zhang-auditor` 或 Chrome A4 PDF 渲染（留待 Stage 2 於 Antigravity 執行）。
   - 僅提交輕量文字／JSON 底稿（`*_ocr.md`、`*.pdf` 維持 gitignore）：
     ```bash
     git add workspace/<code>/
     git commit -m "draft(<code>): complete Phase 1-3 forensic & report draft"
     git push -u origin draft/<code>
     ```
   - 回報用戶：`draft/<code>` 已就緒，請於 Antigravity 輸入 **`Finalize <code>`** 完成獨立審計、A4 PDF 渲染與 Google Drive 歸檔。
