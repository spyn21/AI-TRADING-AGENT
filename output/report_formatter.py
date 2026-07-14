from __future__ import annotations

from output.schema import TradeIdea


def render_markdown(idea: TradeIdea) -> str:
    """Render a trade idea as markdown text."""

    return f"""# Trade Idea: {idea.ticker}

- Direction: {idea.direction}
- Entry: {idea.entry_price}
- Stop: {idea.stop_loss}
- Target: {idea.take_profit}
- Confidence: {idea.confidence:.2f}
- Size: {idea.size}
- Risk: {idea.risk_level}

{idea.rationale}
"""
