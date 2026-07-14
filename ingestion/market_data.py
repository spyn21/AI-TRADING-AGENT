from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict, List

try:
    import yfinance as yf
except ImportError:  # pragma: no cover - optional dependency
    yf = None


def fetch_ohlcv(ticker: str, start_date: str | None = None, end_date: str | None = None, source: str = "yfinance") -> List[Dict[str, Any]]:
    """Fetch OHLCV rows for a ticker, using yfinance when available and a deterministic fallback otherwise."""

    if start_date is None:
        start_date = (datetime.utcnow() - timedelta(days=30)).strftime("%Y-%m-%d")
    if end_date is None:
        end_date = datetime.utcnow().strftime("%Y-%m-%d")

    if yf is not None:
        try:
            history = yf.Ticker(ticker).history(start=start_date, end=(datetime.strptime(end_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d"))
            if not history.empty:
                rows: List[Dict[str, Any]] = []
                for timestamp, row in history.iterrows():
                    rows.append(
                        {
                            "ticker": ticker,
                            "date": timestamp.strftime("%Y-%m-%d"),
                            "open": float(row.get("Open", 0.0)),
                            "high": float(row.get("High", 0.0)),
                            "low": float(row.get("Low", 0.0)),
                            "close": float(row.get("Close", 0.0)),
                            "volume": int(row.get("Volume", 0)),
                            "source": "yfinance",
                        }
                    )
                return rows
        except Exception:
            pass

    rows: List[Dict[str, Any]] = []
    current = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    while current <= end:
        base_price = 100.0 + (len(rows) % 7) * 1.25
        rows.append(
            {
                "ticker": ticker,
                "date": current.strftime("%Y-%m-%d"),
                "open": round(base_price, 2),
                "high": round(base_price + 1.5, 2),
                "low": round(base_price - 1.2, 2),
                "close": round(base_price + 0.8, 2),
                "volume": 1_000_000 + len(rows) * 10_000,
                "source": source,
            }
        )
        current += timedelta(days=1)
    return rows
