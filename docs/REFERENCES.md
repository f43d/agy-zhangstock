# 參考源頭與權威書目清單（Cleaned Bibliography）

> 本清單已進行開源前版權與有效性清洗：僅保留正版出版書目、學術論文、官方監管公告、合法開源 GitHub 倉庫與技術文檔，已移除前期研究 PDF 附錄中混雜之非官方電子書下載站與失效／佔位網址。

## 1. 專案原始研究與兄弟倉庫
* **Gemini Deep Research 啟動研究連結**（個別對應標題待補確認）：
  * <https://share.gemini.google/owigDraK6D0N>
  * <https://share.gemini.google/IrMMwL6jjM4V>
* **美股技術棧評估討論（Gemini AI Mode）**：<https://share.google/aimode/6AqlnXvLYvkbIQnAW>
* **本倉庫歸檔之啟動藍圖**：`docs/research-report.md`（原 60 頁《張氏財報框架與Skill設計》文字歸檔）
* **獨立美股兄弟倉庫**：<https://github.com/f43d/agy-usstock>

## 2. 財經理論、專著與學術研究
* **張新民**：《從報表看企業——數字背後的秘密》（第 4 版／第 5 版，中國人民大學出版社；豆瓣書目：<https://m.douban.com/book/subject/27177950/> ）
* **張新民**：《張新民教你讀財報》（微信讀書：<https://weread.qq.com/web/bookDetail/a6932010813ab789bg0155e6> ）
* **張新民、金瑛（2022）**：〈資產負債表重構：基於數字經濟時代企業行為的研究〉，《管理世界》
* **Nick Antill、Kenneth Lee**：*Company Valuation Under IFRS*（2nd Edition, Harriman House）——本專案 `CVUFR 2e` 法證透鏡與港股估值調整之方法論參考
* **唐朝**：《手把手教你讀財報》（現金流肖像八型分類脈絡參考）
* **黃世忠**：〈財務舞弊識別框架構建——基於會計信息系統論及大數據視角〉（<https://www.casvi.org/h-nd-1607.html> ）
* **Michael J. Mauboussin & Alfred Rappaport**：*Expectations Investing*（美股 Reverse DCF 反向折現方法論基礎）
* **University of Chicago Booth School of Business**：*Financial Statement Analysis with LLMs*（匿名化標準財務報表預測研究；本專案脫敏盲評之學術依據）
* **經典量化與會計品質因子**：Piotroski F-Score、Beneish M-Score、Sloan Accruals、Altman Z-Score、Novy-Marx Gross Profitability

## 3. 官方監管公告與準則指南
* **香港交易所披露易（HKEXnews）**：<https://www.hkexnews.hk/>（例：中國移動 2026-11-20 會計估計變更公告 <https://www.hkexnews.hk/listedco/listconews/sehk/2026/1120/2026112001355_c.pdf> ）
* **HKFRS vs. IFRS 差異指南**：<https://hkfilings.app/guides/hkfrs-vs-ifrs/>
* **美國證監會 SEC EDGAR**（美股倉庫使用）：<https://www.sec.gov/edgar>
* **St. Louis Fed FRED**（`DGS10` 10Y Treasury）：<https://fred.stlouisfed.org/>

## 4. 採用、借鏡與評估後跳過之開源專案
### 已借鏡／相關財經開源項目
* **`dgunning/edgartools`**：<https://github.com/dgunning/edgartools> （`agy-usstock` SEC XBRL 骨幹）
* **`TauricResearch/TradingAgents`**：<https://github.com/TauricResearch/TradingAgents> （兩輪多空辯論＋風險經理架構）
* **`vals-ai/finance-agent`**：<https://github.com/vals-ai/finance-agent> （延後規劃之 LLM 財報基準評測參考）
* **`CSlawyer1985/financial-statement-analyst`**：<https://github.com/CSlawyer1985/financial-statement-analyst>
* **`July-79-star/financial-report-analyst`**：<https://github.com/July-79-star/financial-report-analyst>
* **`zwldarren/akshare-one-mcp`**：<https://github.com/zwldarren/akshare-one-mcp>
* **`buuzzy/tushare_MCP`**：<https://github.com/buuzzy/tushare_MCP>
* **`noho/dayu-agent`**：<https://github.com/noho/dayu-agent>
* **`zinan92/equity-research`**：<https://github.com/zinan92/equity-research>
* **`WangYizhang01/Stocks-Analysis`**：<https://github.com/WangYizhang01/Stocks-Analysis>

### 評估後決定跳過之對照項目（詳見 `docs/DECISIONS.md` ADR-010）
* **`OpenBB-finance/OpenBB`**：<https://github.com/OpenBB-finance/OpenBB>
* **`virattt/dexter`**：<https://github.com/virattt/dexter>
* **`AI4Finance-Foundation/FinRobot`**：<https://github.com/AI4Finance-Foundation/FinRobot>

## 5. Agent 平台、文件解析與視覺化工具文檔
* **OpenCode 中文文檔**：<https://opencodecn.com/docs/agents> 、<https://opencodecn.com/docs/skills> 、<https://opencodecn.com/docs/mcp-servers>
* **`vercel-labs/skills`**：<https://github.com/vercel-labs/skills>
* **`awesome-opencode/awesome-opencode`**：<https://github.com/awesome-opencode/awesome-opencode>
* **`opendatalab/OmniDocBench`**：<https://github.com/opendatalab/OmniDocBench>
* **`yzlabai/docparse-rs` 文件解析研究**：<https://github.com/yzlabai/docparse-rs>
* **`antvis/Infographic`**：<https://github.com/antvis/Infographic>
* **`hardikpandya/stop-slop`**：去 AI 腔潤色技能參考
* **`rretsiem/opencode-hive`**：<https://github.com/rretsiem/opencode-hive>
* **阿里雲百煉 DashScope API 文檔**：<https://help.aliyun.com/zh/model-studio/qwen-api-via-dashscope>
* **Mistral AI API 文檔**：<https://docs.mistral.ai/>
