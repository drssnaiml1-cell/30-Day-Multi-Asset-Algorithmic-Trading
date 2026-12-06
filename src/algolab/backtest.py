"""A small vectorised backtester (Days 9-14). The event-driven engine is built on Day 12.

Signals are positions in [-1, 1] decided at the close of bar t and applied to the
return of bar t+1, so the result has no look-ahead.
"""
from __future__ import annotations

import pandas as pd


def run(prices: pd.Series, signal: pd.Series, cost_bps: float = 0.0) -> pd.DataFrame:
    """Return a frame with position, gross and net strategy returns.

    cost_bps: round-trip-agnostic cost per unit of turnover, in basis points.
    """
    ret = prices.pct_change()
    pos = signal.reindex(prices.index).fillna(0.0).clip(-1, 1).shift(1).fillna(0.0)
    turnover = pos.diff().abs().fillna(pos.abs())
    gross = pos * ret
    net = gross - turnover * cost_bps / 1e4
    return pd.DataFrame({"position": pos, "ret": ret, "gross": gross.fillna(0.0), "net": net.fillna(0.0)})


def sma_crossover(prices: pd.Series, fast: int = 20, slow: int = 50) -> pd.Series:
    """+1 when the fast average is above the slow one, else 0 (long-only example)."""
    f = prices.rolling(fast).mean()
    s = prices.rolling(slow).mean()
    return (f > s).astype(float)
