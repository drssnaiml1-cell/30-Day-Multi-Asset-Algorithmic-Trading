"""Unit tests for metric maths. These use small hand-checkable series to test the
formulas only; strategy work in submissions must use real market data."""
import numpy as np
import pandas as pd
import pytest

from algolab import metrics as m


def test_cagr_doubling_in_one_year():
    r = pd.Series([0.0] * 251 + [1.0])  # +100% on the last day of 252
    assert m.cagr(r, 252) == pytest.approx(1.0)


def test_max_drawdown_and_dates():
    idx = pd.date_range("2026-01-01", periods=5)
    r = pd.Series([0.10, -0.20, -0.10, 0.05, 0.30], index=idx)
    mdd, peak, trough = m.max_drawdown(r)
    assert mdd == pytest.approx(0.8 * 0.9 - 1)
    assert peak == idx[0] and trough == idx[2]


def test_sharpe_zero_vol_is_nan():
    assert np.isnan(m.sharpe(pd.Series([0.01] * 10)))


def test_sharpe_sign_and_scale():
    r = pd.Series([0.01, -0.005] * 50)
    expected = r.mean() / r.std(ddof=1) * np.sqrt(252)
    assert m.sharpe(r) == pytest.approx(expected)


def test_var_and_expected_shortfall_ordering():
    r = pd.Series(np.linspace(-0.05, 0.05, 101))
    assert m.expected_shortfall(r) <= m.var_hist(r) < 0
