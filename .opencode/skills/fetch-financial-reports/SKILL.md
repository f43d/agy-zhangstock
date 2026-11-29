---
name: fetch-financial-reports
description: 從港交所披露易（hkexnews.hk）下載指定港股公司的最新財報文件（年度報告、中期報告、季度業績公告），與 stock-lab 工作站本地 companies/<代碼>/reports/ 目錄對比去重後歸檔；公司目錄不存在時自動建立三層骨架。當用戶要求「下載／獲取／更新某某公司最新財報」或想免除手工找 PDF 上傳時觸發。與 zhang-financial-analysis 管線銜接：下載完成後可直接觸發張氏框架分析。
license: MIT
compatibility: opencode
metadata:
  version: "1.0.0"
  domain: equity-research-cn-hk
  data_source: hkexnews-hkex
---
# 披露易財報下載器（fetch-financial-reports）SOP

## 職責分工（鐵律）

- **機械工作歸腳本**：代碼解析、文件檢索、分類識別、期間去重、下載歸檔、建目錄 — 一律由 `scripts/fetch_reports.py` 完成，禁止心算或手工拼接 URL。
- **語義工作歸模型**：公司名→代碼的解析（必要時用 futu-quote 查詢）、公司 README 與 WATCHLIST 節的撰寫、對用戶的回覆。

## 執行流程

1. **確定代碼**：用戶給 5 位代碼（如 00005）直接用；只給名稱（如「滙豐控股」）時先用富途 futu-quote 技能或用戶確認，得到 5 位代碼。
2. **跑腳本**（stock-lab 倉根目錄下）：
   ```sh
   python3 .opencode/skills/fetch-financial-reports/scripts/fetch_reports.py \
     --code 00005 --lab-root .
   ```
   可選：`--types annual,interim,quarterly`（默認全部）、`--dry-run`（只列不下載）。
3. **讀 JSON 輸出並分支**：
   - `downloaded` 有項 → 向用戶報告新下載清單（期間、檔名、大小），提示接續：「使用張氏框架分析 XXX 最新財報（報告在 companies/<代碼>_<簡稱>/reports/）」。
   - 全部 `skipped`（`reason: already_have`）→ 回覆「資料夾中的財務報告已經是最新」，並列出本地已有各期。
   - `new_company: true` → 仿照工作站既有公司建 `companies/<代碼>_<簡稱>/README.md`（代碼、簡稱、幣種、會計準則 HKFRS、按行業選 industry-matrix 模組）+ 在 `WATCHLIST.md` 加一節；公司目錄三層腳本已建。
   - `message` 提示「近三年無…文件」或退出碼非零 → 如實報告，禁止猜渢；網絡失敗可重試一次。
4. **git 紀律**：下載/建骨架後提醒用戶（或經同意後）commit + push，保持法證軌跡。

## 期間去重規則（腳本已寫死，此處供核對）

- 每類（年報/中期/季績）取線上**最新一份**，與本地按「期間標籤」比對：`<代碼>_<期間>_<YYYYMMDD>.pdf`
- 年報期間 = 發布年 − 1（2026 年發布的是 2025 年報）；中期報告 1–3 月發布的屬上年報告期；業績公告按標題關鍵詞歸一（首季/中期/第三季/全年）。
- 同一期間已有檔案即跳過（`already_have`），**不覆蓋不刪除** — 修正版公告以下載日期戳區分新檔。

## 範圍與限制

- 僅覆蓋港交所披露易（HKEX，market=SEHK）；A 股（巨潮資訊）日後擴展。
- 業績公告僅為公告 PDF；其季度數據由 zhang-extractor 於分析時抽取。
- 教育性研究用途，非投資建議。
