# Handoff — `f43d/agy-zhangstock`

> Current state & rolling handoff tracker for future AI/human sessions working on `agy-zhangstock`. Permanent conventions live in `AGENTS.md`.
> Keep entries concise, factual, and free of secrets or personal identifiers.
>
> **Last updated:** 2026-12-29

## Current state (2026-12-29)

- **Git baseline:** `18c91a4` (`main`, up to date with `origin/main` — includes `cheungstock@271e0ff` migration, native Antigravity hardening through `a647e3b`, `antigravity-scaffold v1.0.0`, `$0 Upgrade Pack`, hybrid GitHub + Google Drive storage, optional split workflow `DRAFT_SOP.md`/`finalize-report`, and parallel pipeline speedups).
- **Scaffold alignment:** Adopted `f43d/antigravity-scaffold` (`v1.0.0`, `template=python`) layout — `SCAFFOLD-VERSION`, `CLAUDE.md`, `.agents/agents/{planner,executor,reviewer}.md`, `.agents/skills/{bootstrap,call-it-a-day,new-project,resume,review-change}/`, `scripts/{end-of-day.py,check_rules_sync.py,sync_scaffold.py}`, and `docs/{HANDOFF.md,AI-WORKFLOW.md,CODE-COMMENTS.md,PERMANENCE.md,sessions/}`.
- **`$0 Upgrade Pack (HKEX / A-Share Edition)` & PDF footer:**
  - `scripts/fetch_market.py` (`--peers`, `--sector`, live `^TNX` 10Y Treasury yield ÷ 10, deterministic peer medians, target percentiles, bank-sector `EV/EBITDA` disable gate, dividend-yield spread).
  - `scripts/verify_financials.py` (additive `--market-quotes` merge without altering accounting identities).
  - `scripts/blind_metrics.py` (hardened Chicago Booth blinded numeric pass with `0` identifier leaks, preserving `^TNX`).
  - `.agents/agents/{zhang-bull.md,zhang-bear.md}` + Phase 2.5 2-round adversarial debate and Risk Manager synthesis.
  - `assets/theme.css` (`@page` `@bottom-left` / `@bottom-right`) + `scripts/build_report.py` stamp `{title} · 報告生成日期：YYYY-MM-DD` and `第 X / Y 頁` on every PDF page while keeping `references/style-standard.md` (v1.1) intact.
- **Completed HKEX analyses (archived in Hybrid Storage / Google Drive `Zhang-Stocks`):** **15 stocks** through 2026-12-29 covering 9 distinct sector/accounting regimes:
  - Tech/Manufacturing: `00992` Lenovo (63/100, `v0_legacy` retained), `01810` Xiaomi-W (70/100, WVR A+B share fix)
  - Banks: `00005` HSBC (80/100, `2026-12-23` rerun `HK$123.00`, `^TNX 5.011%`, `-23.1 bps` cash-yield spread, `AUDIT_VERDICT: PASS`), `00939` CCB (73/100), `03618` CQRC Bank (70/100), `03988` Bank of China (70/100), `01398` ICBC (69/100)
  - Insurance & Integrated Financials (`8B`): `02318` Ping An (77/100, 買入), `02328` PICC P&C (84/100, 買入), `02628` China Life (70/100)
  - Consumer Finance: `00900` AEON Credit (68/100)
  - Retail (HKFRS 16): `01373` IH Retail (64/100)
  - Aviation / Associate Look-Through: `00293` Cathay Pacific (74/100)
  - Telecom Trust / SSU: `06823` HKT-SS (61/100)
  - Expressway / A+H: `00995` Anhui Expressway (76/100)
- **Sibling repo:** `f43d/agy-usstock` (US GAAP / SEC EDGAR / `edgartools` + `yfinance` + FRED/`^TNX`, isolated from this repo; 3 completed reports: `AAPL` 88/100, `ORCL` 64/100, `BLZE` 58/100).
- **Test suite:** `python3 -m unittest tests/test_pipeline.py -v` (**16/16 OK**).

## Open items

- **[Deferred — Future Eval] `vals-ai/finance-agent`-Style Benchmark Rubric (`tests/eval_zhang_benchmark.py`)**: Build a 10–15 question golden evaluation suite from audited HKEX/A-share reports (starting with `00005`, `00992`, `01810` + next 3–5 analyzed stocks) covering OCR footnote extraction, core-vs-non-core profit stripping, working-capital anomalies, and sector-specific metrics (Bank `ROTCE`/`CET1` vs. Industrial `DIO`/`CCC`). Revisit before A/B testing alternative LLM models or OCR engines. *(Note: 15 audited HKEX reports are now available in the archive to pull golden questions from when ready.)*
- **[Coverage Revisit] `00005.HK` (滙豐控股):** Revisit after FY2026 results (`2027-02-23`) to verify post-Basel 3.1 `CET1 >= 14.3%`, quarterly buybacks `>= US$2.0bn`, and HK CRE impaired LTV `< 90%`.
- **[Open-Source Prep] Verify & anonymize OCR cost comparison:** Record sanitized Mistral OCR vs. Aliyun `qwen3.5-ocr` page count, unit cost, and total cost in `docs/PROJECT_STORY.md` (do **not** commit raw invoices).
- **[Open-Source Prep] Confirm original Gemini share-link titles:** Match `https://share.gemini.google/owigDraK6D0N` and `https://share.gemini.google/IrMMwL6jjM4V` to their respective titles/summaries in `docs/PROJECT_STORY.md` and `docs/REFERENCES.md`.
- **[Housekeeping] Align CSS header version string:** `references/style-standard.md` / `assets/theme.css` tracks v1.1 while generated HTML `<style>` headers still read `zhang-theme.css (v1.0)`.
- **[Housekeeping] Curate `examples/` for public release:** Consider adding 2–3 representative post-upgrade pairs (PDF + NotebookLM `.md`) spanning different sectors (e.g., Bank `00005`/`01398`, Insurer `02328`, Expressway A+H `00995`, or Retail `01373`). Keep bulk archives in Drive, not Git.
- **[Housekeeping] Pre-public repo sweep:** Confirm `.gitignore` excludes `companies/*/reports/*.pdf`, `workspace/`, `.env`, OAuth tokens, and untracked local files (e.g., `whatsapp_gif.mp4`). Run a secret scan across full Git history before switching repo visibility to public.

## Guardrails Reminder (Do Not Violate)

1. **Zero mental math:** All ratios, peer medians/percentiles, spreads, and accounting identities must be computed in deterministic Python (`verify_financials.py`, `compute_report_metrics.py`, `fetch_market.py`).
2. **Non-accusatory forensic tone:** Follow the 4-part rule (`Fact → Mechanism → Benign vs. Bearish → Next-Quarter Check`). Never label a risk/anomaly as fraud.
3. **Sector routing strictly enforced:** Consult `references/industry-matrix.md` before analyzing any non-manufacturing issuer.
4. **D4 audit honesty:** If cross-vendor model review is not enabled for a run, state the D4 same-vendor downgrade explicitly in the report appendix.
5. **No unauthorized installs / no committed secrets:** Never auto-install third-party skills or commit `.env`, API keys, broker credentials, or raw billing files.
