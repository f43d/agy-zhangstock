---
name: fetch-financial-reports
description: 從港交所披露易（hkexnews.hk）下載指定港股公司的最新財報文件（年度報告、中期報告、季度業績公告），與本地 companies/<代碼>_<簡稱>/reports/ 目錄對比去重後歸檔；公司目錄不存在時自動建立三層骨架。當用戶要求「下載／獲取／更新某某公司最新財報」或 zhang-financial-analysis 缺少港股 PDF 時觸發。
---

# 披露易財報下載器（fetch-financial-reports）SOP

## 職責分工（鐵律）

- **機械工作歸腳本**：代碼解析、文件檢索、分類識別、期間去重、下載歸檔、建目錄一律由 `.agents/skills/fetch-financial-reports/scripts/fetch_reports.py` 完成，禁止手工拼接 URL。
- **語義工作歸模型**：公司名→5 位代碼解析（必要時用 `scripts/fetch_market.py` 或 `search_web` 核對）、公司說明與回覆整理。

## 執行流程

1. **確定 5 位港股代碼**（如 `00992`、`00005`）。
2. **執行下載腳本**（於倉庫根目錄）：
   ```bash
   python3 .agents/skills/fetch-financial-reports/scripts/fetch_reports.py \
     --code 00992 --lab-root .
   ```
   可選參數：`--types annual,interim,quarterly`（預設全部）、`--dry-run`（僅列清單不下載）。
3. **解析 JSON 輸出並回覆**：
   - `downloaded` 非空 → 報告新下載清單（期間、檔名、大小），即可銜接 `zhang-financial-analysis`。
   - 全部 `skipped`（`reason: already_have`）→ 回覆本地財報已是最新並列出已有各期。
   - 報錯或無文件 → 如實回報，禁止猜測；網絡瞬斷可重試一次。
4. **Git 紀律**：原始 PDF 已被 `.gitignore` 排除（`companies/*/reports/*.pdf`），絕不強制加入 git。

## 範圍與限制

- 僅覆蓋港交所披露易（SEHK）；A 股（巨潮資訊）日後擴展。
- 教育性研究用途，非投資建議。
