"""Indian trading cost model (Day 13).

Rates live in config/india_costs.yaml with a source link and the date they were checked.
Statutory rates change (budgets, exchange circulars): verify them before you rely on results.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

DEFAULT_CONFIG = Path(__file__).resolve().parents[2] / "config" / "india_costs.yaml"


@dataclass
class Trade:
    segment: str        # equity_delivery | equity_intraday | futures | options
    buy_value: float    # turnover on the buy side, in rupees (premium for options)
    sell_value: float   # turnover on the sell side, in rupees (premium for options)
    orders: int = 2     # executed orders, for per-order brokerage


def load_rates(path: str | Path = DEFAULT_CONFIG) -> dict:
    return yaml.safe_load(Path(path).read_text())


def costs(trade: Trade, rates: dict | None = None) -> dict:
    r = (rates or load_rates())["segments"][trade.segment]
    common = (rates or load_rates())["common"]
    turnover = trade.buy_value + trade.sell_value
    brokerage = min(common["brokerage_per_order"] * trade.orders,
                    common["brokerage_pct_cap"] / 100 * turnover)
    stt = r["stt_buy_pct"] / 100 * trade.buy_value + r["stt_sell_pct"] / 100 * trade.sell_value
    exchange = r["exchange_txn_pct"] / 100 * turnover
    sebi = common["sebi_fee_per_crore"] * turnover / 1e7
    stamp = r["stamp_buy_pct"] / 100 * trade.buy_value
    gst = common["gst_pct"] / 100 * (brokerage + exchange + sebi)
    total = brokerage + stt + exchange + sebi + stamp + gst
    return {"brokerage": brokerage, "stt": stt, "exchange": exchange, "sebi": sebi,
            "stamp": stamp, "gst": gst, "total": total}
