from __future__ import annotations

from typing import Any, Dict, List


def sentiment_score(news_items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Assign a simple positive/negative score to news items."""

    if not news_items:
        return {"score": 0.0, "label": "neutral"}
    positive_terms = {"strong", "raise", "launch", "rising"}
    negative_terms = {"caution", "regulatory", "risk"}
    score = 0.0
    for item in news_items:
        headline = item.get("headline", "").lower()
        if any(term in headline for term in positive_terms):
            score += 1.0
        if any(term in headline for term in negative_terms):
            score -= 1.0
    label = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return {"score": round(score, 2), "label": label}
