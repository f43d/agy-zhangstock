# Security Policy

## Reporting a Vulnerability or Accidental Secret Leak

If you discover a security vulnerability (e.g., command injection in scripts, unsafe path handling, malicious skill references) or spot accidentally committed credentials/personal data in this repository:

- **Do NOT open a public issue** containing secrets, exploit payloads, or personal details.
- Please report privately via **GitHub Security Advisories** (**Security → Report a vulnerability** on this repository) so maintainers can triage and rotate any affected keys promptly.

## Never Commit These Files

Before pushing to any branch (especially before making a fork or repo public), confirm none of the following exist in your working tree **or** Git commit history:

- `.env` or populated `.env.*` files (only `.env.example` with placeholders belongs in Git)
- Cloud / OCR / LLM API keys (`DASHSCOPE_API_KEY`, `MISTRAL_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, etc.)
- Google Drive OAuth JSON credentials, refresh tokens, or private Drive folder/file IDs
- Local brokerage CLI sessions, passwords, or account statements
- Raw API billing invoices (PDF/CSV) or personal email addresses / local usernames in paths
- Untracked personal media or private notes, and raw downloaded filing caches (`companies/*/reports/*.pdf`, `workspace/`)

## Third-Party Skill & MCP Safety

- Agent Skills and MCP servers can read local files and execute shell commands.
- **Never** auto-run `npx skills add` or install third-party MCP servers without manually reviewing their source repository, permissions, and declared scripts first.
- Keep `zhang-auditor` strictly read-only (`edit`, `shell`, and `subagent` set to `deny`).

## OCR Data Privacy & Jurisdiction Notice

This tool sends PDF page images/text to whichever OCR API provider you configure in `.env`:
- **Tier 1 (`ocr_qwen.py`)**: Alibaba Cloud Bailian / DashScope (Mainland China or International endpoint, depending on your configuration).
- **Tier 2 (`ocr_mistral.py`)**: Mistral AI API.
- **Tier 3 (`mineru`)**: Local offline parsing (no external API transmission).

If you analyze confidential, non-public, or jurisdiction-restricted documents, switch to local offline parsing (`mineru`) and do not transmit restricted files to external APIs.
