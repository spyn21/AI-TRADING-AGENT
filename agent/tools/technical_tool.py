from __future__ import annotations

from typing import List, Dict, Any


def compute_indicators(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Compute basic technical metrics from price rows."""

    if not rows:
        return {"returns": 0.0, "volatility": 0.0}
    closes = [float(row["close"]) for row in rows[-5:]]
    if len(closes) < 2:
        return {"returns": 0.0, "volatility": 0.0}
    returns = (closes[-1] - closes[0]) / closes[0]
    volatility = sum((c - sum(closes) / len(closes)) ** 2 for c in closes) / len(closes)
    return {"returns": round(returns, 4), "volatility": round(volatility, 4)}
