"""Real market data helpers. Network access and optional packages are imported lazily.

Install extras as you need them:  pip install yfinance ccxt
Freshness: yfinance NSE/BSE data is delayed; ccxt public endpoints and broker APIs are real-time.
Note: GitHub Actions runners are in the US and some exchanges block US IPs, so run
data downloads on your own machine, not in CI.
"""
from __future__ import annotations

import pandas as pd

from . import provenance

UPSTOX_INSTRUMENTS_URL = "https://assets.upstox.com/market-quote/instruments/exchange/complete.json.gz"


def yf_history(symbols: list[str] | str, start: str | None = None, period: str | None = None,
               interval: str = "1d") -> tuple[pd.DataFrame, dict]:
    """Download OHLCV with yfinance. Returns (DataFrame, provenance source record)."""
    import yfinance as yf

    syms = [symbols] if isinstance(symbols, str) else list(symbols)
    df = yf.download(syms, start=start, period=period, interval=interval,
                     auto_adjust=True, progress=False, group_by="ticker")
    src = provenance.source("yfinance", "delayed", syms, len(df), "yfinance.download")
    return df, src


def crypto_ohlcv(symbol: str = "BTC/USDT", timeframe: str = "1h", limit: int = 500,
                 exchange: str = "binance") -> tuple[pd.DataFrame, dict]:
    """Candles from a public exchange API via ccxt. Index is UTC."""
    import ccxt

    ex = getattr(ccxt, exchange)({"enableRateLimit": True})
    rows = ex.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close", "volume"])
    df.index = pd.to_datetime(df.pop("ts"), unit="ms", utc=True)
    src = provenance.source(f"ccxt:{exchange}", "realtime", [symbol], len(df), "fetch_ohlcv")
    return df, src


def funding_rates(symbols: list[str], exchange: str = "binance") -> tuple[pd.DataFrame, dict]:
    """Current perpetual funding rates via ccxt."""
    import ccxt

    ex = getattr(ccxt, exchange)({"enableRateLimit": True, "options": {"defaultType": "swap"}})
    recs = []
    for s in symbols:
        fr = ex.fetch_funding_rate(s)
        recs.append({"symbol": s, "funding_rate": fr.get("fundingRate"),
                     "next_funding": fr.get("fundingDatetime"), "mark": fr.get("markPrice")})
    df = pd.DataFrame(recs)
    return df, provenance.source(f"ccxt:{exchange}", "realtime", symbols, len(df), "fetch_funding_rate")


def upstox_instruments() -> tuple[pd.DataFrame, dict]:
    """Public Upstox instrument master (NSE, BSE, MCX; no login). Lot size, tick size, expiry."""
    df = pd.read_json(UPSTOX_INSTRUMENTS_URL, compression="gzip")
    return df, provenance.source("upstox-instruments", "eod", ["ALL"], len(df), UPSTOX_INSTRUMENTS_URL)


def to_ist(df: pd.DataFrame) -> pd.DataFrame:
    """Convert a tz-aware (or UTC-naive) DatetimeIndex to Asia/Kolkata."""
    idx = df.index if df.index.tz is not None else df.index.tz_localize("UTC")
    out = df.copy()
    out.index = idx.tz_convert("Asia/Kolkata")
    return out
