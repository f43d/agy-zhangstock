# 設計文件：fetch-financial-reports 技能（披露易財報下載器）

日期：2026-11-29 · 狀態：待用戶批准 · 歸屬：cheungstock 倉新增第二技能

## 意圖

讓代理一句話完成「找 → 比 → 下 → 歸檔」：從港交所披露易（hkexnews.hk）取指定公司的最新財報文件（年報、中期報告、季度業績公告），與 stock-lab 本地 `companies/<代碼>/reports/` 對比去重後下載歸檔；公司目錄不存在時全自動建骨架。消除用戶手動找 PDF + 上傳的環節。

## 技能形態

```
cheungstock/.opencode/skills/fetch-financial-reports/
├── SKILL.md          # 觸發詞「下載/獲取XX最新財報」；流程指令
└── scripts/fetch_reports.py   # 確定性下載器（純 Python 標準庫）
```

## fetch_reports.py 職責（確定性，零心算）

CLI：`python3 fetch_reports.py --code 00005 --lab-root <stock-lab 路徑> [--types annual,interim,quarterly]`

1. **解析 stockId**：披露易 prefix 搜尋（`search/prefix.do?name=<代碼>&market=SEHK`）取內部 stockId 與股票簡稱
2. **檢索文件清單**：`titleSearchServlet.do`（stockId、按日期倒序、rowRange=100、lang=zh）
3. **分類識別**（標題關鍵詞）：`年度報告`→annual、`中期報告`→interim、`業績公告`（含 Q1/Q3/全年/中期業績）→quarterly
4. **去重判定**：每類取線上最新一份，與本地 `companies/<5位代碼>_*/reports/` 既有檔案按「期間」比對 — 已存在即跳過並在報告輸出標記「已是最新」
5. **下載歸檔**：`curl` 下載 PDF（帶 User-Agent），存為 `<代碼>_<期間>_<YYYYMMDD>.pdf`（期間如 `2025年報`、`2026中期報告`、`2026Q1業績公告`）
6. **新公司骨架**：目錄不存在時建 `companies/<代碼>_<簡稱>/{reports,workspace,output}/`，輸出提示 `NEW_COMPANY`（README 與 WATCHLIST 節由 agent 按 SKILL.md 指令補寫 — 語義工作歸模型，機械工作歸腳本）
7. **輸出**：JSON 摘要（downloaded/skipped/new_company/company_dir），退出碼 0；網絡/找不到代碼 → 非零

## SKILL.md 流程（agent 語義層）

1. 解析用戶公司名 → 5 位代碼（可用富途 futu-quote 查，或直接用用戶給的代碼）
2. 跑 `fetch_reports.py`
3. 讀輸出：全部 skipped → 回覆「資料夾中的財報已經是最新」；NEW_COMPANY → 仿照現有公司建 README（簡稱/幣種/行業模組）+ WATCHLIST.md 加節；downloaded → 報告新檔案清單與期間，提示可直接說「使用張氏框架分析…」接續
4. 與張氏管線的銜接點：下載完成後 SKILL.md 提示可直接觸發 zhang-financial-analysis

## 落地步驟（獲批後）

1. cheungstock：寫 SKILL.md + fetch_reports.py → 本地對滙豐 00005 實測（真實檢索+下載到 stock-lab `companies/00005_滙豐控股/reports/`、驗證重跑去重輸出「已是最新」）
2. 更新 cheungstock README（套件內容加第二技能）；install.sh 擴為安裝兩個技能並重裝全域
3. 同步到 stock-lab（.opencode 複製）；stock-lab AGENTS.md 快速上手加觸發詞「幫我下載XX最新財報」段
4. 兩倉 commit + push

## 風險與對策

- 披露易 API 為無文檔公開端點（hkexnews 前端自用）：參數以實測為準寫進 SKILL.md/腳本；實測滙豐是硬驗收
- 檔名期間歧義（如「2026年第一季度業績公告」）：腳本按關鍵詞規則歸一化期間字串，規則寫死並註釋
- A 股公司（日後加）：本技能僅覆蓋披露易（HK）；A 股（巨潮）列為日後擴展，SKILL.md 註明範圍

## 非目標

- 不做 OCR/解析（那是 zhang-extractor 的 MinerU 環節）
- 不改 zhang-financial-analysis 的 SKILL.md（保持報告原文）
