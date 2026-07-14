from __future__ import annotations


def size_position(account_value: float, risk_per_trade: float, stop_distance: float, entry_price: float) -> float:
    """Compute a position size based on simple risk-based sizing."""

    if stop_distance <= 0 or entry_price <= 0:
        return 0.0
    risk_amount = account_value * risk_per_trade
    size = risk_amount / stop_distance
    return round(size, 2)
