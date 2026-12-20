# agy-zhangstock 移植說明（OpenCode → Antigravity）

本文件記錄將 `f43d/cheungstock@271e0ff`（OpenCode V2 套件）移植為 Google Antigravity 原生套件 `f43d/agy-zhangstock` 的架構映射、模型路由、macOS 平台適配、實測證據與已知限制。

---

## 1. OpenCode → Antigravity 映射表

| OpenCode 原形態（凍結於 `271e0ff`） | Antigravity 原生形態 | 設計說明 |
|---|---|---|
| `.opencode/skills/zhang-financial-analysis/SKILL.md`（鐵律與觸發） | `.agents/rules/zhang-iron-rules.md`（`trigger: always_on`）＋ `AGENTS.md` | 常駐規則確保「用張氏框架分析 XXX」一句話立即啟動全流程，無需再問參數與路徑。 |
| `.opencode/skills/zhang-financial-analysis/SKILL.md`（Phase 0–5 SOP） | `.agents/skills/zhang-financial-analysis/SKILL.md` | Antigravity 已棄用舊 `.agents/workflows/*.md`，改以 Skill 同時提供 `/zhang-financial-analysis` slash 指令與自然語意觸發。 |
| `.opencode/skills/fetch-financial-reports/` | `.agents/skills/fetch-financial-reports/` | `fetch_reports.py` 原樣照搬，僅更新 `SKILL.md` 腳本路徑。 |
| `.opencode/agents/zhang-extractor.md` | `.agents/agents/zhang-extractor.md`（`model: flash`） | 財報 OCR＋三表結構化＋`verify_financials.py` 恆等式門禁。 |
| `.opencode/agents/zhang-forensic.md` | `.agents/agents/zhang-forensic.md`（`model: inherit`） | 資產重構、母子公司對比、附註深挖與行業排雷。 |
| `.opencode/agents/zhang-market.md` | `.agents/agents/zhang-market.md`（`model: flash`） | 優先 `$FUTU_PROXY_URL`（維持 PVE `agent-lxc` 單點 OAuth）→ `~/.futu/bin/futu` → `search_web` 降級。 |
| `.opencode/agents/zhang-auditor.md` | `.agents/agents/zhang-auditor.md`（`model: flash`，`tools: [read_file, send_message]`） | 嚴格唯讀、全新隔離 context、同廠異變體，搭配 `scripts/check_numbers.py` 構成 D4 三層補償。 |
| `.opencode/agents/zhang-visualizer.md` | **已廢除（D8）** | HTML/CSS 排版由 `assets/theme.css`＋`scripts/build_report.py` 統一接管；撰寫 `report_v1.md` 與 `charts_v1.json` 併入主編 Skill SOP。 |
| `.opencode/skills/zhang-financial-analysis/scripts/` | `.agents/skills/zhang-financial-analysis/scripts/` ＋ 根目錄符號連結 `scripts/` | 單一真相；同時支援 `python3 scripts/build_report.py` 與完整 `.agents/...` 路徑。新增 `scripts/check_numbers.py`。 |
| `opencode.jsonc` 模型配置 | `models.yaml` | 記錄主編與 4 個子代理模型檔位及 D4 降級狀態。 |

---

## 2. 確定性資產搬遷核對

所有核心確定性資產由 `cheungstock@271e0ff` 原樣照搬（先以 `diff -q` 逐字元驗證 10/10 一致）：
- **完全未改動**：`verify_financials.py`、`ocr_mistral.py`、`assets/theme.css`、`assets/echarts.min.js`、`references/report-blueprint.md`、`references/industry-matrix.md`、`fetch_reports.py`。
- **僅做允許的平台／D4 增補**：
  - `build_report.py`、`migrate_legacy.py`：僅修改 Chromium 路徑解析與 Linux 專屬 `LD_LIBRARY_PATH`，不更動任何排版、圖表或 HTML 生成邏輯。
  - `references/style-standard.md`：僅在 §7 驗收清單補入 D4 審計降級聲明，未動任何設計令牌與元件規範。
  - 新增 `scripts/check_numbers.py`：D4 第一層確定性數值閘門（零第三方依賴）。

---

## 3. 模型路由表（見 `models.yaml`）

Antigravity 的自訂子代理（`.agents/agents/*.md`）與 `invoke_subagent` 僅接受檔位枚舉（`inherit` / `pro` / `flash` / `flash_lite`），不接受精確模型 ID：

| 角色 | 檔案 | 模型檔位 | 對應模型 | 權限特性 |
|---|---|---|---|---|
| 主編（Main） | 使用者於 App 模型選擇器指定 | `pro`（建議 High） | Gemini Neon | 完整工作區權限 |
| `zhang-forensic` | `.agents/agents/zhang-forensic.md` | `inherit` | Gemini Neon | 讀寫 `workspace/`，無 shell |
| `zhang-extractor` | `.agents/agents/zhang-extractor.md` | `flash` | Gemini Helium | 讀寫＋shell（OCR 與驗算） |
| `zhang-market` | `.agents/agents/zhang-market.md` | `flash` | Gemini Helium | 讀寫＋shell＋`search_web` |
| `zhang-auditor` | `.agents/agents/zhang-auditor.md` | `flash` | Gemini Helium | **嚴格唯讀**（僅 `read_file`、`send_message`）＋全新 context |

---

## 4. macOS（Apple Silicon）平台適配與安裝步驟

### 4.1 跨平台 Chromium 解析（同時相容 macOS 與 Linux）

`build_report.py` 與 `migrate_legacy.py` 改由 `resolve_chromium()` 按順序解析：
1. `$CHROME_BIN`
2. Playwright 快取（`~/Library/Caches/ms-playwright/`、`~/.cache/ms-playwright/`，以 glob 匹配不硬編版本號）
3. macOS 系統瀏覽器（`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`、`/Applications/Chromium.app/...`）
4. Linux 原路徑與 `PATH` 中的 `google-chrome` / `chromium`

- 非 `headless-shell` 執行檔自動補 `--headless`。
- `LD_LIBRARY_PATH` 僅於 `sys.platform.startswith("linux")` 時生效。

### 4.2 中文字體安裝（`Noto Sans CJK TC`）

```bash
mkdir -p ~/Library/Fonts
BASE="https://cdn.jsdelivr.net/gh/notofonts/noto-cjk@main/Sans/OTF/TraditionalChinese"
curl -fsSL "$BASE/NotoSansCJKtc-Regular.otf" -o ~/Library/Fonts/NotoSansCJKtc-Regular.otf
curl -fsSL "$BASE/NotoSansCJKtc-Bold.otf" -o ~/Library/Fonts/NotoSansCJKtc-Bold.otf
atsutil fonts -list | grep -i "Noto Sans CJK TC"
```

### 4.3 Python 依賴（透過 `uv` 免污染系統 Python）

- 核心確定性腳本（`verify_financials.py`、`build_report.py`、`check_numbers.py`、`ocr_mistral.py`、`fetch_reports.py`）僅需 Python 標準庫。
- PDF 分卷與轉圖驗收統一使用：
  ```bash
  uv run --python 3.12 --with pypdf --with pypdfium2 --with pillow python3 <script>
  ```
- **macOS 企業網路 TLS 憑證備註**：本機系統 `python3`（OpenSSL）預設不讀取 macOS 系統鑰匙圈根憑證；若遇 `CERTIFICATE_VERIFY_FAILED`，無須停用 TLS 驗證，改用 `uv run --python 3.12 --with truststore` 注入系統鑰匙圈即可（不更動原腳本）：
  ```bash
  uv run --python 3.12 --with truststore python3 -c \
    'import truststore, runpy, sys; truststore.inject_into_ssl(); sys.argv=[".agents/skills/fetch-financial-reports/scripts/fetch_reports.py","--code","00992","--lab-root","."]; runpy.run_path(sys.argv[0], run_name="__main__")'
  ```

### 4.4 OCR 與行情憑證（不入倉、不進對話）

- **阿里百煉 Qwen3.5-OCR（D7 首選，`scripts/ocr_qwen.py`）**：設定 `DASHSCOPE_API_KEY` 或 `~/.secrets/dashscope_api_key`（`chmod 600`）；若用業務空間專屬域名則在 `~/.zshenv` 設定 `DASHSCOPE_BASE_URL`。實測聯想 00992 中報第 5–10 頁（三大合併報表共 6 頁）：耗時 **7.23 秒**、18,582 tokens、估算費用 **¥0.0166**（按頁推算 353 頁全本不到 **¥1**），核心數字 12/12 零誤差且原出標準 Markdown 表格。
- **Mistral OCR（備援，`scripts/ocr_mistral.py`）**：設定環境變數 `MISTRAL_API_KEY`，或寫入 `~/.secrets/mistral_api_key`（`chmod 600`）。
- **MinerU 備援（可選）**：安裝 `mineru-open-api` 並執行 `mineru-open-api auth`。
- **行情數據（D9）**：優先設定 `FUTU_PROXY_URL` 指向 PVE `agent-lxc` 的 `futu_proxy.py:8100`；或於本機安裝 `~/.futu/bin/futu` 並由使用者手動執行 `futu auth login`（腳本與代理絕不嘗試自動登入）。

---

## 5. macOS 實測指令與輸出（2026-12-20，macOS 26.5.1 arm64）

```text
# 1) 字體註冊確認
$ ls -lh ~/Library/Fonts/NotoSansCJKtc-*.otf
-rw-r--r--@ 1 user  staff    16M Dec 20 20:12 /Users/user/Library/Fonts/NotoSansCJKtc-Bold.otf
-rw-r--r--@ 1 user  staff    16M Dec 20 20:12 /Users/user/Library/Fonts/NotoSansCJKtc-Regular.otf
$ atsutil fonts -list | grep -i "Noto Sans CJK TC"
	Noto Sans CJK TC

# 2) verify_financials.py 雙路徑冒煙測試（PASS=0 / FAIL=2）
$ python3 scripts/verify_financials.py --input tests/sample_raw_extracted.json --output /tmp/agy_verify_pass.json
[OK] 全部 5 期財報會計恆等式核驗通過，並已產出單季、TTM 與跨期變動結果至 /tmp/agy_verify_pass.json
exit=0
$ python3 scripts/verify_financials.py --input /tmp/agy_verify_broken.json --output /tmp/agy_verify_fail.json
[ERROR] 會計恆等式核驗失敗 1 項，詳見 /tmp/agy_verify_fail.json
fail_exit=2

# 3) check_numbers.py 確定性閘門冒煙測試（對 00992 基準 report_v1.md）
$ python3 scripts/check_numbers.py --out /tmp/number_check_00992_smoke.md
[OK] /tmp/number_check_00992_smoke.md | total=423 exact=122 rounded=125 near_mismatch=40 unmatched=136

# 4) build_report.py 於 macOS Google Chrome 143 渲染 PDF + 空白率與字體抽驗
$ python3 scripts/build_report.py --out /tmp/agy_p3_00992_test
[OK] HTML /tmp/agy_p3_00992_test.html  (1063 KB)
[OK] PDF  /tmp/agy_p3_00992_test.pdf  (3.60 MB)
# pypdfium2 + pillow 抽驗：17 頁，平均空白率 10.9%（≤18% 達標），首頁渲染圖人工檢視繁中無豆腐塊

# 5) fetch_reports.py 透過 truststore 連通 HKEXnews（--dry-run）
$ uv run --python 3.12 --with truststore python3 -c '...fetch_reports.py --code 00992 --dry-run'
-> 命中 00992_2025年報_20260626.pdf 與 00992_2026中期報告_20261207.pdf

# 6) Phase 4 聯想 00992 實戰回歸（2026-12-20）
# - 下載：mkdir -p companies/00992_聯想集團/reports 後 fetch_reports.py 6 秒下載兩份原 PDF（55.5MB / 8.6MB）
# - 分卷 OCR：pypdf 切 1–140（48.67MB）／141–271（5.83MB）→ ocr_mistral.py 25 秒跑完 353 頁並重編 1–271 頁碼，輸出與 271e0ff 逐字元一致
# - 行情實測：~/.zshenv 設定 FUTU_PROXY_URL=http://192.168.1.95:8100 與 NO_PROXY 後，zhang-market 直連實測取回 HK.00992 收市價 HK$18.92（{"ok": true, "version": 2}）
# - 渲染與審計：零參數 build_report.py 產出 18 頁 v1.1 PDF（3.67 MB，平均空白 12.6%，前 17 頁單頁最高 33.4%）；
#   check_numbers.py（444 筆）+ 唯讀 zhang-auditor 首輪檢出原報告遺留 4 項 BLOCKER，修正後第 2 輪 AUDIT_VERDICT: PASS（38/38 PASS）
```

---

## 6. 已知限制

1. **D4 跨廠家審計降級（已知）**：當前 Antigravity 帳號僅開放 Google Gemini 模型，無法做跨廠家審計；本套件強制以「`scripts/check_numbers.py` 確定性比對 ＋ 同廠異模型（主編 Pro vs 審計 Flash）＋ 全新隔離 context ＋ 嚴格唯讀」三層補償，並於 `references/style-standard.md` 與每份報告附錄明示降級。
2. **Antigravity 子代理模型粒度**：`.agents/agents/*.md` 僅支援檔位（`inherit` / `pro` / `flash` / `flash_lite`），不支援指定精確模型 ID（如 `gemini-4-carbon`）。
3. **Workspace Trust**：依 Antigravity 安全機制，專案級 `.agents/agents/*.md` 需在 Antigravity App 信任本工作區後方可載入。
4. **macOS CFF OTF 轉 PDF 體積**：macOS Chrome Skia 將 `.otf` 字體子集化為 Type3 向量字形，PDF 體積約 3.67 MB（高於 Linux TrueType 內嵌之 1.7 MB），視覺清晰無豆腐塊。
5. **macOS 本地代理與企業 TLS**：若本機設 `HTTP_PROXY=http://127.0.0.1:...`，須將 `192.168.1.95` 加入 `NO_PROXY` 方可直連 LAN `futu-proxy`；若系統 Python 遇企業根憑證 `CERTIFICATE_VERIFY_FAILED`，以 `uv run --python 3.12 --with truststore` 注入 macOS Keychain 即可。
6. **已於移植後獨立修復項（`fix(scripts)`）**：
   - `scripts/ocr_mistral.py`：新增 `inline_tables()` 自動將 Mistral API 回傳的 `pg["tables"]` 內嵌取代 `[tbl-N.md](tbl-N.md)` 佔位符，並於 summary 回報 `tables_inlined`（1 頁中報損益表實測 PASS）。
   - `fetch_reports.py`：非 `--dry-run` 下載前自動執行 `reports_dir.mkdir(parents=True, exist_ok=True)`，修復既有公司 clone 後缺空目錄導致 `curl` 寫入失敗（實測 `--dry-run` 無副作用、實載 PASS）。
   - `workspace/compute_report_metrics.py`：補齊 8 個審計後欄位（含 `extra` 與 `pe_on_adj_ttm_basic_x` 等），重跑輸出與 `workspace/report_metrics.json` 100% 逐字元一致。
