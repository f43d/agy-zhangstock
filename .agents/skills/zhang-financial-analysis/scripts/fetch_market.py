#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_market.py — 零帳號公開市場行情、10Y 無風險利率與確定性同業估值分位抓取器

用途
    取代私人券商代理，使用公開 Yahoo Finance（優先 yfinance，若系統環境無 yfinance 則自動降級
    至純標準庫 Yahoo Finance v8 Chart API）獲取最新收市價、總股本、市值、52 週高低點、近 1 年與
    年初至今漲跌幅、PE／Forward PE／PB／EV-EBITDA（銀行業自動禁用）／股息率／營業利潤率／ROE、
    10 年期美債殖利率（^TNX）與股息率利差（Dividend Yield − 10Y Rf），並於指定 --peers 時在
    Python 端確定性計算同業中位數與標的百分位排名（零心算）。

用法
    uv run --python 3.12 --with yfinance --with truststore \
      python3 scripts/fetch_market.py --symbols 00005 --peers 02888,02388,BARC.L,D05.SI \
      --sector bank --output workspace/00005/market_quotes.json
"""
import argparse
import json
import re
import statistics
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

try:
    import yfinance as yf
except ImportError:
    yf = None  # 允許單元測試或無 yfinance 環境使用純標準庫 Yahoo v8 回退

PEER_METRICS: Tuple[str, ...] = (
    "pe_ttm",
    "pe_forward",
    "pb",
    "ev_ebitda",
    "dividend_yield_pct",
    "operating_margin_pct",
    "roe_pct",
    "ret_1y_pct",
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


def normalize_tnx_yield(raw_val: Any) -> Optional[float]:
    """兼容 ^TNX 兩種回傳口徑：若為 ×10 指數點（>20，如 50.11）則除以 10；若已為百分比（如 5.011）則直接取用。"""
    v = safe_round(raw_val, 4)
    if v is None:
        return None
    if v > 20.0:
        return round(v / 10.0, 3)
    return round(v, 3)


def is_bank_sector(sector_arg: str, info: Optional[Dict[str, Any]] = None) -> bool:
    """依 --sector 參數或 Yahoo 行業元資料判定是否為銀行業（決定是否禁用 EV/EBITDA）。"""
    s = (sector_arg or "").strip().lower()
    if s and s != "auto":
        return any(k in s for k in ("bank", "銀行", "银行"))
    if info:
        ind = str(info.get("industry") or "").lower()
        sec = str(info.get("sector") or "").lower()
        if "bank" in ind or "銀行" in ind or "银行" in ind:
            return True
        if "financial" in sec and "bank" in ind:
            return True
    return False


def compute_median(values: List[float]) -> Optional[float]:
    if not values:
        return None
    return round(float(statistics.median(values)), 3)


def compute_percentile(target_val: Optional[float], peer_vals: List[float]) -> Optional[float]:
    """確定性計算標的於 [target] + valid_peers 中的含端點中位秩百分位（0.0–100.0）。"""
    if target_val is None or not peer_vals:
        return None
    all_vals = [float(target_val)] + [float(v) for v in peer_vals]
    n = len(all_vals)
    if n < 2:
        return None
    t = float(target_val)
    below = sum(1 for v in all_vals if v < t)
    equal = sum(1 for v in all_vals if v == t)
    pct = ((below + 0.5 * (equal - 1)) / (n - 1)) * 100.0
    return round(pct, 1)


def compute_dividend_spread(
    div_yield_pct: Optional[float], rf_10y_pct: Optional[float]
) -> Dict[str, Optional[float]]:
    """確定性計算股息率相對於 10 年期無風險利率之利差（百分點與基點）。"""
    spread_pct = None
    spread_bps = None
    if div_yield_pct is not None and rf_10y_pct is not None:
        diff = float(div_yield_pct) - float(rf_10y_pct)
        spread_pct = round(diff, 2)
        spread_bps = round(diff * 100.0, 1)
    return {
        "target_dividend_yield_pct": safe_round(div_yield_pct, 2),
        "rf_10y_pct": safe_round(rf_10y_pct, 3),
        "dividend_yield_spread_pct": spread_pct,
        "dividend_yield_spread_bps": spread_bps,
    }


def compute_peer_stats(
    target: Dict[str, Any],
    peers: List[Dict[str, Any]],
    is_bank: bool = False,
) -> Dict[str, Any]:
    """確定性計算同業中位數、標的相對中位數偏離（%）與標的百分位排名（0–100）。"""
    metrics_out: Dict[str, Any] = {}
    for m in PEER_METRICS:
        if m == "ev_ebitda" and is_bank:
            metrics_out[m] = {
                "disabled": True,
                "disabled_reason": "銀行業禁用 EV/EBITDA（依 industry-matrix.md 改用 P/TBV、ROTCE、NIM、CET1）",
                "target_value": None,
                "peer_median": None,
                "peer_count": 0,
                "target_vs_median_pct": None,
                "target_percentile": None,
            }
            continue
        t_val = safe_round(target.get(m), 3)
        p_vals = [float(p[m]) for p in peers if p.get(m) is not None]
        med = compute_median(p_vals)
        vs_med = None
        if t_val is not None and med is not None and abs(med) > 1e-9:
            vs_med = round((t_val / med - 1.0) * 100.0, 2)
        pct = compute_percentile(t_val, p_vals)
        metrics_out[m] = {
            "disabled": False,
            "target_value": t_val,
            "peer_median": med,
            "peer_count": len(p_vals),
            "target_vs_median_pct": vs_med,
            "target_percentile": pct,
        }
    return {
        "target_symbol": target.get("yahoo_symbol") or target.get("input"),
        "peer_symbols": [p.get("yahoo_symbol") or p.get("input") for p in peers],
        "is_bank": is_bank,
        "percentile_method": "inclusive_midrank_over_target_plus_peers",
        "metrics": metrics_out,
    }


def _fetch_yahoo_v8_chart(sym: str, range_str: str = "1y") -> Dict[str, Any]:
    enc = urllib.parse.quote(sym, safe="")
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{enc}?range={range_str}&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=12) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    res = (data.get("chart") or {}).get("result")
    if not res:
        raise RuntimeError(f"Empty Yahoo v8 chart response for {sym}")
    return res[0]


def _compute_div_yield(
    div_rate: Optional[float],
    price: Optional[float],
    quote_ccy: Optional[str],
    fin_ccy: Optional[str],
    fx_rates: Dict[str, Optional[float]],
) -> Optional[float]:
    if div_rate is None or not price or price <= 0:
        return None
    scale = None
    if quote_ccy == fin_ccy:
        scale = 1.0
    elif fin_ccy == "GBP" and quote_ccy == "GBp":
        scale = 100.0
    elif fin_ccy == "USD" and quote_ccy == "HKD" and fx_rates.get("HKD=X"):
        scale = fx_rates["HKD=X"]
    elif fin_ccy == "CNY" and quote_ccy == "HKD" and fx_rates.get("HKD=X") and fx_rates.get("CNY=X"):
        scale = fx_rates["HKD=X"] / fx_rates["CNY=X"]
    if scale is None:
        return None
    return safe_round((div_rate * scale / price) * 100.0, 2)


def _fetch_one_v8_stdlib(
    raw_sym: str,
    fx_rates: Dict[str, Optional[float]],
    sector_arg: str = "auto",
    seed: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """純標準庫 Yahoo Finance v8 Chart 回退：抓取最新收市與 1 年歷史，並可依既有快照確定性重算最新倍數。"""
    sym = normalize_symbol(raw_sym)
    chart = _fetch_yahoo_v8_chart(sym, range_str="1y")
    meta = chart.get("meta") or {}
    timestamps = chart.get("timestamp") or []
    quote_arr = ((chart.get("indicators") or {}).get("quote") or [{}])[0]
    raw_closes = quote_arr.get("close") or []
    raw_highs = quote_arr.get("high") or []
    raw_lows = quote_arr.get("low") or []

    pairs = [
        (datetime.fromtimestamp(ts, tz=timezone.utc), float(c))
        for ts, c in zip(timestamps, raw_closes)
        if c is not None
    ]
    last_date = None
    last_close = None
    high_52w = safe_round(meta.get("fiftyTwoWeekHigh"), 4)
    low_52w = safe_round(meta.get("fiftyTwoWeekLow"), 4)
    ytd_pct = None
    ret_1y_pct = None
    ret_3m_pct = None

    if pairs:
        last_dt, last_c = pairs[-1]
        last_date = last_dt.strftime("%Y-%m-%d")
        last_close = safe_round(last_c, 4)
        valid_h = [float(x) for x in raw_highs if x is not None]
        valid_l = [float(x) for x in raw_lows if x is not None]
        if valid_h:
            high_52w = safe_round(max(valid_h), 4)
        if valid_l:
            low_52w = safe_round(min(valid_l), 4)
        if len(pairs) >= 2 and pairs[0][1] > 0:
            ret_1y_pct = safe_round((last_c / pairs[0][1] - 1.0) * 100.0, 2)
        if len(pairs) >= 63 and pairs[-63][1] > 0:
            ret_3m_pct = safe_round((last_c / pairs[-63][1] - 1.0) * 100.0, 2)
        curr_yr = last_dt.year
        prev_yr_vals = [c for dt, c in pairs if dt.year < curr_yr]
        curr_yr_vals = [c for dt, c in pairs if dt.year == curr_yr]
        base = prev_yr_vals[-1] if prev_yr_vals else (curr_yr_vals[0] if curr_yr_vals else None)
        if base and base > 0:
            ytd_pct = safe_round((last_c / base - 1.0) * 100.0, 2)

    price = safe_round(meta.get("regularMarketPrice"), 4) or last_close
    quote_ccy = meta.get("currency") or (seed.get("currency") if seed else None)
    fin_ccy = (seed.get("financial_currency") if seed else None) or quote_ccy
    bank_flag = is_bank_sector(sector_arg, seed)

    # 若提供近期 seed 快照，按最新收市價確定性等比更新市值、PE、Forward PE、PB 與股息率
    seed_price = safe_round(seed.get("close_price"), 4) if seed else None
    ratio = (price / seed_price) if (price and seed_price and seed_price > 0) else None
    shares = seed.get("shares_outstanding") if seed else None
    mcap = None
    if shares and price:
        mcap_scale = 0.01 if quote_ccy == "GBp" else 1.0
        mcap = int(round(float(shares) * float(price) * mcap_scale))
    elif seed and seed.get("market_cap") and ratio:
        mcap = int(round(float(seed["market_cap"]) * ratio))

    pe_ttm = safe_round(seed["pe_ttm"] * ratio, 2) if (seed and seed.get("pe_ttm") and ratio) else None
    pe_fwd = safe_round(seed["pe_forward"] * ratio, 2) if (seed and seed.get("pe_forward") and ratio) else None
    bvps = safe_round(seed.get("book_value_per_share"), 4) if seed else None
    pb = safe_round(seed["pb"] * ratio, 3) if (seed and seed.get("pb") and ratio) else None
    div_rate = safe_round(seed.get("dividend_rate_ttm"), 4) if seed else None
    div_yield_pct = _compute_div_yield(div_rate, price, quote_ccy, fin_ccy, fx_rates)
    if div_yield_pct is None and seed and seed.get("dividend_yield_pct") and ratio:
        div_yield_pct = safe_round(seed["dividend_yield_pct"] / ratio, 2)

    ev_ebitda = None
    if not bank_flag and seed and seed.get("ev_ebitda") and ratio:
        ev_ebitda = safe_round(seed["ev_ebitda"] * ratio, 2)

    return {
        "input": raw_sym,
        "yahoo_symbol": sym,
        "name": meta.get("shortName") or meta.get("longName") or (seed.get("name") if seed else None),
        "sector": seed.get("sector") if seed else None,
        "industry": seed.get("industry") if seed else None,
        "is_bank": bank_flag,
        "currency": quote_ccy,
        "financial_currency": fin_ccy,
        "as_of_date": last_date,
        "close_price": price,
        "market_cap": mcap,
        "shares_outstanding": shares,
        "pe_ttm": pe_ttm,
        "pe_forward": pe_fwd,
        "pb": pb,
        "ev_ebitda": ev_ebitda,
        "book_value_per_share": bvps,
        "dividend_rate_ttm": div_rate,
        "dividend_rate_currency": fin_ccy,
        "dividend_yield_pct": div_yield_pct,
        "operating_margin_pct": seed.get("operating_margin_pct") if seed else None,
        "roe_pct": seed.get("roe_pct") if seed else None,
        "high_52w": high_52w,
        "low_52w": low_52w,
        "ytd_pct": ytd_pct,
        "ret_3m_pct": ret_3m_pct,
        "ret_1y_pct": ret_1y_pct,
        "beta": seed.get("beta") if seed else None,
    }


def fetch_one(
    raw_sym: str,
    fx_rates: Dict[str, Optional[float]],
    sector_arg: str = "auto",
    seed: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    if yf is None:
        return _fetch_one_v8_stdlib(raw_sym, fx_rates, sector_arg=sector_arg, seed=seed)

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
    div_yield_pct = _compute_div_yield(div_rate, price, quote_ccy, fin_ccy, fx_rates)
    if div_yield_pct is None:
        trailing_y = info.get("trailingAnnualDividendYield")
        raw_y = info.get("dividendYield")
        if trailing_y is not None and quote_ccy == fin_ccy:
            div_yield_pct = safe_round(trailing_y * 100.0, 2)
        elif raw_y is not None:
            div_yield_pct = safe_round(raw_y, 2)

    bank_flag = is_bank_sector(sector_arg, info)
    ev_ebitda = None if bank_flag else safe_round(info.get("enterpriseToEbitda"), 2)
    op_margin_raw = info.get("operatingMargins")
    roe_raw = info.get("returnOnEquity")
    op_margin_pct = safe_round(float(op_margin_raw) * 100.0, 2) if op_margin_raw is not None else None
    roe_pct = safe_round(float(roe_raw) * 100.0, 2) if roe_raw is not None else None

    return {
        "input": raw_sym,
        "yahoo_symbol": sym,
        "name": info.get("shortName") or info.get("longName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "is_bank": bank_flag,
        "currency": quote_ccy,
        "financial_currency": fin_ccy,
        "as_of_date": last_date,
        "close_price": price,
        "market_cap": info.get("marketCap"),
        "shares_outstanding": info.get("sharesOutstanding"),
        "pe_ttm": safe_round(info.get("trailingPE"), 2),
        "pe_forward": safe_round(info.get("forwardPE"), 2),
        "pb": safe_round(info.get("priceToBook"), 3),
        "ev_ebitda": ev_ebitda,
        "book_value_per_share": safe_round(info.get("bookValue"), 4),
        "dividend_rate_ttm": div_rate,
        "dividend_rate_currency": fin_ccy,
        "dividend_yield_pct": div_yield_pct,
        "operating_margin_pct": op_margin_pct,
        "roe_pct": roe_pct,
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
            if yf is not None:
                h = yf.Ticker(pair).history(period="5d")
                if h is not None and not h.empty:
                    out[pair] = safe_round(h["Close"].dropna().iloc[-1], 4)
            else:
                chart = _fetch_yahoo_v8_chart(pair, range_str="5d")
                meta = chart.get("meta") or {}
                out[pair] = safe_round(meta.get("regularMarketPrice"), 4)
        except Exception:
            out[pair] = None
    return out


def fetch_treasury_10y(symbol: str = "^TNX") -> Dict[str, Any]:
    """抓取免費 10 年期美債殖利率（自動兼容 ^TNX 百分比或 ×10 指數口徑，作 HKD/USD 聯匯無風險基準）。"""
    out: Dict[str, Any] = {
        "symbol": symbol,
        "as_of_date": None,
        "yield_pct": None,
        "note": "US 10Y Treasury yield (^TNX) for HKD/USD-pegged dividend-yield spread",
    }
    try:
        if yf is not None:
            h = yf.Ticker(symbol).history(period="5d")
            if h is not None and not h.empty:
                closes = h["Close"].dropna()
                if not closes.empty:
                    out["as_of_date"] = closes.index[-1].strftime("%Y-%m-%d")
                    out["yield_pct"] = normalize_tnx_yield(closes.iloc[-1])
        else:
            chart = _fetch_yahoo_v8_chart(symbol, range_str="5d")
            meta = chart.get("meta") or {}
            ts = meta.get("regularMarketTime")
            if ts:
                out["as_of_date"] = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
            out["yield_pct"] = normalize_tnx_yield(meta.get("regularMarketPrice"))
    except Exception as exc:
        out["error"] = str(exc)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="零帳號公開市場行情、10Y Rf 與同業分位快照抓取器")
    ap.add_argument("--symbols", required=True, help="逗號分隔代碼，如 00005 或 00005,02888,02388")
    ap.add_argument("--peers", default="", help="選填：逗號分隔同業代碼（如 02888,02388,BARC.L,D05.SI）；啟用確定性中位數與百分位計算")
    ap.add_argument("--sector", default="auto", help="選填：行業分類（auto / bank / general；銀行業自動禁用 EV/EBITDA）")
    ap.add_argument("--fx", default="HKD=X,CNY=X", help="選填 Yahoo 匯率代碼（預設 HKD=X,CNY=X）")
    ap.add_argument("--rf-symbol", default="^TNX", help="選填 10Y 無風險基準代碼（預設 ^TNX）")
    ap.add_argument("--seed-quotes", default="", help="選填：既有 market_quotes.json 路徑（無 yfinance 時供 stdlib v8 確定性重算倍數）")
    ap.add_argument("--output", default="", help="選填：輸出 JSON 檔案路徑")
    args = ap.parse_args()

    seed_map: Dict[str, Dict[str, Any]] = {}
    if args.seed_quotes:
        sp = Path(args.seed_quotes)
        if sp.exists():
            old_data = json.loads(sp.read_text(encoding="utf-8"))
            for q in old_data.get("quotes") or []:
                ys = q.get("yahoo_symbol")
                if ys:
                    seed_map[ys] = q

    syms = [s.strip() for s in args.symbols.split(",") if s.strip()]
    peer_syms = [s.strip() for s in args.peers.split(",") if s.strip()]
    fx_pairs = [p.strip() for p in args.fx.split(",") if p.strip()]

    fx_rates = fetch_fx(fx_pairs)
    rf_10y = fetch_treasury_10y(args.rf_symbol)

    results: List[Dict[str, Any]] = []
    errors: List[Dict[str, Any]] = []
    seen_norm = set()

    for s in syms:
        norm = normalize_symbol(s)
        if norm in seen_norm:
            continue
        seen_norm.add(norm)
        try:
            results.append(fetch_one(s, fx_rates, sector_arg=args.sector, seed=seed_map.get(norm)))
        except Exception as exc:
            errors.append({"input": s, "error": str(exc)})

    peer_quotes: List[Dict[str, Any]] = []
    target_quote = results[0] if results else None
    target_is_bank = bool(target_quote.get("is_bank")) if target_quote else is_bank_sector(args.sector)
    effective_peer_sector = "bank" if target_is_bank else args.sector

    for p in peer_syms:
        norm = normalize_symbol(p)
        if norm in seen_norm:
            existing = next((q for q in results[1:] if q.get("yahoo_symbol") == norm), None)
            if existing is not None:
                peer_quotes.append(existing)
            continue
        seen_norm.add(norm)
        try:
            pq = fetch_one(p, fx_rates, sector_arg=effective_peer_sector, seed=seed_map.get(norm))
            peer_quotes.append(pq)
            results.append(pq)
        except Exception as exc:
            errors.append({"input": p, "error": str(exc)})

    div_spread = None
    if target_quote is not None:
        div_spread = compute_dividend_spread(
            target_quote.get("dividend_yield_pct"),
            rf_10y.get("yield_pct"),
        )

    peer_comparison = None
    if target_quote is not None and peer_quotes:
        peer_comparison = compute_peer_stats(target_quote, peer_quotes, is_bank=target_is_bank)

    src_label = (
        "Yahoo Finance (yfinance, public zero-auth)"
        if yf is not None
        else "Yahoo Finance (stdlib v8 Chart API, public zero-auth)"
    )
    payload: Dict[str, Any] = {
        "source": src_label,
        "fetched_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fx_rates": fx_rates,
        "benchmark_rf_10y": rf_10y,
        "dividend_yield_spread": div_spread,
        "peer_comparison": peer_comparison,
        "quotes": results,
        "errors": errors,
    }
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.output:
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(text + "\n", encoding="utf-8")
        print(f"[OK] wrote {out_p} ({len(results)} quotes, {len(peer_quotes)} peers, {len(errors)} errors)")
    else:
        print(text)


if __name__ == "__main__":
    main()
