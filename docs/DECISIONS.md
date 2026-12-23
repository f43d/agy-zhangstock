# Architectural Decisions (`f43d/agy-zhangstock`)

## 2026-12-23 — Hybrid Storage Architecture (GitHub Portable Brain + Google Drive Heavy Cache & Archive)

- **Status**: Accepted & Implemented
- **Context**: HKEX / A-share annual & interim reports produce large raw PDFs (10–60 MB), heavy OCR Markdown dumps (`*_ocr.md`, `mineru_*/`, 100 KB–600 KB each), and rendered PDF/HTML deliverables (1–4 MB each). Committing these heavy files directly to Git bloats clone sizes and diff noise, whereas discarding them forces future quarterly/interim reruns to re-download PDFs and re-run paid OCR (Qwen3.5-OCR / Mistral OCR / MinerU) from scratch.
- **Decision**: Adopt a **two-tier Hybrid Storage Architecture**:
  1. **GitHub (`f43d/agy-zhangstock`) — Portable Plain-Text Brain**:
     - Track code, skills, `assets/theme.css`, `assets/echarts.min.js`, `companies/<code>_<公司>/stance.md`.
     - Track lightweight structured JSON & digested Markdown in `workspace/<code>/` (`raw_extracted.json`, `verified_metrics.json`, `report_metrics.json`, `forensic_extras.json`, `forensic_findings.md`, `notes_excerpt.md`, `report_v1.md`, `charts_v1.json`, `number_check.md`, `audit_report.md`, `market_quotes.json`, `market_context.md`) and NotebookLM `output/<code>_<公司>_<period>_<rating>_<score>分.md`.
     - Exclude heavy binaries & raw OCR dumps via `.gitignore` (`workspace/**/*_ocr.md`, `workspace/mineru_*/`, `workspace/**/*.pdf`, `companies/*/reports/*.pdf`, `output/*.pdf`, `output/*.html`).
  2. **Google Drive (`Zhang-Stocks/`) — Long-Term Heavy Cache & Archive**:
     - Root folder `Zhang-Stocks/` attached as a project resource, organized as:
       `Zhang-Stocks/<code>_<公司名>/{raw_pdfs/, ocr_cache/, reports/<period>/}`.
     - Stdlib helper `scripts/sync_gdrive.py` (`--status`, `--pull <code>`, `--push <code> --period <period>`) wraps the `gdrive` CLI with idempotent upload/update, `<code>_` prefix folder matching (preventing variant-character duplicates like `匯`/`滙`), and **graceful degradation** (exits 0 with a warning when `gdrive` is unavailable in other AI harnesses).
  3. **Incremental Delta Mode in SOP (`SKILL.md`)**:
     - Phase 0 / Phase 1 checks local `workspace/<code>/` and Drive `ocr_cache/` before downloading or running OCR.
     - When `verified_metrics.json`, `forensic_findings.md`, and `stance.md` already exist in Git, reruns reuse baseline financials and digested footnotes, OCR/extract only the new reporting period, and focus forensic analysis on deltas vs. prior invalidation triggers.
     - Phase 5 auto-archives newly downloaded PDFs, OCR outputs, and final PDF/HTML/NotebookLM MD after `AUDIT_VERDICT: PASS`.
- **Consequences**:
  - Git repository stays lightweight and 100% portable across AI harnesses.
  - Quarterly/interim reruns avoid redundant OCR spend and token bloat.
  - Zero hard dependency on Google Drive: non-Antigravity environments degrade gracefully to local `workspace/` and `output/`.
