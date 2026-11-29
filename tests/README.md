# verify_financials.py 冒煙測試

`tests/sample_raw_extracted.json` 是一個構造自洽的樣本（5 期累計報表：2025Q1/H1/Q3/FY + 2026Q1，人民幣元，四大會計恆等式全部閉合），用於驗證 `scripts/verify_financials.py` 的兩條硬路徑。

## PASS 路徑（恆等式全過）

```sh
python3 .opencode/skills/zhang-financial-analysis/scripts/verify_financials.py \
  --input tests/sample_raw_extracted.json --output /tmp/verify_pass.json
echo $?   # 預期：0
```

預期輸出：`[OK] 全部 5 期財報會計恆等式核驗通過…`；`verification_summary.identity_gate_passed == true`；產出 3 個單季（2025Q2/Q3/Q4 倒推）、1 個 TTM（2026Q1_TTM）與 `2026Q1_vs_2025Q1` YoY。

## FAIL 路徑（恆等式破壞 → 退出碼 2）

```sh
python3 -c "
import json
d = json.load(open('tests/sample_raw_extracted.json'))
d['periods'][4]['balance_sheet']['total_assets'] += 10_000_000   # 破壞資產=負債+權益
json.dump(d, open('/tmp/verify_broken.json', 'w'), ensure_ascii=False)
"
python3 .opencode/skills/zhang-financial-analysis/scripts/verify_financials.py \
  --input /tmp/verify_broken.json --output /tmp/verify_fail.json
echo $?   # 預期：2（硬門禁：恆等式失敗必須以退出碼 2 終止）
```

預期輸出：`[ERROR] 會計恆等式核驗失敗 1 項…`（失敗項為「資產負債表平衡」，`diff_yuan = 10000000`，超出 1 萬元容差）。

## 已驗證日期

- 2026-11-29：兩條路徑在本機（python3 標準庫，零依賴）實測通過，退出碼分別為 0 與 2。
