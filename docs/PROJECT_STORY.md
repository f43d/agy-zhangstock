# 由零編程基礎到雙倉庫機構級財報分析系統：`agy-zhangstock` 與 `agy-usstock` 開源專案全紀錄

> **文件定位**：這是一份寫給**開源社群、未來協作者與完全零基礎讀者**的專案正史與架構白皮書（Project Chronicle & Architecture Guide）。它忠實記錄一位對計算機編程毫無正式訓練與經驗的發起者，如何在約一個月內（2026-11-29 至 2026-12-29）借助 AI 深度研究與多智能體協作，打造出一套涵蓋**港股／A 股（`f43d/agy-zhangstock`）**與**美股（`f43d/agy-usstock`）**的自動化法證財報分析工具。
>
> **讀者預設**：假設你**從未寫過程式碼、沒有 AI 開發經驗、也沒有受過正式會計或財務報表訓練**。文中所有專業概念都會先以日常比喻與白話拆解，再帶入真實架構、數據與取捨。
>
> **版本快照**：本文件整合截至 **2026-12-29** 之專案真實紀錄——涵蓋 `f43d/agy-zhangstock` 的 27 筆 Git Commits（`5c387fa` → `a647e3b`）、60 頁啟動藍圖研究（已歸檔於 `docs/research-report.md`）、`f43d/agy-usstock` 的誕生與 `$0 Upgrade Pack` 雙向升級、**15 隻港股**實戰報告與 **3 隻美股**驗證報告。少數尚待從個人帳單或原始連結補齊的欄位以 `[待補]` 明確標示，絕不臆測。

---

## 雙倉庫專案總覽（Twin-Repository Architecture）

| 項目 | 中港股倉庫：`f43d/agy-zhangstock` | 美股獨立倉庫：`f43d/agy-usstock` |
| :--- | :--- | :--- |
| **血緣與關係** | 主倉庫（`#1–#18` 移植自 `cheungstock@271e0ff`，`#19–#27` 為原生 Antigravity 演進） | 獨立兄弟倉庫（僅繼承 `theme.css`＋ECharts 視覺規範與多代理審計模式，底層數學為 100% 原生 US GAAP） |
| **主要目標市場** | 中國內地 A 股（CAS）與香港股市（HKFRS / IFRS） | 美國股市（US GAAP / SEC EDGAR） |
| **核心方法論** | 張新民教授「張氏財務分析框架」（原著「八看」＋法證穿透）＋ *Company Valuation Under IFRS 2e.*（`CVUFR 2e`）法證透鏡＋多行業徹底重構配置 | 實證量化與美股法證框架（Piotroski F-Score、Beneish M-Score、Sloan Accruals、Novy-Marx、ROIC vs. WACC、`FCF − SBC`、Reverse DCF）＋ 繼承確定性驗證紀律 |
| **核心資料管道** | `fetch_reports.py`（HKEXnews 下載去重）→ **3 層 PDF OCR 解析鏈**（`ocr_qwen.py` → `ocr_mistral.py` → `mineru`＋`slice_ocr.py` 防卡死）＋ `fetch_market.py`（`yfinance`＋`^TNX` 基準） | **`edgartools`（SEC EDGAR 免費官方 XBRL＋附註原文＋Form 4）** ＋ `yfinance` ＋ **FRED `DGS10`／Yahoo `^TNX` 備援**（完全無須 OCR；已評估並**跳過 OpenBB**） |
| **防幻覺核心** | `verify_financials.py` 恆等式硬門禁＋`check_numbers.py`（D4 核數）＋Chicago Booth 脫敏盲評＋兩輪多空辯論＋唯讀 `zhang-auditor`（D4 降級透明聲明） | `verify_us_financials.py` 恆等式與量化運算門禁＋`check_us_numbers.py`＋唯讀 `us-auditor`＋`backtest_pit.py` 點對點回測器＋`$0 Upgrade Pack`（盲評＋多空辯論） |
| **主要輸出形式** | ① A4 精排 PDF（統一主題樣式＋頁尾生成日期）；② 自包含 HTML；③ **Google Gemini Notebook 專用 `.md`**（含圖表展開表格） | 預設繁體中文 4 格式（PDF、HTML、NotebookLM `.md`、`report_zh_v1.md`＋`charts_zh_v1.json`） |
| **儲存與複用** | **Hybrid Storage**：純文字程式與 `stance.md` 存 GitHub；PDF／HTML／`.md` 報告存 **Google Drive** | **Hybrid Storage**：純文字快取與 `stance.md` 存 GitHub；二進制 PDF／HTML 歸檔 **Google Drive** |
| **實戰驗證進度** | **15 隻港股**實戰報告（2026-12-20 至 12-29，覆蓋科技製造、銀行、綜合金融、產險、純壽險、消費金融、零售、航空、電訊信託、高速公路 A+H、農商行） | **3 隻美股**實戰報告（`AAPL`、`ORCL`、`BLZE`）＋煙霧測試全數 PASS |
| **開源狀態** | 正整理開源文件（`LICENSE` 已存在） | `https://github.com/f43d/agy-usstock`（初始 commit `402582f`，後續更新 `0c898f7` 及 `$0 Upgrade Pack`） |

---

## 目錄

1. [第一章：零基礎導讀——讀懂整個專案的四個世界](#第一章零基礎導讀讀懂整個專案的四個世界)
2. [第二章：前因與起末——一個月從「一篇網文」走到「雙倉庫系統」](#第二章前因與起末一個月從一篇網文走到雙倉庫系統)
3. [第三章：完整 Git 提交歷史（`f43d/agy-zhangstock` 共 27 筆 Commits）](#第三章完整-git-提交歷史f43dagy-zhangstock-共-27-筆-commits)
4. [第四章：什麼是「張氏股票分析架構」？原著哲學、公式與經典案例](#第四章什麼是張氏股票分析架構原著哲學公式與經典案例)
5. [第五章：實戰試金石——海康威視（`002415`）五大法證盲區核驗與誠實文化](#第五章實戰試金石海康威視002415五大法證盲區核驗與誠實文化)
6. [第六章：由 A 股走向港股與多行業——行業配置矩陣與 *IFRS 2e.* 補強](#第六章由-a-股走向港股與多行業行業配置矩陣與-ifrs-2e-補強)
7. [第七章：決定性分叉——為何不硬套張氏框架、跳過 OpenBB，另建美股 `agy-usstock`？](#第七章決定性分叉為何不硬套張氏框架跳過-openbb另建美股-agy-usstock)
8. [第八章：雙工具端到端運作流程與真實目錄結構](#第八章雙工具端到端運作流程與真實目錄結構)
9. [第九章：統一視覺與排版規範實錄（`theme.css` v1.1／`zhang-theme.css` v1.0）](#第九章統一視覺與排版規範實錄themecss-v11zhang-themecss-v10)
10. [第十章：真實踩坑紀錄與八大工程取捨——得着與犧牲](#第十章真實踩坑紀錄與八大工程取捨得着與犧牲)
11. [第十一章：實戰驗證樣本總覽（15 隻港股＋3 隻美股）](#第十一章實戰驗證樣本總覽15-隻港股3-隻美股)
12. [第十二章：開源上線前檢核清單與清洗後參考源頭指引](#第十二章開源上線前檢核清單與清洗後參考源頭指引)
13. [附錄：尚待補齊的最後欄位](#附錄尚待補齊的最後欄位)

---

## 第一章：零基礎導讀——讀懂整個專案的四個世界

如果你從未接觸過寫程式、AI 開發工具或財報閱讀，先花五分鐘讀懂這四個世界的生活比喻，後面整套工程設計就會豁然開朗。

### 1.1 財報世界：把上市公司想像成一個家庭

上市公司定期公開的「財務報表」（簡稱財報），本質上就是給公眾與股東看的「家庭帳本與體檢報告」。最關鍵的三張表，各有不可取代的分工：

| 報表名稱 | 張氏口語比喻 | 生活比喻 | 它真正想回答的問題 |
| :--- | :--- | :--- | :--- |
| **資產負債表（Balance Sheet）** | **底子（實力）** | 家庭的「家底清單」 | 你今天手上擁有哪些物業、現金與存貨？又欠了銀行或供應商多少錢？ |
| **損益表／利潤表（Income Statement）** | **面子（能力）** | 這個月的「帳面成績單」 | 這段期間做了多少生意？扣掉成本開支後，「帳面上」賺了還是蝕了？ |
| **現金流量表（Cash Flow Statement）** | **日子（活力）** | 銀行戶口的「真實流水帳」 | 不管帳面怎麼寫，這段期間**真正**流進和流出戶口的現金有多少？ |

另外，報告後面常有一大疊叫**「財務報表附註（Footnotes）」**的小字，動輒過百頁。很多關鍵真相（例如：存貨增加是買了原材料準備做生意，還是貨賣不出去積壓成山？銀行戶口裡的錢有沒有被抵押凍結？）**不會寫在主表頭三頁，而是藏在附註裡**。

三個常見關鍵概念白話版：
* **母公司報表 vs. 合併報表**：合併報表把「整個集團（總部＋所有子公司）」算成一本總帳；母公司報表只看「總部自己」。比對兩者，才知道總部是靠自己賺錢，還是透過往來款向子公司輸血。
* **股份支付開支（SBC, Stock-Based Compensation）**：美國科技公司愛用股票期權／限制性股票當薪水發給員工。當下雖不掏現金，但會分薄現有股東持股比例——是貨真價實的股東成本，絕不能忽略。
* **會計準則（CAS / HKFRS / IFRS / US GAAP）**：就是各地記帳的「共同規則」。內地 A 股用 **CAS**，香港多用 **HKFRS**（與國際 **IFRS** 接軌），美國用 **US GAAP**。規則不同，同一筆帳寫法就不一樣，不能盲目套用同一套公式。

### 1.2 AI 與多智能體世界：人類當「總導演」，AI 分工組「劇組」

* **Gemini Deep Research（深度研究）**：開工前的「首席研究顧問」。寫第一行程式前，先翻閱原著、論文、官方財報與開源專案，交出完整藍圖。
* **Prompt（提示詞／工作說明書）**：給 AI 的施工指令。規則越清楚，AI 做出來的工具越少走偏。
* **OpenCode & Google Antigravity（AI 編程協作平台）**：負責施工的 AI 團隊。發起者用日常語言提出方向、檢視產出、指出哪裡難懂或算錯，由它們寫出與測試 Python、CSS、HTML。**人類負責方向、審美、常識判斷與品質驗收；AI 負責把想法翻譯成可執行的軟件。**
* **Skill（技能包）與 Subagents（子代理）**：把龐大分析任務拆成專業劇組——抽數員（`extractor`）、法證偵探（`forensic`）、市場對標員（`market`）、多空辯手（`bull` / `bear`）、以及嚴格唯讀的「獨立審計官」（`auditor`）。
* **漸進披露（Progressive Disclosure）**：AI 一次能讀進腦袋的字數有限，系統平時只載入技能簡短介紹，真正分析某行業時才打開對應手冊檔案，省錢且減少雜訊。
* **API（應用程式介面）**：軟件之間的「點餐窗口」。只要把資料送往外部服務（例如阿里雲百煉的 `qwen3.5-ocr`），按用量付費就能取回結果。

### 1.3 資料抓取與解析世界：OCR vs. XBRL

* **OCR（光學字元辨識）**：中港股財報多是排版複雜、跨頁表格密密麻麻的 PDF（甚至掃描件）。直接複製貼上會把欄位弄錯亂，因此須透過 OCR「看圖識字」重建表格結構。
* **XBRL（可延伸商業報告語言）**：美國證監會（SEC）的 `EDGAR` 資料庫高度數位化，提交 10-K（年報）、10-Q（季報）時附帶機器可直接精準讀取的結構化標籤帳本（XBRL），**因此美股完全不需要昂貴且容易讀錯字的 OCR**。

### 1.4 軟件工程與量化驗證世界：杜絕「AI 裝懂」的四道護欄

* **確定性腳本（Deterministic Python Scripts）**：AI 擅長寫白話解說與讀附註，但容易在心算四則運算時出錯。把所有合計、比率、單季倒推、TTM 滾動指標與會計恆等式（例如 `資產 = 負債 + 權益`）交給 Python 計算，一算不平立即亮紅燈停機。
* **脫敏盲評（Chicago Booth Blind Grading）**：消除 AI 的「名牌偏見」——先把公司名稱、股票代碼與新聞敘事遮蓋掉，只餵純數字評分，解盲後再對照差異。
* **點對點回測（Point-in-Time Backtesting）**：嚴防**前視偏差**（拿未來才知道的數據或重述財報作弊）與**倖存者偏差**（只測今天仍存活的贏家）。
* **Hybrid Storage（混合儲存）與雙軌輸出**：程式碼與純文字立場檔（`stance.md`）放 GitHub，體積較大的 PDF／HTML／報告歸檔 Google Drive；同步輸出精排 PDF（人眼閱讀封存）與純淨 Markdown `.md`（匯入 Google Gemini Notebook 作跨公司對話追問）。

---

## 第二章：前因與起末——一個月從「一篇網文」走到「雙倉庫系統」

整個項目歷時整整一個月（2026 年 11 月 29 日至 12 月 29 日），歷經六個清晰的演進段落：

### 階段零：起點、60 頁深度研究與 `cheungstock` 原型建立（2026-11-29）
* 在網上讀到針對內地 A 股設計的「張氏股票分析框架」，認同其「預設報表存疑、逼報表說真話」的思路。
* 先利用 **Gemini Deep Research** 完成長達 **60 頁** 的深度研究《張氏財報框架與Skill設計.pdf》（已歸檔為倉庫內 `docs/research-report.md`），對外經濟貿易大學張新民教授原著「八看」體系做完整解構，並逐行法證核驗海康威視（`002415`）2026Q1／2026H1 財報。
* 同日以 OpenCode V2 規格建立初代倉庫 `cheungstock`（#1–#14）：完成核心技能抽出、修復 Subagent Frontmatter 與 YAML 縮排錯誤、打造 HKEXnews 自動下載技能 `fetch-financial-reports`（實測滙豐 `00005`），並將 PDF 解析鏈從「MinerU 優先」反轉為「**Mistral OCR 優先＋MinerU 失敗重試＋Flash 小檔**」。

### 階段一（v0 → v1）：通俗化寫作革命（2026-12-19 至 20）
* 早期輸出（雲端與倉庫留有對照見證 `00992_2026H1_zhang_report_v0_legacy.pdf`）可讀性偏低，充斥難懂簡寫，缺乏財務背景的讀者無法真正看懂公司。
* 隨即同步**通俗版寫作規範 v2（含重大事件章必備）**（commit `7e53a3e`）與報告樣式標準 v1.1（commit `094591f`）：
  * 首頁增設「一頁看懂＋一句話結論＋6 個白話 KPI＋5～7 個關鍵詞速查」；
  * 每章開頭加入「本章一句話」導航，每張圖表下方強制加寫「**這張圖告訴你什麼**」；
  * 將枯燥的原始指標、恆等式核驗日誌與頁碼索引全數收進文末可折疊附錄；
  * 以 `migrate_legacy.py` 支援舊報告換皮遷移，並完成聯想集團（`00992`）首跑定稿。

### 階段二（v2）：吸收 *Company Valuation Under IFRS 2e.*（`CVUFR 2e`）與港股多行業重構（2026-12-19 起）
* 在 commit `05e89c4` 正式導入 **`CVUFR 2e`（*Company Valuation Under IFRS*, 2nd Edition, Nick Antill & Kenneth Lee）** 之法證透鏡：落地 P0+P1 核心視角與 P2 觸發式選配（`A13` 收入五警號與準備三路、`A14` 高股權稀釋調整如聯想 `22.6%`、`A15` 長壽命固定資產公用事業 fade／現行成本）。
* 實戰期間陸續落地：銀行業徹底重構、保險業 `8B`（產險／純壽險）、綜合金融雙透鏡（保險＋銀行）、非銀消費金融、HKFRS 16 零售租後現金流、航空聯營穿透、電訊信託（SSU／AFF vs. Strict FCF）、高速公路 IFRIC 12 與 A+H 跨準則校準，以及修復港股 **WVR 同股不同權總市值誤差**（小米 `01810` 合併 A+B 股）。

### 階段三（Antigravity 原生移植、`Qwen3.5-OCR` 切換與防卡死硬化，2026-12-20 至 21）
* 從 `cheungstock@271e0ff` 移植為獨立倉庫 **`f43d/agy-zhangstock`**（#19–#27）：
  * 原生適配 Google Antigravity（`.agents/` 結構）、macOS 環境與 D4 核數腳本 `check_numbers.py`；
  * 聯想 `00992` 全量回歸測試與 D4 審計通過（`816b112`）；
  * 導入阿里雲百煉 **`ocr_qwen.py`（`qwen3.5-ocr`）** 成為第一順位 OCR 引擎（`409c212`），據開發者實測紀錄**節省了近九成的 API 費用**；
  * 在 `build_report.py` 加入表格欄位精準對齊與**自動匯出 NotebookLM `.md`**（`36e8ebd`、`8fb7a96`）；
  * 根除 PDFium `SIGSEGV` 崩潰，加入 `slice_ocr.py` 大檔切片與防卡死護欄（`c03dbc8`）；
  * 解耦個人券商／Notebook 綁定以支援雲端 Remote Agents（`31764b4`），並強化門禁與單元測試 `tests/test_pipeline.py`（`a647e3b`）。

### 階段四（美股分叉誕生 `f43d/agy-usstock`＋徹底棄用 OpenBB，2026-12-23 至 24）
* 參考 `OpenBB`、`edgartools`、`TradingAgents`、`vals-ai/finance-agent` 及芝加哥大學布斯商學院論文後，判定張氏框架不適合直接套用於美股，決定隔離新建 **`f43d/agy-usstock`（commit `402582f`）**。
* 在 `AAPL`（FY2026）首跑中獲得 `diff_usd = 0.0`、成功抓出無形資產倍增、表外租賃與 IEEPA 關稅退稅，但也暴露 **3 個關鍵現實問題**：① FRED `DGS10` 超時靜默回落到 `4.25%`（真實為 `5.02%`，令 WACC 失準 `+77 bps`）；② `edgartools 6.7.0` 破壞性變更截斷附註；③ 缺乏盲評、多空辯論與自動化同行百分位。
* **最終評估決定徹底跳過 OpenBB**（因免費版無額外數據增益、FMP/Massive 須付費月費，且 OpenBB Inc. 於 2026 年 8 月宣布逐步結束運作並將 `openbb 5.0.0` 移交非營利機構 `OpenBQ`、精簡掉 16 個擴充），改為推出 **`$0 Upgrade Pack`**。

### 階段五（`$0 Upgrade Pack` 雙向反哺與 15 隻港股＋3 隻美股實戰驗證，2026-12-23 至 29）
* 先透過 Gemini for Mac 為 `agy-usstock` 裝上 **`$0 Upgrade Pack`**（修復 `edgartools 6.7.0`、Yahoo `^TNX` 10Y 美債備援、同行百分位、Chicago Booth 盲評、`TradingAgents` 多空辯論）。
* 隨即將其中通用於港股／A 股的 3 項高價值升級**反向移植回 `agy-zhangstock`**（同行估值百分位＋`^TNX` 港股息率利差、盲評腳本流程、兩輪多空對抗辯論＋風險經理裁決），加上 A4 頁尾生成日期與 Google Drive Hybrid Storage 全面運作。
* 截至 **2026-12-29**，已累計產出 **15 隻橫跨 9 大行業板塊的港股深度報告**（涵蓋 `00005`、`00293`、`00900`、`00939`、`00992`、`00995`、`01373`、`01398`、`01810`、`02318`、`02328`、`02628`、`03618`、`03988`、`06823`）以及 **3 隻美股報告**（`AAPL`、`ORCL`、`BLZE`），其中 `vals-ai/finance-agent` 基準測試套件則理性延後記錄於 `docs/HANDOFF.md`。

---

## 第三章：完整 Git 提交歷史（`f43d/agy-zhangstock` 共 27 筆 Commits）

> *註：`#1–#18` 為自 `cheungstock@271e0ff` 保留移植的原始開發歷史；`#19–#27` 為 `agy-zhangstock` 獨立演進提交。其後的 `$0 Upgrade Pack` 移植與 2026-12-25 至 29 的多隻港股報告運行記錄將於後續 commit 中補齊。*

| # | 日期（UTC / +0800） | Hash | Commit Message | 對應演進階段 |
|---:|---|---|---|---|
| 1 | 2026-11-29 02:25 +0000 | `5c387fa` | `chore: repo skeleton + archived research report` | 階段零：建立骨架與歸檔 60 頁研究報告 |
| 2 | 2026-11-29 02:26 +0000 | `1287677` | `feat: skill core files extracted from research report §5.2–5.4` | 階段零：抽出核心技能與驗證腳本 |
| 3 | 2026-11-29 02:27 +0000 | `8415b15` | `feat: five subagents + project config with machine-verified model IDs` | 階段零：五子代理定義與本機核實模型 ID |
| 4 | 2026-11-29 02:28 +0000 | `a5f25f2` | `docs: environment adaptations recorded (MinerU CLI, models, uvx reversal, install-path policy)` | 階段零：環境適配紀錄 |
| 5 | 2026-11-29 02:29 +0000 | `d30c7c2` | `test: smoke tests for verify_financials (pass + fail-exit-2)` | 階段零：恆等式閘門正反煙霧測試 |
| 6 | 2026-11-29 02:29 +0000 | `62263c1` | `feat: install.sh for global skill + agent registration` | 階段零：全域安裝腳本 |
| 7 | 2026-11-29 02:29 +0000 | `0485ede` | `docs: README with install paths and model bindings` | 階段零：首版 README |
| 8 | 2026-11-29 02:32 +0000 | `9960628` | `fix: agent frontmatter closing delimiter misplaced after body — root cause of 'agent file skipped (markdown)'` | 階段零除錯：修正子代理 Frontmatter 結尾符 |
| 9 | 2026-11-29 02:35 +0000 | `938c831` | `fix: SKILL.md metadata sub-keys indentation (auditor finding — YAML parsed metadata as null)` | 階段零除錯：修正 YAML 縮排 |
| 10 | 2026-11-29 02:40 +0000 | `5e691a2` | `fix: restore MinerU adaptations lost in Task-9 re-extraction; install.sh path-rewrite covers extractor; clean pycache residue` | 階段零除錯：還原 MinerU 適配與清理殘留 |
| 11 | 2026-11-29 03:27 +0000 | `8aec91f` | `feat: fetch-financial-reports skill — HKEXnews downloader with dedup + auto-scaffold (HSBC live-tested)` | 階段零：HKEXnews 自動下載技能（滙豐實測） |
| 12 | 2026-11-29 04:35 +0000 | `d82c478` | `feat: three-tier PDF parsing chain — MinerU precision/flash + Mistral OCR fallback (ocr_mistral.py, credential policy)` | 階段零：三層 PDF 解析鏈（初版 MinerU 優先） |
| 13 | 2026-11-29 04:56 +0000 | `db878a0` | `feat: invert parsing chain — Mistral OCR first-choice (whole-doc, page marks), MinerU precision auto-retry on identity FAIL, flash small-file` | 階段零：反轉解析鏈為 Mistral OCR 優先 |
| 14 | 2026-11-29 05:17 +0000 | `1ef7d19` | `docs: session log 2026-11-29 — Mistral-first chain, credential activation, HKEXnews API findings, sync discipline` | 階段零：當日會話日誌歸檔 |
| 15 | 2026-12-19 02:37 +0000 | `7e53a3e` | `feat(zhang): 同步通俗版寫作規範 v2（含重大事件章必備）` | 階段一：白話可讀性規範 v2＋第 8 章重大事件 |
| 16 | 2026-12-19 03:27 +0000 | `05e89c4` | `feat(zhang): 框架 P0+P1 法證透鏡 + P2 觸發式選配（CVUFR 2e 吸收，同步 stock-lab）` | 階段二：吸收 *Company Valuation Under IFRS 2e.* |
| 17 | 2026-12-20 08:34 +0000 | `094591f` | `feat(zhang): 報告樣式標準 v1.1＋統一渲染管線；聯想 00992 首跑分析` | 階段一：樣式標準 v1.1＋聯想首跑 |
| 18 | 2026-12-20 08:36 +0000 | `271e0ff` | `feat(zhang): 補入 migrate_legacy.py（舊報告換皮遷移，與 stock-lab 同步）` | 階段一：舊版報告換皮遷移工具 |
| 19 | 2026-12-20 20:14 +0800 | `f73e66d` | `feat(port): Phase 2-3 Antigravity native scaffold, D4 check_numbers.py, and macOS adaptation` | 階段三：移植原生 Antigravity＋D4 核數腳本 |
| 20 | 2026-12-20 20:37 +0800 | `816b112` | `feat(regression): Phase 4-5 00992 full regression, D4 audit PASS, and Phase 5 handoff docs` | 階段三：聯想全回歸測試與 D4 審計通過 |
| 21 | 2026-12-20 20:55 +0800 | `7b3bd0c` | `fix(scripts): inline Mistral OCR tables, auto-mkdir reports/, sync compute_report_metrics.py` | 階段三：內聯 OCR 表格與指標運算同步 |
| 22 | 2026-12-20 22:07 +0800 | `409c212` | `feat(ocr): add Aliyun qwen3.5-ocr primary script (ocr_qwen.py) and update D7 chain` | 階段三：切換主力 OCR 至阿里雲 `qwen3.5-ocr` |
| 23 | 2026-12-20 22:35 +0800 | `36e8ebd` | `fix(render): column-level table alignment, th.num headers, bold/neg num handling in build_report.py` | 階段三：表格欄對齊、表頭與負數排版修復 |
| 24 | 2026-12-20 22:51 +0800 | `8fb7a96` | `feat(notebooklm): auto-export NotebookLM Markdown in build_report.py and wire default Phase 5 flow` | 階段三：自動匯出 NotebookLM `.md` |
| 25 | 2026-12-21 18:11 +0800 | `c03dbc8` | `fix(pipeline): eliminate PDFium SIGSEGV, add OCR slicing & anti-hang guardrails` | 階段三：消除 PDFium 崩潰、OCR 切片防卡死 |
| 26 | 2026-12-21 19:56 +0800 | `31764b4` | `feat(cloud): decouple personal broker/notebook bindings and add Antigravity Remote Agents setup` | 階段三：解耦個人綁定、支援雲端 Remote Agents |
| 27 | 2026-12-21 22:16 +0800 | `a647e3b` | `fix(review): resolve cloud code review findings, harden gates & add unit test suite` | 階段三：強化門禁與單元測試套件 |

---

## 第四章：什麼是「張氏股票分析架構」？原著哲學、公式與經典案例

### 4.1 思想源流：為何和華爾街「杜邦分析法」走不同的路？
「張氏財務分析框架」由對外經濟貿易大學前副校長 **張新民教授** 歷時三十餘年研究中國企業財報實踐創立，核心論著包括《從報表看企業——數字背後的秘密》（第 4／5 版）、《張新民教你讀財報》，以及與金瑛（2022）發表於《管理世界》的〈資產負債表重構：基於數字經濟時代企業行為的研究〉。

```text
【西方經典框架：杜邦分析法 (DuPont) / DCF】        【張氏財務分析框架】
  成熟監管與嚴厲集體訴訟環境                         中國 A 股歷史舞弊排雷實戰語境
          ↓                                                 ↓
    「預設報表真實」                                   「預設報表存疑」
  事後拆解 ROE 賺錢效率                           事前法證穿透、逼報表說真話
```

本系統貫徹**兩條核心閉環脈絡**：
1. **合併層面主脈絡**：`經營資產（底子） → 核心利潤（面子） → 經營現金淨流量（日子）`
2. **集團母子脈絡**：`母公司控制性投資資產 → 子公司核心利潤 → 子公司經營淨現金 → 向母公司派息`（防止子公司帳面盈利卻不派息上繳，造成母公司「分紅空心化」）

### 4.2 原著「八看」體系 vs. 坊間「五步簡化版」
坊間文章常將張氏體系濃縮為五步（看格局、看底子、看風險、看面子、看日子），容易遺漏原著最具殺傷力的四項武器。本專案特地補齊：
1. **母公司 vs. 合併報表對比**（識別總部是「經營主導型／走的概念」抑或「投資控股型／飛的概念」，防範空殼化與內部輸血）；
2. **附註明細強制鑽取**（廣義應收賬齡組合、存貨四大明細、受限資產、剔除「一年內到期非流動負債」內的無息預計負債）；
3. **2018 新準則雙口徑「核心利潤」與「核心利潤獲現率」**：
   * 新準則精準口徑（排除匯兌與存款利息雜訊）：`營業收入 − 營業成本 − 稅金及附加 − 銷售費用 − 管理費用 − 研發費用 − 利息費用`
   * 早期通用口徑：以上述項目扣減完整「財務費用」（系統並列兩套口徑對照）
   * **核心利潤獲現率** = `經營活動產生的現金流量淨額 ÷ (核心利潤 + 其他收益)`（全年健康基準通常為 **1.2–1.5 倍**，重資產企業要求更高）
4. **排雷探針、「七大造假手法」與「現金流肖像八型」**（結合唐朝《手把手教你讀財報》）：
   * 紅線：`存貸雙高／四高異常`、`商譽/總資產 > 10%`、`其他應收款/總資產 > 1%`、`在建工程/固定資產 > 50%` 且連年不轉固。
   * 七大造假檢核：提前確認收入、關聯交易虛增、費用資本化、資產減值洗澡、政府補貼依賴、投資收益掩蓋主業衰退、會計政策與估計變更。
   * 現金流肖像八型（經營／投資／籌資）：`+--` 奶牛型、`++-` 老母雞型、`+-+` 蠻牛型、`+++` 妖精型、`--+` 賭徒型、`-++` 騙吃騙喝型、`-+-` 混吃等死／坐吃山空型、`---` 大出血型。

### 4.3 A 股六大經典正反實戰案例庫
* **格力電器 vs. 美的集團（正面對照）**：格力負債率近 80% 但有息負債不足 5%（靠上下游議價力），但巨額現金沉澱理財被點評為多元化期「戰略困惑」；美的母公司極簡（「飛的概念」），2020 年營收（超格力 34 億元）與市值反超。
* **特變電工（非舞弊警示）**：同樣「存貸雙高」，但根源是分權化資金管理令總部調不動子公司資金，形成「過度融資與過度投資並存」。
* **康美藥業（600518）**：累計虛增貨幣資金 887 億元（單期涉 299 億元、收益率僅約 0.7%）；2015–2018 現金由 99 億飆至 362 億，OCF 卻由 `+18.6 億` 反轉至 `−23.6 億`。
* **康得新（002450）**：2015–2018 累計虛增利潤總額 119 億元；帳面 150 億現金卻違約 10 億短融（北京銀行 122.1 億實為零，被大股東佔用／存單質押）；存貨佔比驟降至 2.3%（同行 5%–12%）。
* **樂視網**：2015 研發資本化率高達 60%（相當於淨利 337%），高價版權拉長攤銷後於 2017 年集中減值巨虧 138.78 億元，且出現少數股東承擔虧損異象。
* **長安汽車／萬福生科**：固定資產與在建工程增速長期跑贏營收易引爆減值；萬福生科將費用藏匿於在建工程，甚至出現完工進度從 160% 倒退回 40% 的異常。

---

## 第五章：實戰試金石——海康威視（`002415`）五大法證盲區核驗與誠實文化

階段零拿網傳《海康威視（002415）張氏財報分析報告·2026H1》與官方正式 138 頁財報全文逐行核對，確立了專案的**誠實守界文化**（原研究開首明示 PDF 於第 5 章截斷、絕不臆測補造缺失內容）並抓出五大盲區：

1. **存貨明細盲區**：網傳以為未知構成；附註五（9）已披露存貨 204.72 億 → 294.88 億（`+44%`），原材料 +68.6%，但**產成品同步激增 +32.5% 至 174.55 億（佔 59.2%）**、平均周轉 191.9 天。
2. **遺漏母公司雙表**：合併報表看似重資產製造，但母公司僅佔總資產 51.8%、存貨僅 **0.67%**、固資 16.9%，卻掌握 **70.7% 現金**與 **52.2% 研發**，靠內部往來與委貸向備貨子公司輸血逾 260 億元。
3. **利潤結構與浮盈誤判**：原誤報主營佔 99.65%、補助與投資收益可忽略（原五維分 **93.55**）；實際含合營 PE 基金紙面浮盈 **6.22 億**、政府補助 **12.59 億**（含常態退稅 10.32 億＋專項 2.26 億）、舊口徑獲現率僅 **0.31x**；沿原權重下修 **11.00 分**至 **82.55 分**。
4. **指標口徑偏差**：誤將含 5.95 億匯兌損失的財務費用作分母得出利息保障倍數 `29.2x`（真實 EBIT ÷ 利息費用為 **`124.20x`**）；一年內到期非流負內含 1.67 億無息預計負債；真實廣義經營負債 88.84%、境外收入 36.44%。
5. **隱藏治理與籌碼**：超信用期 2 年以上應收升至 40.53 億、壞賬計提率由 12.97% 升至 15.05%；關聯電科財司日均存款 53.68 億隱含活期年化僅 **~0.10%**（借款利率 2.11%）；高毅鄰山 1 號減持 56%。

*(反面平反：新準則核心利潤實達 93.95 億、同比 +66.4%，毛利率逼近 50%，少數股東損益暴增 96.6%，證明底層主業強勁。)*

---

## 第六章：由 A 股走向港股與多行業——行業配置矩陣與 *IFRS 2e.* 補強

本專案禁止將製造業公式硬套其他行業。`references/industry-matrix.md` 搭配實戰演化已覆蓋以下核心配置：

| 行業大類 | 禁用／降權指標 | 專屬核心指標與紅線 | 實戰驗證標的（`agy-zhangstock`） |
| :--- | :--- | :--- | :--- |
| **通用製造與硬科技** | 忌僵化周轉紅線（須季節性校準） | 存貨四明細、母子雙表、雙口徑核心利潤、研發強度、`A13/A14` 稀釋調整、WVR A+B 股修正 | 聯想（`00992`）、小米（`01810`） |
| **銀行業（徹底重構）** | 禁存貨、毛利率、存貸雙高、傳統負債率、EV/EBITDA | NIM、不良率、逾期 90 天偏離度（`<100%`）、撥備覆蓋率與撥貸比、CET1/T1/總資本、AC 債券處置與 OCI 儲備 | 滙豐（`00005`）、建行（`00939`）、重農行（`03618`）、中行（`03988`）、工行（`01398`） |
| **保險業（`8B`）與綜合金融雙透鏡** | 禁存貨、毛利率、傳統負債率、EV/EBITDA | 壽險：NBV、EV、CSM、雙向敏感性壓測、FVTPL 槓桿；產險：COR、「報行合一」、IBNR、償付能力；綜合金融：`8B`＋銀行模組 2 | 中國平安（`02318`）、中國財險（`02328`）、中國人壽（`02628`） |
| **非銀消費金融** | 禁存貨、毛利率、EV/EBITDA | ECL 階段遷徙、180 日強制撇銷還原、已承諾 vs. 非承諾銀行額度、還原放款前 OCF、P/TBV | AEON信貸財務（`00900`） |
| **連鎖零售（HKFRS 16）** | 忌直看未扣租表觀 OCF | 還原「真實租後 FCF」與「經常性租後 FCF」、剔除租賃淨現金、SKU 精簡存貨撥備、關連短租上限 | 國際家居零售（`01373`） |
| **航空與重資產聯營** | 忌只看含非經常項表觀淨利 | 剔除視作出售紙面收益與燃油對沖滾落紀律、聯營公司穿透負債率、資本承擔（買機單） | 國泰航空（`00293`） |
| **電訊公用與信託（SSU）** | 降權存貨；慎用表觀折舊與 AFF | 折舊年限變更還原（參照 2026-11 中移動 00941 案）、AFF vs. 嚴格口徑 FCF、軟件資本化、商譽扣減有形淨資產、CROCI | 香港電訊－ＳＳ（`06823`） |
| **高速公路（A+H 校準）** | 降權存貨；須剔零毛利建造服務 | IFRIC 12 零毛利建造剔除、特許權直線法 vs. 車流量法攤銷、收費期限到期懸崖、改擴建 CapEx 壓力測試、A/H 準則差異調節 | 安徽皖通高速（`00995`） |
| **房地產與建築基建** | 房企棄用表觀資產負債率 | 房企三道紅線＋明股實債三維排查；建築「兩金」佔總資產 | *已寫入規則，待後續標的實測* |
| **白酒消費、醫藥、SaaS** | 忌用重資產周轉評價醫藥/軟體 | 白酒：合同負債＋應收款項融資；醫藥：研發資本化率（`>20%` 還原）；SaaS：遞延收入／ARR | *已寫入規則，待後續標的實測* |

---

## 第七章：決定性分叉——為何不硬套張氏框架、跳過 OpenBB，另建美股 `agy-usstock`？

### 7.1 四大結構性衝突：為何張氏架構不適合作為美股主框架
1. **無母子公司雙表對比**：US GAAP SEC 10-K/10-Q 通常只披露合併報表（無 `parent_balance_sheet` 常規結構）。
2. **會計與資本配置差異**：美股研發幾乎全數費用化；**SBC 推高經營現金流**會令張氏「核心利潤獲現率 ≥ 1.2x」失真；激進回購可致負帳面淨資產；10-Q 損益表本身已屬獨立單季。
3. **風險譜系完全不同**：中港抓存貸雙高、明股實債、關聯佔款；美股抓 **SBC 攤薄、GAAP vs. Non-GAAP 差距、連續併購滾雪球會計、NRR/CAC 單位經濟惡化、資本配置毀滅與高估值殺預期**。
4. **已有免費結構化 XBRL**：美股無須昂貴且偶發誤讀的三層 PDF OCR 管道，直接由 `edgartools` 讀取官方 XBRL 即可。

### 7.2 英文開源生態評估：最終選了誰？為何跳過 OpenBB、Dexter 與 FinRobot？

| 生態元件 | 決定 | 核心理由（含 2026 年最新實況） |
| :--- | :---: | :--- |
| **`dgunning/edgartools`** | **✅ 採用** | MIT 授權、免 API Key（只需電郵標頭），直取 SEC 1993 年起 10-K/10-Q/8-K/Form 4 XBRL 與原文附註，遠勝簡化版商業 API |
| **`OpenBB-finance/OpenBB`** | **❌ 跳過** | ① 免費層底層仍只是 `yfinance`＋`SEC`＋`FRED`，無額外數據增益；② 商業數據須另買付費 Key（FMP Starter 約 $19–$29/月、Premium $49–$69/月、Ultimate $99–$139/月；Massive／原 Polygon Starter $29/月起；Enterprise Workspace Lite $2,400+/年）；③ **2026 年 8 月 OpenBB Inc. 宣布逐步結束運作**並將 `openbb 5.0.0` 移交非營利機構 `OpenBQ`、移除 16 個供應商擴充，維護波動風險高 |
| **`virattt/dexter`** / **`FinRobot`** | **❌ 跳過** | 須綁定付費資料 Key 或依賴樹沉重，與既有 Antigravity 多代理架構重複 |
| **`TauricResearch/TradingAgents`** | **✅ 借鏡** | 移植多空研究員兩輪辯論（Bull vs. Bear）＋風險經理裁決架構至**雙倉庫** |
| **Chicago Booth LLM 論文** | **✅ 借鏡** | 移植脫敏盲評（去除公司名與敘事、純數字評估）至**雙倉庫** |
| **`vals-ai/finance-agent`** | **⏳ 延後** | 基準評測套裝暫記於 `docs/HANDOFF.md`，待審計滿 5–10 隻股票或準備 A/B 測試切換模型／OCR 時再實作 |

### 7.3 `AAPL` 首跑暴露的真實問題與「`$0 Upgrade Pack`」雙向反哺
美股 `agy-usstock` 在 `AAPL`（FY2026）首跑時驗證了 `diff_usd = 0.0`（FY2023–FY2026）、抓出 `$25.7B` 無形資產、`$17.7B` 表外變動租賃與 IEEPA 關稅退稅，但也誠實暴露三個 Bug 與盲點：① FRED `DGS10` 超時靜默回落到 `4.25%`（實際為 `5.02%`，致 WACC 誤差 `+77 bps`）；② `edgartools 6.7.0` API 變更截斷附註；③ 尚未啟用盲評、多空辯論與同行百分位。

由此誕生的 **`$0 Upgrade Pack`** 先在 `agy-usstock` 落地，隨後把 3 項跨市場通用模組**反哺移植回 `agy-zhangstock`**（同行估值與 `^TNX` 港股息率利差、盲評流程、兩輪 Bull/Bear 辯論＋風險經理裁決）——僅 `fetch_edgar.py` 修復屬美股專用。

---

## 第八章：雙工具端到端運作流程與真實目錄結構

### 8.1 `f43d/agy-zhangstock` 七步端到端管道
1. **環境盤點與混合儲存查快取**：掃描本地 Skills 與 MCP（未獲授權絕不自動安裝第三方技能），並讀取 Google Drive 上已存在之舊季財報與 `stance.md`。
2. **下載與 3 層 PDF OCR 解析鏈**：`fetch_reports.py` 自 HKEXnews 下載並去重 → 依序走 **`ocr_qwen.py`（阿里雲 `qwen3.5-ocr`，省近九成成本）→ `ocr_mistral.py` → `mineru`**（大檔自動由 `slice_ocr.py` 切片防 PDFium `SIGSEGV` 與卡死）。
3. **行業路由與市場行情補齊**：載入 `industry-matrix.md` 與 `fetch_market.py`（`yfinance`＋`^TNX` 美債無風險基準，必要時搭配本地券商 CLI 數據）。
4. **確定性 Python 計算與恆等式硬門禁**：`verify_financials.py` 統一單位、倒推單季、合成 TTM，並檢查資產負債平衡、現金鉤稽、現金流閉環與存貨明細合計（誤差容差 1 萬元，未通過退出碼 `2` 阻斷）。
5. **深度附註法證＋芝加哥布斯盲評＋兩輪多空對抗辯論**：穿透附註後先脫敏盲評打分，解盲核對差異，再經 Bull / Bear 兩輪辯論與風險經理裁決產出五級建議與下期失效觸發表。
6. **D4 三層補償獨立審計**：`check_numbers.py`（容差 `0.01`）＋嚴格唯讀 `zhang-auditor`（`edit/shell/subagent` 全面 deny）；未啟用跨廠模型時明示 **D4 同廠異模型降級聲明**。
7. **統一主題排版與雙軌輸出**：`build_report.py` 套用 `assets/theme.css`（禁雙 Y 軸、禁柱線混搭、禁雷達圖）匯出 HTML、A4 PDF（含頁尾生成日期與頁碼）與 **Gemini Notebook 專用 `.md`**，二進制檔歸檔 Google Drive。

### 8.2 `f43d/agy-zhangstock` 真實目錄骨架（截至 commit `a647e3b`）
```text
agy-zhangstock/
├── AGENTS.md / README.md / LICENSE / models.yaml
├── CHANGELOG.md                          # （本次整理補入）
├── .env.example                          # （本次整理補入）
├── CONTRIBUTING.md / SECURITY.md         # （本次整理補入）
├── scripts -> .agents/skills/zhang-financial-analysis/scripts
├── .agents/
│   ├── environment.json
│   ├── agents/                           # zhang-extractor / zhang-forensic / zhang-market / zhang-auditor
│   ├── rules/zhang-iron-rules.md
│   └── skills/
│       ├── fetch-financial-reports/      # HKEXnews 自動下載與去重技能
│       └── zhang-financial-analysis/
│           ├── SKILL.md
│           ├── assets/{echarts.min.js, theme.css}
│           ├── references/{industry-matrix.md, report-blueprint.md, style-standard.md}
│           └── scripts/{build_report.py, check_numbers.py, fetch_market.py, migrate_legacy.py,
│                        ocr_mistral.py, ocr_qwen.py, setup_cloud_env.sh, slice_ocr.py, verify_financials.py}
├── companies/<stock_code>_<name>/        # stance.md 入倉；reports/*.pdf 由 .gitignore 排除
├── docs/                                 # DESIGN*, ADAPTATIONS, PORTING*, SESSION-LOG, research-report,
│                                         # PROJECT_STORY, DECISIONS, HANDOFF, REFERENCES
├── output/                               # 範例輸出（00992 含 v0_legacy 對照與 style_compare 圖）
└── tests/                                # README.md, sample_raw_extracted.json, test_pipeline.py
```

---

## 第九章：統一視覺與排版規範實錄（`theme.css` v1.1／`zhang-theme.css` v1.0）

> *版本命名小備註：倉庫樣式說明文件 `style-standard.md` 與 commit `094591f` 稱為 **樣式標準 v1.1（`assets/theme.css`）**，而內嵌於產出 HTML `<style>` 註解中的標頭仍保留 `zhang-theme.css (v1.0)`。開源整理時可在下次排版微調中統一版號文字。*

* **核心原則**：低彩度機構研報風、高資訊密度、可列印（唯一允許之大色塊為評級徽章 `.rating`）；**嚴禁雙 Y 軸、柱線混搭圖與雷達圖**。
* **主要設計令牌**：`--ink: #111827`、`--ink-2: #1F2937`、`--muted: #6B7280`、`--brand: #174EA6`（藍 800 眉標）、`--accent: #1A73E8`（藍 600 主色）、`--pos: #1E8E3E`、`--warn: #B45309`、`--neg: #D93025`、`--cyan: #12B5CB`、`--orange: #FA903E`、`--tint: #F7F9FC`、`--tint-warn: #FDF8F1`。
* **A4 字階與行高**：H1 `17pt`、H2 `12.5pt`、眉標 `8pt`、H3 `10.5pt`、正文 `9.4pt`（行高 `1.55`）、表格 `8.2pt`（行高 `1.4`）、KPI 值 `15pt`；全局啟用 `tabular-nums` 等寬數字對齊。
* **字體優先序**：`'Noto Sans CJK TC','Noto Sans TC','PingFang TC','Microsoft JhengHei',sans-serif`＋等寬 `'DejaVu Sans Mono', ui-monospace, monospace`。
* **頁尾時間戳與頁碼**：`@page { size: A4; margin: 13mm 11mm 15mm 11mm; }`，`@bottom-left` 印出「報告名稱 · 報告生成日期：YYYY-MM-DD」，`@bottom-right` 印出「第 X / Y 頁」。

---

## 第十章：真實踩坑紀錄與八大工程取捨——得着與犧牲

### 10.1 真實踩坑一：省近九成 OCR 成本背後的 3 宗真實誤讀（滙豐 `00005`）
切換為中國內地 `qwen3.5-ocr` 後成本大減近九成，但滙豐控股（`00005.HK`）2026Q3 報告仍靠恆等式門禁與原文對帳攔截到 **3 宗真實 OCR 數字誤讀**：
1. 2025 年報 p.264 普通股歸母淨利：誤讀 `23,102` → 原文實為 **`21,102`**
2. 2025 年報 p.266 2024 交易用途資產：誤讀 → 原文實為 **`314,842`**
3. 2026 中期報告 p.88 2025H1 現金流除稅前利潤：誤讀 `18,810` → 原文實為 **`15,810`**

*教訓：「**低價 OCR ＋ 確定性會計恆等式硬門禁 ＋ 原文複核**」遠比「盲信高價 OCR」更安全划算。*

### 10.2 真實踩坑二：PDFium `SIGSEGV` 與超大財報卡死（commit `c03dbc8`）
銀行與保險財報動輒 120–300 頁，早期解析遭遇 PDFium `SIGSEGV` 崩潰與 OCR API 逾時掛起，後來透過 `slice_ocr.py` 切片分批送件與超時防護徹底解決。

### 10.3 八大核心取捨總覽表

| 決策 | 為何這樣做 | 核心得着 | 主要犧牲與風險 | 開源改進方向 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 白話新手向＋多圖表** | 初版塞滿簡寫無人讀懂 | 零基礎讀者讀得完、理解快 | 篇幅拉長至 10–18 頁、Token 與排版耗時較長 | 未來可加「詳解／精簡」開關 |
| **2. 多行業徹底重構＋`CVUFR 2e`** | 製造模板套銀行／零售會錯判 | 覆蓋 9 大業態，零套錯指標 | 規則庫龐大、維護門檻較高 | 拆為可插拔行業規則模組 |
| **3. 確定性 Python＋盲評＋辯論** | 堵死 AI 心算與名牌偏見 | 數字可溯源、正反攻防明確 | 執行輪數與時間拉長 | 維持門禁，辯論輪數可配置 |
| **4. 雙倉庫隔離（中港 vs. 美股）** | 美股無母子表、有 SBC 與 XBRL | 兩邊純淨極簡、互不污染 | 須維護兩套 repo 的共用樣式與審計 | 未來可抽離共用主題套裝 |
| **5. 跳過 OpenBB 與付費數據 API** | 免費版無增量、OpenBQ 治理變動 | 零月費、依賴極輕、保留完整附註 | 缺乏統一付費共識預期與選擇權 API | 大規模選股時才考慮接 FMP |
| **6. 主力 OCR 轉用 `qwen3.5-ocr`** | 百頁財報長期追蹤成本高 | 費用節省近九成、保留三層備援 | 海外帳號門檻與跨境合規顧慮；偶有誤讀 | 保留環境變數切換 Provider |
| **7. Hybrid Storage（GitHub＋Drive）** | 跨季免重複下載重算、不撐爆 Git | 省時省錢、可長期追蹤 `stance.md` | 遇會計重述須手動重刷；新手需設雲端 | 開源預設純本機儲存 |
| **8. 雙軌輸出＋D4 降級透明聲明** | 兼顧人讀封存、AI 追問與單模型環境 | 一份運算雙重用途；無異廠 Key 亦誠實可用 | 須維護雙渲染；同廠審計抗集體盲點略弱 | 開放異廠審計模型插槽 |

---

## 第十一章：實戰驗證樣本總覽（15 隻港股＋3 隻美股）

### 11.1 `f43d/agy-zhangstock` — 15 隻港股實戰報告（截至 2026-12-29）

| # | 代碼與名稱 | 報告期 | 報告日期（收市基準） | 啟用配置／主要亮點 | 盲評 → 最終分與建議 | 恆等式與審計 |
|---:|---|---|---|---|---|---|
| 1 | `00992.HK` 聯想集團 | `2026H1` | 2026-12-20（12-18） | 通用製造＋`A13`＋`A14`（22.6% 稀釋）；留存 `v0_legacy` | `63/100` 持有觀察（基線版） | 13/13 PASS；D4 降級 |
| 2 | `01810.HK` 小米集團－Ｗ | `2026Q3` | 2026-12-23（12-22） | 通用硬科技；修正 **WVR A+B 股 257.41 億股**總市值 | `70/100` 持有觀察 | 18/18 PASS；D4 降級 |
| 3 | `00005.HK` 滙豐控股 | `2026Q3` | 2026-12-23（12-23） | 銀行重構＋模組 7＋`8A/8D/8E/8F`（含交行改制） | `80 → 80` 持有觀察 | 11 期全 PASS；**OCR 3 處勘誤** |
| 4 | `02318.HK` 中國平安 | `2026H1` | 2026-12-24（12-23） | 綜合金融 **`8B`（保險）＋模組 2（銀行）雙透鏡** | `77 → 77` 買入 | 4 期 PASS；兩輪辯論 |
| 5 | `02328.HK` 中國財險 | `2026H1` | 2026-12-24（12-23） | 產險 `8B`（COR 94.0%、報行合一） | `84 → 84` 買入 | 4 期 PASS；兩輪辯論 |
| 6 | `02628.HK` 中國人壽 | `2026H1` | 2026-12-24（12-23） | 純壽險 `8B`（NBV、EV、CSM、雙向敏感性） | `70 → 70` 持有觀察 | 4 期 PASS；兩輪辯論 |
| 7 | `00900.HK` AEON信貸財務 | `2027H1` | 2026-12-25（12-24） | 非銀消費金融（ECL、180日強制撇銷、未動用額度歸零） | `63 → 68` 持有觀察 | 13/13 PASS；兩輪辯論 |
| 8 | `01373.HK` 國際家居零售 | `2026FY` | 2026-12-25（12-24） | 連鎖零售（**HKFRS 16 租後 FCF** 與淨現金墊） | `72 → 64` 持有觀察 | 13/13 PASS；兩輪辯論 |
| 9 | `00293.HK` 國泰航空 | `2026H1` | 2026-12-25（12-24） | 航空重資產（剔除視作出售、國航聯營穿透、對沖滾落） | `~71 → 74` 持有觀察 | 10/10 PASS；兩輪辯論 |
| 10 | `00939.HK` 中國建設銀行 | `2026Q3` | 2026-12-26（12-24） | 銀行重構（母行 vs. 子公司分化、AC 債券表外浮盈） | `71 → 73` 持有觀察 | 10/10 PASS；D4 降級 |
| 11 | `06823.HK` 香港電訊－ＳＳ | `2026H1` | 2026-12-26（12-24） | 電訊信託（SSU、AFF vs. Strict FCF、軟件資本化、CROCI） | `64 → 61` 持有觀察 | 12/12 PASS；D4 降級 |
| 12 | `00995.HK` 安徽皖通高速公路 | `2026Q3` | 2026-12-27（12-24） | 高速公路 A+H（IFRIC 12 零毛利剔除、到期懸崖） | `75 → 76` 持有觀察 | 16/16 PASS；D4 降級 |
| 13 | `03618.HK` 重慶農村商業銀行 | `2026Q3` | 2026-12-28（12-28） | 農商行（縣域存款護城河、關注遷徙率、OCI 利率敏感度） | `67 → 70` 持有觀察 | 9 期 11/11 PASS；D4 降級 |
| 14 | `03988.HK` 中國銀行 | `2026Q3` | 2026-12-28（12-28） | 國有大行（境外 27.2% 利潤、1,650 億定增、存款缺口） | `68 → 70` 持有觀察 | 10/10 PASS；兩輪辯論 |
| 15 | `01398.HK` 中國工商銀行 | `2026Q3` | 2026-12-29（12-29） | 國有大行（57.82 萬億資產、千億定增、AC 債券兌現） | `61 → 69` 持有觀察 | 10/10 PASS；D4 降級 |

### 11.2 `f43d/agy-usstock` — 3 隻美股實戰報告（對照紀錄）

| 代碼與名稱 | 報告期 | 報告日期（收市基準） | 盲評 → 最終分與建議 | 關鍵實戰亮點 |
|---|---|---|---|---|
| `AAPL` 蘋果公司 | `2026全年` | 2026-12-23（12-22） | `88/100` 持有觀察（升級前基線） | Piotroski 9/9、Beneish -2.53、ROIC 88.41% vs. WACC 9.52%、Reverse DCF 28.63%；暴露 FRED timeout 與 `edgartools 6.7.0` Bug 並催生 `$0 Upgrade Pack` |
| `ORCL` 甲骨文公司 | `2026全年` | 2026-12-24（12-23） | `58 → 64` 持有觀察 | Piotroski 5/9、Beneish -2.609、淨負債/EBITDA 4.53x、6,380 億 RPO、FCF−SBC -$285 億 |
| `BLZE` Backblaze, Inc. | `2025全年` | 2026-12-27（12-24） | `54 → 58` 持有觀察 | Piotroski 6/9、Beneish -2.96、Sloan -27.28%、SBC 佔 OCF 112.28%、FCF−SBC -$7.59M |

---

## 第十二章：開源上線前檢核清單與清洗後參考源頭指引

* **安全清理**：詳見 `SECURITY.md`——切勿提交 `.env`、API Key、OAuth JSON、券商憑證、原始帳單 PDF／CSV、`companies/*/reports/*.pdf`、`workspace/` 與本機未追蹤測試檔（如 `whatsapp_gif.mp4`）。
* **版權界線**：僅開源自行編寫之程式碼、主題與提示詞規則；切勿上傳《張氏財報框架與Skill設計.pdf》60 頁原始 PDF（已精簡歸檔 `docs/research-report.md`，且該 PDF 內含損毀程式碼片段與非官方網站引文）或受版權保護之書籍原文。
* **投資免責聲明**：每份輸出報告與 README 均須標註「**教育性研究・非投資建議，財務數據與 AI 解說可能存在誤差，請務必對照官方公告核實**」。
* **清洗後權威參考清單**：請參閱獨立檔案 [`docs/REFERENCES.md`](./REFERENCES.md)。

---

## 附錄：尚待補齊的最後欄位

| 項目 | 狀態／說明 |
| :--- | :--- |
| **兩條原始 Gemini 啟動連結個別標題** | `https://share.gemini.google/owigDraK6D0N`、`https://share.gemini.google/IrMMwL6jjM4V`（`[待補：確認哪一條對應 60 頁研究報告]`） |
| **Mistral OCR vs. 阿里雲 `qwen3.5-ocr` 帳單實測數字** | `[待補：測試頁數、單價與總費用對比；開發者紀錄顯示節省近九成；請勿上傳原始帳單 PDF/CSV]` |
| **`theme.css` v1.1 與內嵌註解 `zhang-theme.css (v1.0)` 標號統一** | 待下次調整樣式時順手對齊 |
