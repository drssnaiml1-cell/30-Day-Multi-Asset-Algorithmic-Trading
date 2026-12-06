import pytest

from algolab.risk import RiskEngine, RiskLimits


@pytest.fixture
def engine():
    return RiskEngine(RiskLimits(max_position=100, max_daily_loss=5000, max_order_qty=50))


def test_order_size_limit(engine):
    assert engine.check_order("NIFTY", 60)[0] is False


def test_position_limit(engine):
    engine.on_fill("NIFTY", 50)
    engine.on_fill("NIFTY", 50)
    assert engine.check_order("NIFTY", 10)[0] is False
    assert engine.check_order("NIFTY", -10)[0] is True


def test_kill_switch_blocks_everything(engine):
    engine.update_pnl(-5001)
    assert engine.killed
    assert engine.check_order("NIFTY", 1)[0] is False
    engine.new_day()
    assert engine.check_order("NIFTY", 1)[0] is False  # stays killed overnight
    engine.reset_kill_switch(confirmed_by="instructor")
    assert engine.check_order("NIFTY", 1)[0] is True


def test_reset_needs_a_person(engine):
    engine.kill("manual")
    with pytest.raises(ValueError):
        engine.reset_kill_switch(confirmed_by="")
