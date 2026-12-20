#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
migrate_legacy.py — 把舊版（模型自寫 HTML/CSS）報告遷移到 v1.1 統一主題。
只換皮、不動內容：替換 <style>、清 inline 硬編色、統一圖表層（SVG／字體／色序／關動畫）。
用法：python3 migrate_legacy.py old.html [new.html] [--pdf]
"""
import os, re, shutil, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
THEME = SKILL / "assets/theme.css"


def resolve_chromium() -> Path:
    """跨平台解析 Chromium 路徑：$CHROME_BIN → Playwright 快取 → macOS Chrome → Linux 原路徑。"""
    env_bin = os.environ.get("CHROME_BIN", "").strip()
    if env_bin:
        p = Path(env_bin).expanduser()
        if p.is_file():
            return p
    for root in (
        Path.home() / "Library/Caches/ms-playwright",
        Path.home() / ".cache/ms-playwright",
    ):
        if not root.is_dir():
            continue
        for pat in (
            "chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell",
            "chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium",
            "chromium-*/chrome-linux*/chrome",
        ):
            for h in sorted(root.glob(pat), reverse=True):
                if h.is_file():
                    return h
    for mac_p in (
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    ):
        if mac_p.is_file():
            return mac_p
    for lin_p in (
        Path.home() / ".cache/ms-playwright/chromium_headless_shell-1259/chrome-headless-shell-linux64/chrome-headless-shell",
        Path.home() / ".cache/ms-playwright/chromium-1259/chrome-linux64/chrome",
    ):
        if lin_p.is_file():
            return lin_p
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return Path(found)
    raise SystemExit("[ERROR] 找不到 Chromium；請設 CHROME_BIN 或安裝 Google Chrome / playwright chromium")

LEGACY_CSS = """
/* ===== legacy class map（僅供舊報告遷移）===== */
.sec{display:block;border-left:0;padding-left:0;margin:var(--s5) 0 var(--s2);gap:0}
.secno{display:block;background:none;color:var(--brand);padding:0;border-radius:0;
       font-size:calc(var(--fs-eyebrow)*1pt);letter-spacing:.10em;font-weight:700;margin-bottom:.8mm}
.sec-tag{display:none}
.lead{font-size:calc((var(--fs-body) - .2)*1pt);color:var(--muted);margin:0 0 var(--s2)}
.chapter{margin-top:0;break-before:auto}
.tblwrap{border:0;border-radius:0;margin:var(--s2) 0 var(--s3);overflow:visible}
.tblwrap table{font-size:calc(var(--fs-table)*1pt);table-layout:auto}
.tblwrap th,.tblwrap td{padding:1.1mm 1.5mm;white-space:normal}
.infobox{border:1px solid var(--rule);border-radius:2px;background:var(--tint);
         padding:var(--s3);margin:var(--s3) 0}
.kpi-grid{grid-template-columns:repeat(3,1fr);gap:var(--s2)}
.kpi{background:#fff;border:1px solid var(--rule);border-top:0;border-radius:2px;padding:var(--s2)}
.kpi .k-label{display:block;font-size:calc(var(--fs-kpi-l)*1pt);color:var(--muted);justify-content:flex-start}
.kpi .k-peri{font-size:calc((var(--fs-cap) - .4)*1pt);color:var(--muted)}
.kpi .k-val{font-size:calc(var(--fs-kpi-v)*1pt);letter-spacing:0;margin-top:.6mm}
.kpi .k-unit{font-size:calc(var(--fs-cap)*1pt);color:var(--muted);margin-left:.9mm}
.kpi .k-note{font-size:calc((var(--fs-cap) - .4)*1pt);color:var(--muted);margin-top:.6mm}
.kpi .k-chip{border-radius:2px;font-size:calc((var(--fs-cap) - .4)*1pt);padding:0 1.5mm;font-weight:700}
.kpi .k-chip.up{background:var(--tint-pos);color:var(--pos)}
.kpi .k-chip.dn{background:var(--tint-neg);color:var(--neg)}
.kpi .k-chip.wt{background:var(--tint-warn);color:var(--warn)}
.hero{border-radius:2px;border-top:3pt solid var(--brand);background:#fff;
      grid-template-columns:1fr;gap:0;padding:var(--s4)}
.hero .meta,.hero .subtitle{font-size:calc(var(--fs-sub)*1pt);color:var(--muted)}
.rating{flex-direction:row;align-items:baseline;gap:2mm;text-align:left}
.rating .grade{font-size:calc((var(--fs-body) + 1.2)*1pt);font-weight:700}
.rating .rnote{max-width:none;font-size:calc((var(--fs-cap) - .2)*1pt);color:var(--muted)}
.chip{border-radius:2px;border:1px solid var(--rule);background:#fff;color:var(--muted);
      padding:0 2mm;font-size:calc((var(--fs-cap) - .2)*1pt)}
.chip.g{border-color:#C6E4CF;background:var(--tint-pos);color:var(--pos)}
.chip.o{border-color:#F2D3B3;background:var(--tint-warn);color:var(--warn)}
.chip.r{border-color:#F0C6C1;background:var(--tint-neg);color:var(--neg)}
.num.pos{color:var(--pos);font-weight:700}
.num.neg{color:var(--neg);font-weight:700}
.callout{border-left:3pt solid var(--brand);background:var(--tint);
         padding:var(--s2) var(--s3);margin:var(--s3) 0;border-radius:0 2px 2px 0}
.verdict{border-left:3pt solid var(--brand);background:var(--tint);
         padding:var(--s3);margin:var(--s3) 0;border-radius:0 2px 2px 0}
.gauge-card{border:1px solid var(--rule);border-radius:2px;background:#fff;padding:var(--s3)}
/* 舊版圖表高度由 migrate 從舊 CSS 自動繼承（見下方程式） */
/* 舊版 hero 內的「評級大卡」不是徽章，取消實心色 */
.hero .rating{background:none;color:inherit;padding:0;border-radius:0;
              display:flex;flex-direction:column;align-items:center;gap:1mm}
.hero .rating .grade{color:var(--ink);font-size:calc((var(--fs-body) + .8)*1pt)}
.hero .rating .rnote{color:var(--muted)}
.hero .rating svg{width:82px;height:82px}
/* 螢幕用的導覽與按鈕，列印一律隱藏 */
.topnav,.no-print,.btn-print,nav.topnav{display:none !important}
"""

# 圖表層統一：SVG、CJK 字體、固定色序、關動畫（不改 series 自訂色，保留語義）
CHART_SHIM = """
<script>
/* zhang-theme v1.1 · chart layer normalization（SVG／CJK／色序／關動畫） */
(function(){
  if(!window.echarts || window.__zhangShim) return; window.__zhangShim = true;
  var FONT = "'Noto Sans CJK TC','Noto Sans TC',sans-serif";
  var PAL  = ["#1A73E8","#12B5CB","#FA903E","#1E8E3E","#D93025","#9AA0A6"];
  var orig = echarts.init;
  echarts.init = function(el, theme, opts){
    opts = opts || {}; opts.renderer = 'svg';
    var c = orig.call(echarts, el, theme, opts);
    var so = c.setOption.bind(c);
    c.setOption = function(o, notMerge, lazy){
      o = o || {};
      if(o.animation === undefined) o.animation = false; else o.animation = false;
      o.textStyle = Object.assign({fontFamily:FONT}, o.textStyle || {});
      if(!o.color || !o.color.length) o.color = PAL;
      return so(o, notMerge, lazy);
    };
    return c;
  };
})();
</script>
"""


ZH = [("9M 2026","2026 首九個月"),("9M 2025","2025 首九個月"),
      ("Q3-2026 單季","2026 第三季"),("Q3 2026","2026 第三季"),
      ("H1 2026","2026 上半年"),("H1 2025","2025 上半年"),("H1'26","2026 上半年"),
      ("H1'25","2025 上半年"),("FY2026","2026 全年"),("FY2025","2025 全年"),
      ("FY2024","2024 全年")]

def zh_dates(h):
    """表格欄頭與圖表軸標籤改中文年月（標準 §5.4）；不動正文專有名詞"""
    for a, b in ZH:
        h = h.replace(f">{a}<", f">{b}<")          # <th>FY2025</th>
        h = h.replace(f"'{a}'", f"'{b}'")          # JS 軸標籤
        h = h.replace(f'"{a}"', f'"{b}"')
    return h

COLOURISH = re.compile(r"(?:^|;)\s*(?:color|background|background-color|border|border-[a-z]+|"
                       r"font-size|font-weight|box-shadow|border-radius)\s*:", re.I)


def strip_inline(html_text):
    """移除會與主題打架的 inline style（保留 layout 類）"""
    def repl(m):
        val = m.group(1)
        return '' if COLOURISH.search(';' + val) else m.group(0)
    return re.sub(r'style="([^"]*)"', repl, html_text)


def inject_shim(html_text):
    if "__zhangShim" in html_text:
        return html_text
    for anchor in ('function mk(', 'var CHARTS=', 'echarts.init('):
        i = html_text.find(anchor)
        if i != -1:
            # 插在所在 <script> 區塊的開頭之前
            j = html_text.rfind('<script', 0, i)
            if j == -1:
                j = i
            return html_text[:j] + CHART_SHIM + html_text[j:]
    return html_text


def migrate(path, out=None, do_pdf=False):
    src = Path(path)
    h = src.read_text(encoding="utf-8")
    # 先把舊版圖表高度規則抓出來（換皮後需沿用，否則 echarts 幾何錯位）
    old_css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", h, flags=re.S))
    chart_h = re.findall(r"\.chart[\w\-]*\s*\{[^}]*height:\s*\d+px[^}]*\}", old_css)
    if chart_h:
        css = THEME.read_text(encoding="utf-8") + "\n" + LEGACY_CSS + "\n/* 繼承自舊版 */\n" + "\n".join(chart_h) + "\n"
    else:
        css = THEME.read_text(encoding="utf-8") + "\n" + LEGACY_CSS + "\n.chart{width:100%;height:340px}\n"

    blocks = re.findall(r"<style[^>]*>.*?</style>", h, flags=re.S)
    if blocks:
        h = h.replace(blocks[0], "<style>\n" + css + "\n</style>", 1)
        for b in blocks[1:]:
            h = h.replace(b, "", 1)
    # 去掉外部字體與 CDN 依賴，改為自包含
    h = re.sub(r'<link[^>]*fonts\.googleapis[^>]*>', "", h)
    h = re.sub(r'<link[^>]*fonts\.gstatic[^>]*>', "", h)
    # 圖表庫維持原有 <script> 載入（內嵌會與舊版 bundle 衝突，且列印時有網路）
    h = strip_inline(h)
    h = inject_shim(h)
    h = zh_dates(h)
    out = Path(out or str(src.with_name(src.stem + "_v11.html")))
    out.write_text(h, encoding="utf-8")
    print(f"[OK] {out}  ({len(h)/1024:.0f} KB)")
    if do_pdf:
        pdf = out.with_suffix(".pdf")
        chrome = resolve_chromium()
        env = dict(os.environ)
        if sys.platform.startswith("linux"):
            libs = Path.home() / ".chromium-libs/usr/lib/x86_64-linux-gnu"
            if libs.is_dir():
                env["LD_LIBRARY_PATH"] = str(libs) + ":" + env.get("LD_LIBRARY_PATH", "")
        cmd = [str(chrome)]
        if "headless-shell" not in chrome.name:
            cmd.append("--headless")
        cmd.extend(["--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                    "--virtual-time-budget=20000", out.resolve().as_uri()])
        subprocess.run(cmd, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[OK] {pdf}  ({pdf.stat().st_size/1024/1024:.2f} MB)")
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pdf = "--pdf" in sys.argv
    if not args:
        print(__doc__); sys.exit(1)
    migrate(args[0], args[1] if len(args) > 1 else None, pdf)