from __future__ import annotations

from typing import Any, Dict, List


def normalize_market_data(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Return a consistent schema for market rows."""

    normalized: List[Dict[str, Any]] = []
    for row in rows:
        normalized.append(
            {
                "ticker": row.get("ticker"),
                "date": row.get("date"),
                "open": float(row.get("open", 0.0)),
                "high": float(row.get("high", 0.0)),
                "low": float(row.get("low", 0.0)),
                "close": float(row.get("close", 0.0)),
                "volume": int(row.get("volume", 0)),
                "source": row.get("source", "unknown"),
                "text": f"{row.get('ticker')} OHLCV close {row.get('close')}",
            }
        )
    return normalized


def normalize_news(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Return a consistent schema for news rows."""

    normalized: List[Dict[str, Any]] = []
    for item in items:
        normalized.append(
            {
                "ticker": item.get("ticker"),
                "headline": item.get("headline", ""),
                "source": item.get("source", "unknown"),
                "published_at": item.get("published_at"),
                "text": item.get("headline", ""),
            }
        )
    return normalized
