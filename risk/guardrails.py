from __future__ import annotations

from output.schema import TradeIdea
from risk.constraints import enforce_constraints


def validate_trade_idea(idea: TradeIdea) -> TradeIdea:
    """Reject or flag ideas that violate basic risk guardrails."""

    if idea.confidence < 0.5:
        idea.risk_level = "high"

    if idea.direction == "long":
        if idea.stop_loss >= idea.entry_price:
            idea.stop_loss = idea.entry_price * 0.98
        if idea.take_profit <= idea.entry_price:
            idea.take_profit = idea.entry_price * 1.04
    elif idea.direction == "short":
        if idea.stop_loss <= idea.entry_price:
            idea.stop_loss = idea.entry_price * 1.02
        if idea.take_profit >= idea.entry_price:
            idea.take_profit = idea.entry_price * 0.96

    adjusted = enforce_constraints(idea.model_dump())
    idea.size = adjusted["size"]
    if idea.size <= 0:
        idea.risk_level = "rejected"
    return idea
