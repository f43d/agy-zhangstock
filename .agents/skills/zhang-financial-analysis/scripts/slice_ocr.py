#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
slice_ocr.py — 零上下文膨脹的財報 OCR 索引與精準抽頁工具

用途
    大型年報／銀行財報 OCR 後可達 500KB–1.5MB，直接用 read_file 整份讀進 LLM 會令
    上下文飆破 300K tokens 觸發上游 API 斷流（unexpected EOF / timeout）。
    本腳本提供三個確定性子命令，讓子代理與主代理以 <5K tokens 精準定位並抽取所需頁：
      1. index  <ocr.md>                           — 列出每頁標題目錄
      2. search <ocr.md> --query "詞A|詞B"         — 關鍵詞檢索（回傳頁碼＋摘要）
      3. pages  <ocr.md> --pages 8,12-14           — 僅輸出指定頁碼內容（可寫檔）
"""
import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List

PAGE_RE = re.compile(r"(<!--\s*page\s+(\d+)\s*-->)")


def split_pages(path: Path) -> Dict[int, str]:
    text = path.read_text(encoding="utf-8")
    parts = PAGE_RE.split(text)
    pages: Dict[int, str] = {}
    # split with 2 capturing groups -> [pre, full_tag, num, body, full_tag, num, body, ...]
    for i in range(1, len(parts), 3):
        pnum = int(parts[i + 1])
        body = parts[i + 2].strip()
        pages[pnum] = body
    return pages


def parse_page_spec(spec: str) -> List[int]:
    out = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            out.update(range(int(a), int(b) + 1))
        else:
            out.add(int(part))
    return sorted(out)


def cmd_index(pages: Dict[int, str], max_lines: int) -> None:
    shown = 0
    for pnum in sorted(pages):
        hdrs = [
            ln.strip().lstrip("#").strip()
            for ln in pages[pnum].splitlines()
            if ln.strip().startswith("#")
        ]
        summary = " | ".join(hdrs[:3]) if hdrs else (pages[pnum].splitlines()[0][:80] if pages[pnum] else "")
        print(f"p.{pnum:4d}: {summary[:120]}")
        shown += 1
        if shown >= max_lines:
            print(f"... (共 {len(pages)} 頁，已達 --max-lines {max_lines} 上限)")
            break


def cmd_search(pages: Dict[int, str], query: str, max_hits: int) -> None:
    pat = re.compile(query, re.IGNORECASE)
    hits = 0
    for pnum in sorted(pages):
        body = pages[pnum]
        m = pat.search(body)
        if not m:
            continue
        start = max(0, m.start() - 40)
        end = min(len(body), m.end() + 100)
        snip = body[start:end].replace("\n", " ")
        print(f"p.{pnum:4d}: ...{snip}...")
        hits += 1
        if hits >= max_hits:
            print(f"... (已達 --max-hits {max_hits} 上限，請縮小 --query)")
            break
    if hits == 0:
        print(f"[INFO] 查無匹配：{query}")


def cmd_pages(pages: Dict[int, str], spec: str, max_chars: int, out_file: str) -> None:
    wanted = parse_page_spec(spec)
    chunks = []
    missing = []
    for pnum in wanted:
        if pnum in pages:
            chunks.append(f"<!-- page {pnum} -->\n{pages[pnum]}")
        else:
            missing.append(pnum)
    text = "\n\n".join(chunks)
    if out_file:
        Path(out_file).write_text(text + "\n", encoding="utf-8")
        print(f"[OK] 已寫入 {out_file}（{len(wanted) - len(missing)} 頁，{len(text)} 字元）")
        if missing:
            print(f"[WARN] 缺少頁碼：{missing}")
        return
    if len(text) > max_chars:
        print(text[:max_chars])
        print(f"\n[TRUNCATED] 總計 {len(text)} 字元，超過 --max-chars {max_chars}；請縮小 --pages 或加 --out")
    else:
        print(text)
    if missing:
        print(f"\n[WARN] 缺少頁碼：{missing}", file=sys.stderr)


def main() -> None:
    ap = argparse.ArgumentParser(description="財報 OCR 零膨脹索引與抽頁工具")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index", help="列出每頁標題索引")
    p_idx.add_argument("file")
    p_idx.add_argument("--max-lines", type=int, default=120)

    p_sea = sub.add_parser("search", help="以正則檢索頁碼與摘要")
    p_sea.add_argument("file")
    p_sea.add_argument("--query", required=True)
    p_sea.add_argument("--max-hits", type=int, default=40)

    p_pg = sub.add_parser("pages", help="抽出指定頁碼內容")
    p_pg.add_argument("file")
    p_pg.add_argument("--pages", required=True, help="如 8,12-14,52")
    p_pg.add_argument("--max-chars", type=int, default=24000)
    p_pg.add_argument("--out", default="", help="選填：寫入指定檔案而非輸出至 stdout")

    args = ap.parse_args()
    path = Path(args.file)
    if not path.is_file():
        sys.exit(f"[ERROR] 檔案不存在：{path}")
    pages = split_pages(path)
    if args.cmd == "index":
        cmd_index(pages, args.max_lines)
    elif args.cmd == "search":
        cmd_search(pages, args.query, args.max_hits)
    elif args.cmd == "pages":
        cmd_pages(pages, args.pages, args.max_chars, args.out)


if __name__ == "__main__":
    main()
