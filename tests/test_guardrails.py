import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from output.schema import TradeIdea
from risk.guardrails import validate_trade_idea


def test_guardrails_adjusts_invalid_trade_idea():
    idea = TradeIdea(
        ticker="AAPL",
        direction="long",
        entry_price=100.0,
        stop_loss=100.0,
        take_profit=100.0,
        confidence=0.4,
        size=200000.0,
        rationale="Test",
        risk_level="medium",
    )

    validated = validate_trade_idea(idea)

    assert validated.stop_loss < validated.entry_price
    assert validated.take_profit > validated.entry_price
    assert validated.size <= 100000
