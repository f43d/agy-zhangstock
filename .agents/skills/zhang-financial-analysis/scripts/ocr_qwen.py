#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ocr_qwen.py — 阿里百煉 Qwen3.5-OCR 財報 PDF → Markdown（D7 首選，零心算、全頁碼溯源）

用途
    以 pypdfium2 將財報 PDF 逐頁渲染為高清晰 JPEG，並行調用阿里百煉 OpenAI 相容
    chat/completions 介面（預設模型 qwen3.5-ocr），輸出帶 `<!-- page N -->` 頁碼標記與
    標準 Markdown 表格的單一 Markdown 檔案。

用法
    # 全本解析（透過 uv 免污染系統 Python；macOS 自動注入系統 Keychain TLS）
    uv run --python 3.12 --with pypdfium2 --with pillow --with truststore \
      python3 scripts/ocr_qwen.py --input report.pdf --output workspace/report_ocr.md

    # 指定頁碼範圍（1-indexed，逗號與連字號混合，適合精準抽三表與關鍵附註）
    uv run --python 3.12 --with pypdfium2 --with pillow --with truststore \
      python3 scripts/ocr_qwen.py --input report.pdf --output workspace/tables.md \
      --pages 5-10,28-35 --workers 8

憑證與端點（均不寫入倉庫、不進 git、不出現在對話日誌）
    - API Key：環境變數 DASHSCOPE_API_KEY → ~/.secrets/dashscope_api_key（chmod 600）
    - Base URL：--base-url → 環境變數 DASHSCOPE_BASE_URL → ~/.secrets/dashscope_base_url
      → 預設 https://dashscope.aliyuncs.com/compatible-mode/v1

退出碼: 0 成功；1 配置/網絡/輸入錯誤；2 API 拒絕或頁面失敗。
"""
import argparse
import base64
import concurrent.futures
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import List, Optional, Tuple

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

try:
    import pypdfium2 as pdfium
    from PIL import Image
except ImportError as exc:
    sys.exit(
        f"[ERROR] 缺少依賴（{exc.name}），請透過 uv 執行：\n"
        "  uv run --python 3.12 --with pypdfium2 --with pillow --with truststore "
        "python3 scripts/ocr_qwen.py --input <pdf> --output <md>"
    )

DEFAULT_MODEL = "qwen3.5-ocr"
DEFAULT_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MIN_PIXELS = 32 * 32 * 3       # 3,072（qwen3.5-ocr 官方最小像素下限）
DEFAULT_MAX_PIXELS = 32 * 32 * 2560  # 2,621,440（約 2,560 視覺 tokens/頁，兼顧小字清晰度與成本）

# Qwen-OCR 固定使用內建 System Message，所有指令必須置於 User Message
OCR_PROMPT = (
    "請精準提取本頁所有文字與表格並輸出為乾淨的 Markdown：\n"
    "1. 所有表格一律使用標準 Markdown 表格（| ... |），嚴格保持原欄列對齊與完整表頭。\n"
    "2. 嚴格保留原始數字、逗號、小數點、百分號與代表負數的括號（如 (1,234,567)），"
    "嚴禁改寫、四捨五入、省略或推測任何數字。\n"
    "3. 保留原始繁體／簡體文字與附註編號，不要添加任何額外說明、前言或結語。"
)


def load_key() -> str:
    """DASHSCOPE_API_KEY 環境變數優先，fallback ~/.secrets/dashscope_api_key。"""
    key = os.environ.get("DASHSCOPE_API_KEY", "").strip()
    if key:
        return key
    p = Path.home() / ".secrets" / "dashscope_api_key"
    if p.is_file():
        val = p.read_text(encoding="utf-8").strip()
        if val:
            return val
    sys.exit(
        "[ERROR] 未找到 DashScope API key：請設定環境變數 DASHSCOPE_API_KEY，"
        "或寫入 ~/.secrets/dashscope_api_key（chmod 600）"
    )


def load_base_url(cli_url: Optional[str]) -> str:
    if cli_url and cli_url.strip():
        return cli_url.strip().rstrip("/")
    env_url = os.environ.get("DASHSCOPE_BASE_URL", "").strip()
    if env_url:
        return env_url.rstrip("/")
    p = Path.home() / ".secrets" / "dashscope_base_url"
    if p.is_file():
        val = p.read_text(encoding="utf-8").strip()
        if val:
            return val.rstrip("/")
    return DEFAULT_BASE_URL


def parse_pages(spec: Optional[str], total_pages: int) -> List[int]:
    """解析 1-indexed 頁碼範圍（如 '1-5,10,173-181'），回傳排序去重的 1-indexed 頁碼列表。"""
    if not spec:
        return list(range(1, total_pages + 1))
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a_s, b_s = part.split("-", 1)
            a, b = int(a_s.strip()), int(b_s.strip())
            if a < 1 or b < a or b > total_pages:
                sys.exit(f"[ERROR] 頁碼範圍無效：{part}（總頁數 {total_pages}）")
            pages.update(range(a, b + 1))
        else:
            n = int(part)
            if n < 1 or n > total_pages:
                sys.exit(f"[ERROR] 頁碼超出範圍：{n}（總頁數 {total_pages}）")
            pages.add(n)
    return sorted(pages)


def render_page_b64(doc: "pdfium.PdfDocument", page_num: int, dpi: int) -> str:
    """在主執行緒將單頁 PDF（1-indexed）轉為 JPEG base64 字串。
    PDFium C++ 在 macOS/Apple Silicon 具 thread-local 狀態，跨執行緒存取會觸發 SIGSEGV (139)，
    因此必須嚴格只在主執行緒呼叫本函式，切勿丟進 ThreadPoolExecutor。
    """
    page = doc[page_num - 1]
    bitmap = page.render(scale=dpi / 72.0)
    pil_img = bitmap.to_pil()
    bitmap.close()
    page.close()
    if pil_img.mode != "RGB":
        pil_img = pil_img.convert("RGB")
    buf = io.BytesIO()
    pil_img.save(buf, format="JPEG", quality=88, optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def call_qwen_ocr(
    endpoint: str,
    key: str,
    model: str,
    b64_jpeg: str,
    max_pixels: int,
    retries: int = 5,
) -> Tuple[str, int, int]:
    """呼叫 OpenAI 相容 chat/completions 介面，回傳 (markdown_text, prompt_tokens, completion_tokens)。"""
    payload = {
        "model": model,
        "temperature": 0,
        "max_tokens": 16384,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{b64_jpeg}"},
                        "min_pixels": MIN_PIXELS,
                        "max_pixels": max_pixels,
                    },
                    {"type": "text", "text": OCR_PROMPT},
                ],
            }
        ],
    }
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    url = f"{endpoint}/chat/completions"

    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "User-Agent": "agy-zhangstock-ocr/1.1",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                resp = json.loads(r.read().decode("utf-8"))
            choices = resp.get("choices") or []
            if not choices:
                raise RuntimeError(f"API 回應無 choices：{str(resp)[:200]}")
            content = (choices[0].get("message") or {}).get("content") or ""
            usage = resp.get("usage") or {}
            return (
                content.strip(),
                int(usage.get("prompt_tokens") or 0),
                int(usage.get("completion_tokens") or 0),
            )
        except urllib.error.HTTPError as e:
            err_body = e.read()[:300].decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(min(20.0, 1.5 * (2 ** attempt)))
                continue
            raise RuntimeError(f"HTTP {e.code}：{err_body}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < retries:
                time.sleep(min(20.0, 1.5 * (2 ** attempt)))
                continue
            raise RuntimeError(f"網絡錯誤：{e}") from e
    raise RuntimeError("重試耗盡")


def ocr_rendered_page(
    page_num: int,
    b64_jpeg: str,
    endpoint: str,
    key: str,
    model: str,
    max_pixels: int,
) -> Tuple[int, str, int, int]:
    md, ptok, ctok = call_qwen_ocr(endpoint, key, model, b64_jpeg, max_pixels)
    return page_num, md, ptok, ctok


def load_cache(cache_path: Path, allowed_pages: Optional[set] = None) -> Tuple[dict, int, int]:
    """載入斷點續傳快取（<output>.cache.jsonl），僅累計本次 --pages 範圍內之 token。"""
    results = {}
    ptok = 0
    ctok = 0
    if not cache_path.is_file():
        return results, ptok, ctok
    for ln in cache_path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        try:
            row = json.loads(ln)
            pg = int(row["page"])
            if allowed_pages is not None and pg not in allowed_pages:
                continue
            if pg not in results:
                ptok += int(row.get("ptok", 0))
                ctok += int(row.get("ctok", 0))
            results[pg] = row["md"]
        except Exception:
            continue
    return results, ptok, ctok


def main() -> None:
    ap = argparse.ArgumentParser(description="阿里百煉 Qwen3.5-OCR 財報 PDF → Markdown")
    ap.add_argument("--input", required=True, help="PDF 路徑")
    ap.add_argument("--output", required=True, help="輸出 Markdown 路徑")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"模型 ID（預設 {DEFAULT_MODEL}）")
    ap.add_argument("--pages", default=None, help="選填 1-indexed 頁碼（如 5-10,28-35）；省略則全本")
    ap.add_argument("--dpi", type=int, default=150, help="渲染解析度 DPI（預設 150）")
    ap.add_argument("--workers", type=int, default=8, help="並行 HTTP 線程數（預設 8）")
    ap.add_argument("--batch-size", type=int, default=16, help="主執行緒每批預渲染頁數（預設 16，控制記憶體）")
    ap.add_argument("--max-pixels", type=int, default=DEFAULT_MAX_PIXELS, help="單圖最大像素上限")
    ap.add_argument("--base-url", default=None, help="覆寫百煉 OpenAI 相容 Base URL")
    ap.add_argument("--no-resume", action="store_true", help="忽略舊斷點快取重新解析")
    args = ap.parse_args()

    pdf_path = Path(args.input).expanduser()
    if not pdf_path.is_file():
        sys.exit(f"[ERROR] 檔案不存在：{pdf_path}")

    key = load_key()
    endpoint = load_base_url(args.base_url)

    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path = out_path.with_suffix(out_path.suffix + ".cache.jsonl")
    if args.no_resume and cache_path.is_file():
        cache_path.unlink()

    doc = pdfium.PdfDocument(str(pdf_path))
    total_pages = len(doc)
    page_list = parse_pages(args.pages, total_pages)

    t0 = time.time()
    results, total_ptok, total_ctok = load_cache(cache_path, set(page_list))
    pending = [pg for pg in page_list if pg not in results]
    errors = []
    batch_sz = max(1, args.batch_size)

    try:
        for start in range(0, len(pending), batch_sz):
            batch = pending[start : start + batch_sz]
            # 嚴格在主執行緒渲染本批影像，徹底杜絕 PDFium 跨執行緒 SIGSEGV
            rendered = [(pg, render_page_b64(doc, pg, args.dpi)) for pg in batch]
            with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
                futs = {
                    pool.submit(
                        ocr_rendered_page,
                        pg,
                        b64,
                        endpoint,
                        key,
                        args.model,
                        args.max_pixels,
                    ): pg
                    for pg, b64 in rendered
                }
                with cache_path.open("a", encoding="utf-8") as cf:
                    for fut in concurrent.futures.as_completed(futs):
                        pg = futs[fut]
                        try:
                            pnum, md, ptok, ctok = fut.result()
                            results[pnum] = md
                            total_ptok += ptok
                            total_ctok += ctok
                            cf.write(json.dumps({"page": pnum, "md": md, "ptok": ptok, "ctok": ctok}, ensure_ascii=False) + "\n")
                        except Exception as exc:
                            errors.append((pg, str(exc)))
    finally:
        doc.close()

    if errors:
        errors.sort()
        msg = "; ".join(f"p.{pg}: {e}" for pg, e in errors[:5])
        print(
            f"[ERROR] {len(errors)} 頁解析失敗（已完成 {len(results)} 頁已寫入快取，重跑即可續傳）：{msg}",
            file=sys.stderr,
        )
        sys.exit(2)

    out_chunks: List[str] = []
    for pg in page_list:
        out_chunks.append(f"<!-- page {pg} -->")
        out_chunks.append(results[pg])

    final_text = "\n\n".join(out_chunks) + "\n"
    out_path.write_text(final_text, encoding="utf-8")
    if cache_path.is_file():
        cache_path.unlink()

    # 北京地域 qwen3.5-ocr 參考牌價：輸入 ¥0.5/1M、輸出 ¥2.0/1M
    est_rmb = (total_ptok * 0.5 + total_ctok * 2.0) / 1_000_000
    summary = {
        "source": str(pdf_path),
        "output": str(out_path),
        "model": args.model,
        "pages_processed": len(page_list),
        "total_pdf_pages": total_pages,
        "prompt_tokens": total_ptok,
        "completion_tokens": total_ctok,
        "total_tokens": total_ptok + total_ctok,
        "est_cost_rmb": round(est_rmb, 4),
        "chars": len(final_text),
        "elapsed_sec": round(time.time() - t0, 2),
    }
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
