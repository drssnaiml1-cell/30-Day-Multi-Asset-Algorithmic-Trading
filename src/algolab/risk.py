"""Risk engine with position limits, a daily loss limit and a kill switch (Day 25)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RiskLimits:
    max_position: float            # max absolute quantity per instrument
    max_daily_loss: float          # positive number in account currency
    max_order_qty: float           # max quantity in a single order


@dataclass
class RiskEngine:
    limits: RiskLimits
    positions: dict[str, float] = field(default_factory=dict)
    realised_pnl_today: float = 0.0
    killed: bool = False
    reason: str = ""

    def kill(self, reason: str) -> None:
        self.killed = True
        self.reason = reason

    def update_pnl(self, pnl_change: float) -> None:
        self.realised_pnl_today += pnl_change
        if self.realised_pnl_today <= -abs(self.limits.max_daily_loss):
            self.kill(f"daily loss limit hit: {self.realised_pnl_today:.2f}")

    def check_order(self, symbol: str, qty: float) -> tuple[bool, str]:
        """qty > 0 buys, qty < 0 sells. Returns (allowed, reason)."""
        if self.killed:
            return False, f"kill switch active ({self.reason})"
        if abs(qty) > self.limits.max_order_qty:
            return False, "order size above max_order_qty"
        new_pos = self.positions.get(symbol, 0.0) + qty
        if abs(new_pos) > self.limits.max_position:
            return False, "resulting position above max_position"
        return True, "ok"

    def on_fill(self, symbol: str, qty: float) -> None:
        self.positions[symbol] = self.positions.get(symbol, 0.0) + qty

    def new_day(self) -> None:
        """Reset the daily P&L. The kill switch stays on until a human resets it."""
        self.realised_pnl_today = 0.0

    def reset_kill_switch(self, confirmed_by: str) -> None:
        if not confirmed_by:
            raise ValueError("a named person must confirm the reset")
        self.killed = False
        self.reason = ""
