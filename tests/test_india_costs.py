import pytest

from algolab.india_costs import Trade, costs, load_rates


def test_config_loads_and_is_flagged_for_verification():
    rates = load_rates()
    assert rates["verify_before_use"] is True
    assert {"equity_delivery", "equity_intraday", "futures", "options"} <= set(rates["segments"])


def test_intraday_stt_only_on_sell():
    c = costs(Trade("equity_intraday", buy_value=100_000, sell_value=100_000))
    assert c["stt"] == pytest.approx(25.0)
    assert c["total"] > c["stt"]


def test_components_add_up():
    c = costs(Trade("futures", buy_value=1_000_000, sell_value=1_000_000))
    parts = sum(v for k, v in c.items() if k != "total")
    assert c["total"] == pytest.approx(parts)
