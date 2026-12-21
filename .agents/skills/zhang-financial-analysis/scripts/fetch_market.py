#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_market.py — 零帳號公開市場行情與同業估值抓取器（無須券商 API／OAuth）

用途
    取代私人券商代理，使用公開 Yahoo Finance（yfinance）獲取最新收市價、總股本、市值、
    52 週高低點、近 1 年與年初至今漲跌幅、PE／PB／股息率及參考匯率，支援港股、A 股、
    美股、英股與新加坡股，開箱即用於本地或 Antigravity 雲端（Remote Agents）。

用法
    uv run --python 3.12 --with yfinance --with truststore \
      python3 scripts/fetch_market.py --symbols 00005,02888,02388,BARC.L,D05.SI
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

try:
    import yfinance as yf
except ImportError:
    sys.exit(
        "[ERROR] 缺少 yfinance，請透過 uv 免污染執行：\n"
        "  uv run --python 3.12 --with yfinance --with truststore "
        "python3 scripts/fetch_market.py --symbols 00005"
    )


def normalize_symbol(raw: str) -> str:
    """將常見 5 位港股（00005 / 09988）或 6 位 A 股（600519 / 600519.SH / 000858）正規化為 Yahoo 代碼。"""
    s = raw.strip().upper()
    if s.startswith("HK."):
        s = s[3:]
    if s.endswith(".SH"):
        return s[:-3] + ".SS"
    if re.fullmatch(r"\d{4,5}", s):
        n = int(s)
        return f"{n:04d}.HK" if n < 10000 else f"{n}.HK"
    if re.fullmatch(r"\d{5}\.HK", s):
        n = int(s.split(".")[0])
        return f"{n:04d}.HK" if n < 10000 else f"{n}.HK"
    if re.fullmatch(r"\d{6}", s):
        if s.startswith(("6", "9")):
            return f"{s}.SS"
        return f"{s}.SZ"
    return s


def safe_round(val: Any, ndigits: int = 4) -> Optional[float]:
    if val is None:
        return None
    try:
        f = float(val)
        if f != f:  # NaN
            return None
        return round(f, ndigits)
    except (TypeError, ValueError):
        return None


def fetch_one(raw_sym: str, fx_rates: Dict[str, Optional[float]]) -> Dict[str, Any]:
    sym = normalize_symbol(raw_sym)
    tk = yf.Ticker(sym)
    info = tk.info or {}
    hist = tk.history(period="1y", auto_adjust=False)

    last_date = None
    last_close = None
    high_52w = None
    low_52w = None
    ytd_pct = None
    ret_1y_pct = None
    ret_3m_pct = None

    if hist is not None and not hist.empty:
        closes = hist["Close"].dropna()
        if not closes.empty:
            last_date = closes.index[-1].strftime("%Y-%m-%d")
            last_close = safe_round(closes.iloc[-1], 4)
            high_52w = safe_round(hist["High"].max(), 4)
            low_52w = safe_round(hist["Low"].min(), 4)
            if len(closes) >= 2:
                ret_1y_pct = safe_round((closes.iloc[-1] / closes.iloc[0] - 1.0) * 100.0, 2)
            if len(closes) >= 63:
                ret_3m_pct = safe_round((closes.iloc[-1] / closes.iloc[-63] - 1.0) * 100.0, 2)
            curr_yr = closes.index[-1].year
            ytd_slice = closes[closes.index.year == curr_yr]
            prev_slice = closes[closes.index.year < curr_yr]
            base = prev_slice.iloc[-1] if not prev_slice.empty else (ytd_slice.iloc[0] if not ytd_slice.empty else None)
            if base is not None and base > 0:
                ytd_pct = safe_round((closes.iloc[-1] / base - 1.0) * 100.0, 2)

    price = last_close or safe_round(info.get("regularMarketPrice") or info.get("currentPrice"), 4)
    quote_ccy = info.get("currency")
    fin_ccy = info.get("financialCurrency") or quote_ccy
    div_rate = safe_round(info.get("trailingAnnualDividendRate") or info.get("dividendRate"), 4)
    # 精確計算 TTM 股息率（處理跨幣種如 USD→HKD、CNY→HKD、GBP→GBp）
    div_yield_pct = None
    if div_rate is not None and price and price > 0:
        scale = None
        if quote_ccy == fin_ccy:
            scale = 1.0
        elif fin_ccy == "GBP" and quote_ccy == "GBp":
            scale = 100.0
        elif fin_ccy == "USD" and quote_ccy == "HKD" and fx_rates.get("HKD=X"):
            scale = fx_rates["HKD=X"]
        elif fin_ccy == "CNY" and quote_ccy == "HKD" and fx_rates.get("HKD=X") and fx_rates.get("CNY=X"):
            scale = fx_rates["HKD=X"] / fx_rates["CNY=X"]
        if scale is not None:
            div_yield_pct = safe_round((div_rate * scale / price) * 100.0, 2)
    if div_yield_pct is None:
        # 新版 yfinance 的 dividendYield 已為百分數（如 0.4 表示 0.4%，不可乘 100）；
        # trailingAnnualDividendYield 則固定為小數（如 0.049 表示 4.9%）。
        trailing_y = info.get("trailingAnnualDividendYield")
        raw_y = info.get("dividendYield")
        if trailing_y is not None and quote_ccy == fin_ccy:
            div_yield_pct = safe_round(trailing_y * 100.0, 2)
        elif raw_y is not None:
            div_yield_pct = safe_round(raw_y, 2)

    return {
        "input": raw_sym,
        "yahoo_symbol": sym,
        "name": info.get("shortName") or info.get("longName"),
        "currency": quote_ccy,
        "financial_currency": fin_ccy,
        "as_of_date": last_date,
        "close_price": price,
        "market_cap": info.get("marketCap"),
        "shares_outstanding": info.get("sharesOutstanding"),
        "pe_ttm": safe_round(info.get("trailingPE"), 2),
        "pe_forward": safe_round(info.get("forwardPE"), 2),
        "pb": safe_round(info.get("priceToBook"), 3),
        "book_value_per_share": safe_round(info.get("bookValue"), 4),
        "dividend_rate_ttm": div_rate,
        "dividend_rate_currency": fin_ccy,
        "dividend_yield_pct": div_yield_pct,
        "high_52w": high_52w or safe_round(info.get("fiftyTwoWeekHigh"), 4),
        "low_52w": low_52w or safe_round(info.get("fiftyTwoWeekLow"), 4),
        "ytd_pct": ytd_pct,
        "ret_3m_pct": ret_3m_pct,
        "ret_1y_pct": ret_1y_pct,
        "beta": safe_round(info.get("beta"), 3),
    }


def fetch_fx(pairs: List[str]) -> Dict[str, Optional[float]]:
    out: Dict[str, Optional[float]] = {}
    for pair in pairs:
        try:
            h = yf.Ticker(pair).history(period="5d")
            if h is not None and not h.empty:
                out[pair] = safe_round(h["Close"].dropna().iloc[-1], 4)
        except Exception:
            out[pair] = None
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="零帳號公開市場行情與同業快照抓取器")
    ap.add_argument("--symbols", required=True, help="逗號分隔代碼，如 00005,02888,02388,BARC.L,D05.SI")
    ap.add_argument("--fx", default="HKD=X,CNY=X", help="選填 Yahoo 匯率代碼（預設 HKD=X,CNY=X）")
    ap.add_argument("--output", default="", help="選填：輸出 JSON 檔案路徑")
    args = ap.parse_args()

    syms = [s.strip() for s in args.symbols.split(",") if s.strip()]
    fx_pairs = [p.strip() for p in args.fx.split(",") if p.strip()]

    fx_rates = fetch_fx(fx_pairs)
    results = []
    errors = []
    for s in syms:
        try:
            results.append(fetch_one(s, fx_rates))
        except Exception as exc:
            errors.append({"input": s, "error": str(exc)})

    payload = {
        "source": "Yahoo Finance (yfinance, public zero-auth)",
        "fetched_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fx_rates": fx_rates,
        "quotes": results,
        "errors": errors,
    }
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.output:
        from pathlib import Path
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(text + "\n", encoding="utf-8")
        print(f"[OK] wrote {out_p} ({len(results)} quotes, {len(errors)} errors)")
    else:
        print(text)


if __name__ == "__main__":
    main()
