from __future__ import annotations

try:
    from pydantic import BaseModel, Field
except ImportError:  # pragma: no cover - fallback for lightweight environments
    class BaseModel:  # type: ignore[override]
        def __init__(self, **kwargs):
            required_fields = {
                "ticker",
                "direction",
                "entry_price",
                "stop_loss",
                "take_profit",
                "confidence",
                "size",
                "rationale",
                "risk_level",
            }
            for key in required_fields:
                if key not in kwargs:
                    raise TypeError(f"Missing required field: {key}")
            for key, value in kwargs.items():
                setattr(self, key, value)

        def model_dump(self) -> dict:
            return self.__dict__.copy()

    def Field(*args, **kwargs):
        return None


class TradeIdea(BaseModel):
    ticker: str
    direction: str
    entry_price: float
    stop_loss: float
    take_profit: float
    confidence: float = Field(ge=0.0, le=1.0)
    size: float
    rationale: str
    risk_level: str

    def model_dump(self) -> dict:
        return {
            "ticker": self.ticker,
            "direction": self.direction,
            "entry_price": self.entry_price,
            "stop_loss": self.stop_loss,
            "take_profit": self.take_profit,
            "confidence": self.confidence,
            "size": self.size,
            "rationale": self.rationale,
            "risk_level": self.risk_level,
        }
