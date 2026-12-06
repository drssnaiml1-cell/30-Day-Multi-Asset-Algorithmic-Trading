"""Performance and risk metrics (Day 6).

All functions take a pandas Series of *periodic simple returns* indexed by date,
unless stated otherwise. `periods` is the number of periods per year
(252 for daily equity data, 365 for crypto, 52 weekly, 12 monthly).
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def to_returns(prices: pd.Series) -> pd.Series:
    """Simple returns from a price series."""
    return prices.pct_change().dropna()


def log_returns(prices: pd.Series) -> pd.Series:
    return np.log(prices / prices.shift(1)).dropna()


def equity_curve(returns: pd.Series, start: float = 1.0) -> pd.Series:
    return start * (1 + returns).cumprod()


def cagr(returns: pd.Series, periods: int = 252) -> float:
    n = len(returns)
    if n == 0:
        return float("nan")
    growth = float((1 + returns).prod())
    return growth ** (periods / n) - 1


def ann_vol(returns: pd.Series, periods: int = 252) -> float:
    return float(returns.std(ddof=1) * np.sqrt(periods))


def sharpe(returns: pd.Series, rf: float = 0.0, periods: int = 252) -> float:
    """Annualised Sharpe ratio. `rf` is the annual risk-free rate."""
    excess = returns - rf / periods
    sd = excess.std(ddof=1)
    return float("nan") if sd < 1e-12 else float(excess.mean() / sd * np.sqrt(periods))


def sortino(returns: pd.Series, rf: float = 0.0, periods: int = 252) -> float:
    excess = returns - rf / periods
    downside = excess.clip(upper=0)
    dd = np.sqrt((downside**2).mean())
    return float("nan") if dd < 1e-12 else float(excess.mean() / dd * np.sqrt(periods))


def drawdown(returns: pd.Series) -> pd.Series:
    curve = equity_curve(returns)
    return curve / curve.cummax() - 1


def max_drawdown(returns: pd.Series) -> tuple[float, object, object]:
    """Return (max drawdown as a negative number, peak date, trough date)."""
    dd = drawdown(returns)
    trough = dd.idxmin()
    peak = equity_curve(returns).loc[:trough].idxmax()
    return float(dd.min()), peak, trough


def calmar(returns: pd.Series, periods: int = 252) -> float:
    mdd = max_drawdown(returns)[0]
    return float("nan") if mdd == 0 else cagr(returns, periods) / abs(mdd)


def var_hist(returns: pd.Series, level: float = 0.95) -> float:
    """Historical one-period Value at Risk (returned as a negative return)."""
    return float(np.quantile(returns, 1 - level))


def expected_shortfall(returns: pd.Series, level: float = 0.95) -> float:
    v = var_hist(returns, level)
    tail = returns[returns <= v]
    return float(tail.mean()) if len(tail) else v


def summary(returns: pd.Series, periods: int = 252, rf: float = 0.0) -> dict:
    mdd, peak, trough = max_drawdown(returns)
    return {
        "CAGR": cagr(returns, periods),
        "AnnVol": ann_vol(returns, periods),
        "Sharpe": sharpe(returns, rf, periods),
        "Sortino": sortino(returns, rf, periods),
        "MaxDD": mdd,
        "MaxDD_peak": peak,
        "MaxDD_trough": trough,
        "Calmar": calmar(returns, periods),
        "VaR95": var_hist(returns),
        "ES95": expected_shortfall(returns),
    }
