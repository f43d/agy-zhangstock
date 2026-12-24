# Handoff — agy-zhangstock

Current state only — permanent conventions live in `AGENTS.md`.

## Current state (2026-12-23)

- **Scaffold alignment**: Adopted `f43d/antigravity-scaffold` (`v1.0.0`, `template=python`) layout — `SCAFFOLD-VERSION`, `CLAUDE.md`, `.agents/agents/{planner,executor,reviewer}.md`, `.agents/skills/{bootstrap,call-it-a-day,new-project,resume,review-change}/`, `scripts/{end-of-day.py,check_rules_sync.py,sync_scaffold.py}`, and `docs/{HANDOFF.md,AI-WORKFLOW.md,CODE-COMMENTS.md,PERMANENCE.md,sessions/}`.
- **`$0 Upgrade Pack (HKEX / A-Share Edition)`**:
  - `scripts/fetch_market.py` (`--peers`, `--sector`, live `^TNX` 10Y Treasury yield ÷ 10, deterministic peer medians, target percentiles, bank-sector `EV/EBITDA` disable gate, dividend-yield spread).
  - `scripts/verify_financials.py` (additive `--market-quotes` merge without altering accounting identities).
  - `scripts/blind_metrics.py` (hardened Chicago Booth blinded numeric pass with `0` identifier leaks, preserving `^TNX`).
  - `.agents/agents/{zhang-bull.md,zhang-bear.md}` + Phase 2.5 2-round adversarial debate and Risk Manager synthesis.
- **PDF running footer**: `assets/theme.css` (`@page` `@bottom-left` / `@bottom-right`) + `scripts/build_report.py` now stamp `{title} · 報告生成日期：YYYY-MM-DD` and `第 X / Y 頁` on every PDF page while keeping `references/style-standard.md` (v1.1) intact.
- **Latest audited equity coverage**:
  - **00005.HK (滙豐控股)**: `2026-12-23` rerun complete — **持有觀察 (Hold) | 80 / 100**, `HK$123.00`, `^TNX 5.011%`, `-23.1 bps` cash-yield spread, `AUDIT_VERDICT: PASS`; HTML, 18-page PDF (with footer), and NotebookLM `.md` rebuilt.
  - **01810.HK (小米集團)** & **00992.HK (聯想集團)**: prior 2026Q3 / 2026H1 baselines audited and committed.
- **Tests**: `tests/test_pipeline.py` **14/14 OK**.

## Open items

- Push local `main` commits to `origin/main` when ready (`git push origin main`).
- Revisit **00005.HK** after FY2026 results (`2027-02-23`) to verify post-Basel 3.1 `CET1 >= 14.3%`, quarterly buybacks `>= US$2.0bn`, and HK CRE impaired LTV `< 90%`.
