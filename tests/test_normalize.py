import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ingestion.normalize import normalize_market_data, normalize_news


def test_normalize_market_data_converts_to_common_schema():
    rows = [{"ticker": "AAPL", "date": "2024-01-02", "open": 100, "high": 101, "low": 99, "close": 100.5, "volume": 1000, "source": "yfinance"}]
    normalized = normalize_market_data(rows)

    assert normalized[0]["ticker"] == "AAPL"
    assert normalized[0]["close"] == 100.5
    assert normalized[0]["volume"] == 1000


def test_normalize_news_converts_to_common_schema():
    items = [{"ticker": "AAPL", "headline": "AAPL announces launch", "source": "rss", "published_at": "2024-01-02"}]
    normalized = normalize_news(items)

    assert normalized[0]["headline"] == "AAPL announces launch"
    assert normalized[0]["source"] == "rss"
