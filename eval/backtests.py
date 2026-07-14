from __future__ import annotations

from typing import Any, Dict, List


def replay_ideas(ideas: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return a simple summary of historical replay performance."""

    if not ideas:
        return {"ideas_evaluated": 0, "win_rate": 0.0, "avg_return": 0.0}

    wins = sum(1 for idea in ideas if idea.get("confidence", 0.0) >= 0.6)
    return {"ideas_evaluated": len(ideas), "win_rate": round(wins / len(ideas), 2), "avg_return": 0.0}
