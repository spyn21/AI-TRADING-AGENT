from __future__ import annotations

from typing import Any, Dict, List

from agent.tools.technical_tool import compute_indicators
from agent.tools.sentiment_tool import sentiment_score


def build_trade_signal(market_rows: List[Dict[str, Any]], news_items: List[Dict[str, Any]], context: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Combine technical and sentiment signals into a simple trade idea."""

    indicators = compute_indicators(market_rows)
    sentiment = sentiment_score(news_items)
    direction = "long" if indicators["returns"] >= 0 and sentiment["score"] >= 0 else "short"
    entry_price = market_rows[-1]["close"] if market_rows else 100.0
    stop_loss = entry_price * 0.98 if direction == "long" else entry_price * 1.02
    take_profit = entry_price * 1.04 if direction == "long" else entry_price * 0.96
    confidence = min(0.95, 0.55 + abs(indicators["returns"]) + max(sentiment["score"], 0) * 0.05)

    return {
        "direction": direction,
        "entry_price": round(entry_price, 2),
        "stop_loss": round(stop_loss, 2),
        "take_profit": round(take_profit, 2),
        "confidence": round(confidence, 2),
        "rationale": f"Momentum {indicators['returns']:.2%} and {sentiment['label']} sentiment support a {direction} bias.",
        "risk_level": "medium" if confidence < 0.8 else "high",
    }
