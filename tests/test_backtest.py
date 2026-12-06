import pandas as pd

from algolab import backtest


def test_no_lookahead_position_lags_signal():
    prices = pd.Series([100, 101, 102, 103, 104], dtype=float)
    signal = pd.Series([0, 1, 1, 0, 0], dtype=float)
    out = backtest.run(prices, signal)
    assert list(out["position"]) == [0, 0, 1, 1, 0]


def test_costs_reduce_returns():
    prices = pd.Series([100, 101, 100, 101, 100], dtype=float)
    signal = pd.Series([1, 0, 1, 0, 1], dtype=float)
    gross = backtest.run(prices, signal, cost_bps=0)["net"].sum()
    net = backtest.run(prices, signal, cost_bps=10)["net"].sum()
    assert net < gross
