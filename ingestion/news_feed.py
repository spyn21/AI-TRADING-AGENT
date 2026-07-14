from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict, List

try:
    import feedparser
except ImportError:  # pragma: no cover - optional dependency
    feedparser = None


def fetch_news(ticker: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Fetch news headlines for a ticker, preferring RSS if available and falling back to deterministic examples."""

    if feedparser is not None:
        try:
            feed_url = f"https://feeds.finance.yahoo.com/rss/2.0/headline?s={ticker}&region=US&lang=en-US"
            parsed = feedparser.parse(feed_url)
            items: List[Dict[str, Any]] = []
            for entry in parsed.get("entries", [])[:limit]:
                items.append(
                    {
                        "ticker": ticker,
                        "headline": entry.get("title", ""),
                        "source": entry.get("source", {}).get("title", "rss"),
                        "published_at": entry.get("published"),
                    }
                )
            if items:
                return items
        except Exception:
            pass

    headlines = [
        f"{ticker} reports strong quarter with rising margins",
        f"Analysts raise target on {ticker} after product launch",
        f"Regulatory headline prompts caution around {ticker}",
    ]
    items: List[Dict[str, Any]] = []
    for index, headline in enumerate(headlines[:limit]):
        items.append(
            {
                "ticker": ticker,
                "headline": headline,
                "source": "synthetic-feed",
                "published_at": (datetime.utcnow() - timedelta(hours=index * 6)).isoformat(),
            }
        )
    return items
