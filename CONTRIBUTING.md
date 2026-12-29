# Contributing to `agy-zhangstock`

Thank you for your interest in improving `agy-zhangstock` — an open-source, forensic, zero-hallucination financial statement analysis toolkit for Hong Kong (HKEX / HKFRS) and Mainland China (A-share / CAS) equities.

*(US equities live in the separate sibling repo [`f43d/agy-usstock`](https://github.com/f43d/agy-usstock) — please do not submit US GAAP / SEC EDGAR pipelines here.)*

## Core Principles (Non-Negotiable)

Before opening a pull request, please verify your change preserves all five project guardrails:

1. **Zero Mental Math**: Every ratio, YoY/QoQ/TTM delta, peer median/percentile, dividend-yield spread, and accounting identity must be computed in deterministic Python scripts (`verify_financials.py`, `compute_report_metrics.py`, `fetch_market.py`) — never estimated in LLM prose.
2. **Traceable Sources Only**: Every reported figure must trace to `verified_metrics.json` or an exact filing page/footnote. Missing items must be labeled `"本期未披露"` — never guessed.
3. **Risk ≠ Fraud**: Anomalies must follow the 4-part non-accusatory format (`Objective Fact → Accounting/Business Mechanism → Benign vs. Bearish Explanation → Next-Period Verification Trigger`).
4. **Unified Visual Rules**: Do not introduce inline `<style>` blocks in report HTML, dual Y-axis charts, bar-line combo charts, or radar charts. Modify `assets/theme.css` (and `references/style-standard.md`) instead.
5. **Audit Honesty**: Never claim cross-vendor audit passed when only same-vendor models ran; preserve the D4 downgrade disclosure.

## How to Contribute

### 1. Adding or Refining a Sector Module
- Edit `.agents/skills/zhang-financial-analysis/references/industry-matrix.md`.
- Explicitly document:
  - **Disabled/down-weighted generic metrics** (e.g., inventory or `EV/EBITDA` for banks/insurers).
  - **Mandatory sector-specific metrics & red flags** grounded in official filings/standards.
  - At least **one real HKEX/A-share filing example** verifying footnote availability.

### 2. Changing Scripts or Rendering
- Keep changes minimal and scoped to a feature branch / PR.
- Add or update tests under `tests/` and run:
  ```bash
  python3 -m py_compile .agents/skills/zhang-financial-analysis/scripts/*.py
  python3 tests/test_pipeline.py
  ```
- If you alter `verify_financials.py` formulas, note the exact accounting basis change in `docs/DECISIONS.md` and `CHANGELOG.md`.

### 3. Documentation & Plain-Language Standard
- User-facing report prose follows **Traditional Chinese (繁體中文)** plain-language standards (`references/style-standard.md`): explain jargon on first use, include one-sentence chapter TLDRs, and caption every chart with *"這張圖告訴你什麼"*.
- Keep bibliography entries strictly limited to legal publishers, academic papers, official exchange disclosures, and open-source repositories.

## Pull Request Hygiene Checklist

- [ ] No `.env`, API keys, OAuth tokens, broker configs, or personal paths anywhere in the diff or commit history.
- [ ] No raw report PDFs (`companies/*/reports/*.pdf`), `workspace/` caches, or billing invoices/CSVs committed.
- [ ] No copyrighted book excerpts (e.g., *Company Valuation Under IFRS 2e.*) pasted verbatim.
- [ ] `python3 tests/test_pipeline.py` passes locally.
- [ ] `CHANGELOG.md` (and `docs/DECISIONS.md` for architectural changes) updated if applicable.
