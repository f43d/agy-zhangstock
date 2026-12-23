#!/usr/bin/env python3
"""Google Drive hybrid-storage sync helper for agy-zhangstock.

Keeps Git lightweight (JSON/Markdown portable brain) while archiving heavy raw PDFs,
OCR dumps (*_ocr.md, mineru_*/), and rendered PDF/HTML/NotebookLM deliverables in
Google Drive under `Zhang-Stocks/<code>_<公司名>/`.

Stdlib-only wrapper around the `gdrive` CLI. Degrades gracefully when `gdrive` is
unavailable or unauthenticated (e.g., in non-Antigravity harnesses).

Usage:
    python3 scripts/sync_gdrive.py --status
    python3 scripts/sync_gdrive.py --pull 00005
    python3 scripts/sync_gdrive.py --push 00005 --period 2026Q3
    python3 scripts/sync_gdrive.py --push 00992 --period 2026H1 --company 聯想集團
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

FOLDER_MIME = "application/vnd.google-apps.folder"
DEFAULT_ROOT_NAME = "Zhang-Stocks"
REPO_ROOT = Path(__file__).resolve().parents[4]


def find_gdrive_bin() -> str | None:
    """Locate the gdrive CLI binary on PATH or standard Antigravity plugin path."""
    found = shutil.which("gdrive")
    if found:
        return found
    fallback = Path("/opt/antigravity/plugins/gdrive/skills/gdrive/scripts/gdrive")
    if fallback.is_file() and os.access(fallback, os.X_OK):
        return str(fallback)
    return None


def run_gdrive(args: list[str], gdrive_bin: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [gdrive_bin, *args],
        capture_output=True,
        text=True,
        check=False,
    )


def check_gdrive_auth(gdrive_bin: str | None) -> tuple[bool, str]:
    if not gdrive_bin:
        return False, "gdrive CLI not found on PATH"
    proc = run_gdrive(["auth", "status"], gdrive_bin)
    out = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0 and "Logged in" in out:
        return True, "Logged in"
    return False, out.strip() or f"gdrive auth status exited with {proc.returncode}"


def parse_json_output(raw: str) -> list[dict[str, Any]]:
    text = raw.strip()
    if not text:
        return []
    data = json.loads(text)
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        if "files" in data and isinstance(data["files"], list):
            return data["files"]
        return [data]
    return []


def list_folder(folder_id: str, gdrive_bin: str) -> list[dict[str, Any]]:
    proc = run_gdrive(["readonly", "ls", folder_id, "--json"], gdrive_bin)
    if proc.returncode != 0:
        raise RuntimeError(f"gdrive readonly ls {folder_id} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    return parse_json_output(proc.stdout)


def find_root_folder(root_name: str, gdrive_bin: str, root_id: str | None = None) -> str | None:
    if root_id:
        return root_id
    env_id = os.environ.get("ZHANG_GDRIVE_ROOT_ID", "").strip()
    if env_id:
        return env_id
    proc = run_gdrive(["readonly", "search", "--name-exact", root_name, "--json"], gdrive_bin)
    if proc.returncode != 0:
        raise RuntimeError(f"gdrive search {root_name} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    items = parse_json_output(proc.stdout)
    for item in items:
        if item.get("mimeType") == FOLDER_MIME and item.get("name") == root_name:
            return str(item["id"])
    return None


def ensure_folder(name: str, gdrive_bin: str, parent_id: str | None = None) -> str:
    if parent_id:
        children = list_folder(parent_id, gdrive_bin)
        for item in children:
            if item.get("mimeType") == FOLDER_MIME and item.get("name") == name:
                return str(item["id"])
    else:
        existing = find_root_folder(name, gdrive_bin)
        if existing:
            return existing

    cmd = ["mutate", "mkdir", name]
    if parent_id:
        cmd.extend(["--parent", parent_id])
    proc = run_gdrive(cmd, gdrive_bin)
    out = (proc.stdout or "") + "\n" + (proc.stderr or "")
    if proc.returncode != 0:
        raise RuntimeError(f"gdrive mkdir {name} failed: {out.strip()}")

    # Support both JSON output and human-readable "Created folder: X (ID: ...)"
    try:
        parsed = json.loads(proc.stdout.strip())
        if isinstance(parsed, dict) and parsed.get("id"):
            return str(parsed["id"])
    except Exception:
        pass
    m = re.search(r"ID:\s*([A-Za-z0-9_-]+)", out)
    if m:
        return m.group(1)
    raise RuntimeError(f"Could not parse folder ID from gdrive mkdir output: {out.strip()}")


def find_stock_folder(root_id: str, code: str, gdrive_bin: str) -> dict[str, Any] | None:
    """Find existing `<code>_*` folder under Zhang-Stocks (prefix match avoids variant-char duplicates)."""
    prefix = f"{code}_"
    for item in list_folder(root_id, gdrive_bin):
        if item.get("mimeType") == FOLDER_MIME and str(item.get("name", "")).startswith(prefix):
            return item
    return None


def detect_company_name(repo_root: Path, code: str) -> str:
    """Detect company name from output NotebookLM .md or companies/<code>_* directory."""
    output_dir = repo_root / "output"
    if output_dir.is_dir():
        for p in sorted(output_dir.glob(f"{code}_*.md")):
            parts = p.stem.split("_")
            # e.g., 00005_滙豐控股_2026Q3_持有觀察_80分
            if len(parts) >= 3 and parts[0] == code and parts[1] not in {"2024", "2025", "2026", "2027"}:
                if not re.match(r"^\d{4}", parts[1]):
                    return parts[1]
    companies_dir = repo_root / "companies"
    if companies_dir.is_dir():
        for d in sorted(companies_dir.glob(f"{code}_*")):
            if d.is_dir():
                return d.name[len(code) + 1 :]
    return code


def detect_period(repo_root: Path, code: str) -> str | None:
    """Auto-detect latest report period from output/<code>_<period>_zhang_report.*."""
    output_dir = repo_root / "output"
    periods: list[str] = []
    if output_dir.is_dir():
        pat = re.compile(rf"^{re.escape(code)}_([0-9]{{4}}(?:FY|H1|H2|Q1|Q2|Q3|Q4|9M))_zhang_report\.(?:pdf|html)$")
        for p in sorted(output_dir.iterdir()):
            m = pat.match(p.name)
            if m:
                periods.append(m.group(1))
    return sorted(set(periods))[-1] if periods else None


def upload_or_update(local_path: Path, parent_id: str, existing_by_name: dict[str, dict[str, Any]], gdrive_bin: str) -> str:
    """Upload file to parent_id, or update in-place if a file with the same name already exists."""
    name = local_path.name
    if name in existing_by_name and existing_by_name[name].get("mimeType") != FOLDER_MIME:
        file_id = str(existing_by_name[name]["id"])
        proc = run_gdrive(["mutate", "update", file_id, str(local_path)], gdrive_bin)
        if proc.returncode != 0:
            raise RuntimeError(f"gdrive update {name} failed: {proc.stderr.strip() or proc.stdout.strip()}")
        return f"updated:{name}"
    proc = run_gdrive(["mutate", "upload", str(local_path), "--parent", parent_id], gdrive_bin)
    if proc.returncode != 0:
        raise RuntimeError(f"gdrive upload {name} failed: {proc.stderr.strip() or proc.stdout.strip()}")
    return f"uploaded:{name}"


def collect_local_ocr_files(repo_root: Path, code: str) -> list[tuple[Path, str | None]]:
    """Return list of (local_file, optional_subfolder_name) for OCR cache."""
    results: list[tuple[Path, str | None]] = []
    ws_stock = repo_root / "workspace" / code
    if ws_stock.is_dir():
        for p in sorted(ws_stock.glob("*_ocr.md")):
            results.append((p, None))
        for d in sorted(ws_stock.glob("mineru_*")):
            if d.is_dir():
                for f in sorted(d.glob("*.md")):
                    results.append((f, d.name))

    # Legacy root-level workspace files (e.g., 00992)
    ws_root = repo_root / "workspace"
    if ws_root.is_dir():
        for p in sorted(ws_root.glob(f"{code}_*_ocr.md")):
            results.append((p, None))
        for d in sorted(ws_root.glob("mineru_*")):
            if d.is_dir():
                for f in sorted(d.glob(f"{code}_*.md")):
                    results.append((f, d.name))
    return results


def collect_local_pdfs(repo_root: Path, code: str) -> list[Path]:
    pdfs: list[Path] = []
    companies_dir = repo_root / "companies"
    if companies_dir.is_dir():
        for d in sorted(companies_dir.glob(f"{code}_*")):
            reports_dir = d / "reports"
            if reports_dir.is_dir():
                pdfs.extend(sorted(reports_dir.glob("*.pdf")))
    return pdfs


def collect_local_deliverables(repo_root: Path, code: str, period: str) -> list[Path]:
    output_dir = repo_root / "output"
    if not output_dir.is_dir():
        return []
    files: list[Path] = []
    for p in sorted(output_dir.iterdir()):
        if not p.is_file():
            continue
        name = p.name
        if name.startswith(f"{code}_{period}_zhang_report") and p.suffix in {".pdf", ".html"}:
            files.append(p)
        elif name.startswith(f"{code}_") and f"_{period}_" in name and p.suffix == ".md":
            files.append(p)
    return files


def cmd_status(args: argparse.Namespace, gdrive_bin: str | None) -> int:
    ok, msg = check_gdrive_auth(gdrive_bin)
    if not ok:
        print(f"[sync_gdrive] Google Drive unavailable: {msg}")
        return 0 if args.graceful else 1
    assert gdrive_bin is not None
    root_id = find_root_folder(args.root_name, gdrive_bin, args.root_id)
    if root_id:
        print(f"[sync_gdrive] Connected. Root folder '{args.root_name}' ID: {root_id}")
    else:
        print(f"[sync_gdrive] Connected. Root folder '{args.root_name}' does not exist yet (will be created on --push).")
    return 0


def cmd_pull(args: argparse.Namespace, gdrive_bin: str | None) -> int:
    ok, msg = check_gdrive_auth(gdrive_bin)
    if not ok:
        print(f"[sync_gdrive] Skipping pull (Google Drive unavailable: {msg})")
        return 0 if args.graceful else 1
    assert gdrive_bin is not None
    repo_root = Path(args.repo_root).resolve()
    root_id = find_root_folder(args.root_name, gdrive_bin, args.root_id)
    if not root_id:
        print(f"[sync_gdrive] Root folder '{args.root_name}' not found on Drive; nothing to pull.")
        return 0

    stock_folder = find_stock_folder(root_id, args.code, gdrive_bin)
    if not stock_folder:
        print(f"[sync_gdrive] No Drive folder found for {args.code} under '{args.root_name}'; fresh ticker.")
        return 0

    print(f"[sync_gdrive] Pulling cache for {stock_folder['name']} (ID: {stock_folder['id']})")
    children = {c["name"]: c for c in list_folder(stock_folder["id"], gdrive_bin)}

    downloaded = 0
    skipped = 0

    # 1. Pull ocr_cache/ -> workspace/<code>/
    ocr_folder = children.get("ocr_cache")
    if ocr_folder and ocr_folder.get("mimeType") == FOLDER_MIME:
        target_ws = repo_root / "workspace" / args.code
        target_ws.mkdir(parents=True, exist_ok=True)
        for item in list_folder(ocr_folder["id"], gdrive_bin):
            if item.get("mimeType") == FOLDER_MIME:
                sub_dir = target_ws / item["name"]
                sub_dir.mkdir(parents=True, exist_ok=True)
                for sub_item in list_folder(item["id"], gdrive_bin):
                    if sub_item.get("mimeType") == FOLDER_MIME:
                        continue
                    dest = sub_dir / sub_item["name"]
                    if dest.exists() and not args.force:
                        skipped += 1
                        continue
                    proc = run_gdrive(["readonly", "download", sub_item["id"], "--out", str(dest)], gdrive_bin)
                    if proc.returncode != 0:
                        raise RuntimeError(f"Failed downloading {sub_item['name']}: {proc.stderr.strip()}")
                    print(f"  [downloaded] {dest.relative_to(repo_root)}")
                    downloaded += 1
            else:
                dest = target_ws / item["name"]
                if dest.exists() and not args.force:
                    skipped += 1
                    continue
                proc = run_gdrive(["readonly", "download", item["id"], "--out", str(dest)], gdrive_bin)
                if proc.returncode != 0:
                    raise RuntimeError(f"Failed downloading {item['name']}: {proc.stderr.strip()}")
                print(f"  [downloaded] {dest.relative_to(repo_root)}")
                downloaded += 1

    # 2. Optionally pull raw_pdfs/ -> companies/<code>_<company>/reports/
    if args.include_pdfs:
        pdf_folder = children.get("raw_pdfs")
        if pdf_folder and pdf_folder.get("mimeType") == FOLDER_MIME:
            company = args.company or detect_company_name(repo_root, args.code)
            target_pdf_dir = repo_root / "companies" / f"{args.code}_{company}" / "reports"
            target_pdf_dir.mkdir(parents=True, exist_ok=True)
            for item in list_folder(pdf_folder["id"], gdrive_bin):
                if item.get("mimeType") == FOLDER_MIME:
                    continue
                dest = target_pdf_dir / item["name"]
                if dest.exists() and not args.force:
                    skipped += 1
                    continue
                proc = run_gdrive(["readonly", "download", item["id"], "--out", str(dest)], gdrive_bin)
                if proc.returncode != 0:
                    raise RuntimeError(f"Failed downloading {item['name']}: {proc.stderr.strip()}")
                print(f"  [downloaded] {dest.relative_to(repo_root)}")
                downloaded += 1

    print(f"[sync_gdrive] Pull complete: {downloaded} downloaded, {skipped} already present locally.")
    return 0


def cmd_push(args: argparse.Namespace, gdrive_bin: str | None) -> int:
    ok, msg = check_gdrive_auth(gdrive_bin)
    if not ok:
        print(f"[sync_gdrive] Skipping push (Google Drive unavailable: {msg})")
        return 0 if args.graceful else 1
    assert gdrive_bin is not None
    repo_root = Path(args.repo_root).resolve()

    root_id = find_root_folder(args.root_name, gdrive_bin, args.root_id)
    if not root_id:
        root_id = ensure_folder(args.root_name, gdrive_bin)
        print(f"[sync_gdrive] Created root folder '{args.root_name}' (ID: {root_id})")

    existing_stock = find_stock_folder(root_id, args.code, gdrive_bin)
    if existing_stock:
        stock_id = str(existing_stock["id"])
        stock_name = str(existing_stock["name"])
    else:
        company = args.company or detect_company_name(repo_root, args.code)
        stock_name = f"{args.code}_{company}"
        stock_id = ensure_folder(stock_name, gdrive_bin, parent_id=root_id)
        print(f"[sync_gdrive] Created stock folder '{stock_name}' (ID: {stock_id})")

    raw_pdfs_id = ensure_folder("raw_pdfs", gdrive_bin, parent_id=stock_id)
    ocr_cache_id = ensure_folder("ocr_cache", gdrive_bin, parent_id=stock_id)
    reports_id = ensure_folder("reports", gdrive_bin, parent_id=stock_id)

    actions: list[str] = []

    # 1. Push raw PDFs
    pdfs = collect_local_pdfs(repo_root, args.code)
    if pdfs:
        existing_pdfs = {c["name"]: c for c in list_folder(raw_pdfs_id, gdrive_bin)}
        for pdf in pdfs:
            res = upload_or_update(pdf, raw_pdfs_id, existing_pdfs, gdrive_bin)
            actions.append(f"raw_pdfs/{res}")
            print(f"  [{res}] -> {stock_name}/raw_pdfs/{pdf.name}")

    # 2. Push OCR cache
    ocr_files = collect_local_ocr_files(repo_root, args.code)
    if ocr_files:
        existing_ocr_root = {c["name"]: c for c in list_folder(ocr_cache_id, gdrive_bin)}
        sub_cache: dict[str, tuple[str, dict[str, dict[str, Any]]]] = {}
        for local_f, sub_name in ocr_files:
            if sub_name:
                if sub_name not in sub_cache:
                    sub_id = ensure_folder(sub_name, gdrive_bin, parent_id=ocr_cache_id)
                    sub_existing = {c["name"]: c for c in list_folder(sub_id, gdrive_bin)}
                    sub_cache[sub_name] = (sub_id, sub_existing)
                target_id, target_existing = sub_cache[sub_name]
                res = upload_or_update(local_f, target_id, target_existing, gdrive_bin)
                actions.append(f"ocr_cache/{sub_name}/{res}")
                print(f"  [{res}] -> {stock_name}/ocr_cache/{sub_name}/{local_f.name}")
            else:
                res = upload_or_update(local_f, ocr_cache_id, existing_ocr_root, gdrive_bin)
                actions.append(f"ocr_cache/{res}")
                print(f"  [{res}] -> {stock_name}/ocr_cache/{local_f.name}")

    # 3. Push period deliverables
    period = args.period or detect_period(repo_root, args.code)
    if period:
        deliverables = collect_local_deliverables(repo_root, args.code, period)
        if deliverables:
            period_id = ensure_folder(period, gdrive_bin, parent_id=reports_id)
            existing_deliv = {c["name"]: c for c in list_folder(period_id, gdrive_bin)}
            for f in deliverables:
                res = upload_or_update(f, period_id, existing_deliv, gdrive_bin)
                actions.append(f"reports/{period}/{res}")
                print(f"  [{res}] -> {stock_name}/reports/{period}/{f.name}")

    print(f"[sync_gdrive] Push complete for {stock_name}: {len(actions)} file(s) synced.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Sync agy-zhangstock heavy files (PDFs, OCR cache, reports) with Google Drive."
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--status", action="store_true", help="Check gdrive CLI auth and root folder status")
    mode.add_argument("--pull", metavar="CODE", help="Pull OCR cache (and optional raw PDFs) for stock code")
    mode.add_argument("--push", metavar="CODE", help="Push raw PDFs, OCR cache, and deliverables for stock code")

    p.add_argument("--company", help="Company name override (used only when creating a new stock folder)")
    p.add_argument("--period", help="Report period (e.g. 2026Q3, 2026H1); auto-detected if omitted")
    p.add_argument("--include-pdfs", action="store_true", help="Also download raw_pdfs/ during --pull")
    p.add_argument("--force", action="store_true", help="Overwrite existing local files during --pull")
    p.add_argument("--root-name", default=DEFAULT_ROOT_NAME, help=f"Drive root folder name (default: {DEFAULT_ROOT_NAME})")
    p.add_argument("--root-id", help="Explicit Drive root folder ID (overrides search / ZHANG_GDRIVE_ROOT_ID)")
    p.add_argument("--repo-root", default=str(REPO_ROOT), help="Path to agy-zhangstock repo root")
    p.add_argument(
        "--graceful",
        action="store_true",
        default=True,
        help="Exit 0 with warning if gdrive is unavailable/unauthenticated (default: True)",
    )
    p.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if gdrive is unavailable/unauthenticated",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.strict:
        args.graceful = False
    gdrive_bin = find_gdrive_bin()
    if args.status:
        return cmd_status(args, gdrive_bin)
    if args.pull:
        args.code = args.pull.strip()
        return cmd_pull(args, gdrive_bin)
    if args.push:
        args.code = args.push.strip()
        return cmd_push(args, gdrive_bin)
    return 1


if __name__ == "__main__":
    sys.exit(main())
