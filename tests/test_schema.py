import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from output.schema import TradeIdea


def test_schema_enforces_required_fields():
    idea = TradeIdea(
        ticker="AAPL",
        direction="long",
        entry_price=100.0,
        stop_loss=98.0,
        take_profit=105.0,
        confidence=0.8,
        size=5000.0,
        rationale="Strong technical setup",
        risk_level="medium",
    )

    payload = idea.model_dump()

    assert payload["ticker"] == "AAPL"
    assert payload["direction"] == "long"
    assert payload["confidence"] == 0.8
