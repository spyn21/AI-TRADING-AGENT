from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any, Dict, List


def load_market_file(path: str, ticker: str | None = None) -> List[Dict[str, Any]]:
    """Load market rows from CSV. Expected columns: date,open,high,low,close,volume[,ticker]
    Returns list of dicts compatible with `normalize_market_data`.
    """
    p = Path(path)
    rows: List[Dict[str, Any]] = []
    if not p.exists():
        return rows
    with p.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for r in reader:
            row = {
                "ticker": r.get("ticker") or ticker,
                "date": r.get("date"),
                "open": r.get("open"),
                "high": r.get("high"),
                "low": r.get("low"),
                "close": r.get("close"),
                "volume": r.get("volume"),
                "source": "local-file",
            }
            rows.append(row)
    return rows


def load_news_file(path: str, ticker: str | None = None) -> List[Dict[str, Any]]:
    """Load news items from JSON or CSV. JSON may be an array of objects or JSONL.
    Expected fields: headline, published_at, source[,ticker]
    Returns list of dicts compatible with `normalize_news`.
    """
    p = Path(path)
    items: List[Dict[str, Any]] = []
    if not p.exists():
        return items
    if p.suffix.lower() in (".json", ".jsonl"):
        text = p.read_text(encoding="utf-8")
        try:
            data = json.loads(text)
            if isinstance(data, list):
                for entry in data:
                    items.append({
                        "ticker": entry.get("ticker") or ticker,
                        "headline": entry.get("headline") or entry.get("title") or "",
                        "source": entry.get("source", "local-json"),
                        "published_at": entry.get("published_at") or entry.get("published") or None,
                    })
            elif isinstance(data, dict):
                # single object
                items.append({
                    "ticker": data.get("ticker") or ticker,
                    "headline": data.get("headline") or data.get("title") or "",
                    "source": data.get("source", "local-json"),
                    "published_at": data.get("published_at") or data.get("published") or None,
                })
        except json.JSONDecodeError:
            # attempt JSONL
            with p.open("r", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        entry = json.loads(line)
                        items.append({
                            "ticker": entry.get("ticker") or ticker,
                            "headline": entry.get("headline") or entry.get("title") or "",
                            "source": entry.get("source", "local-jsonl"),
                            "published_at": entry.get("published_at") or entry.get("published") or None,
                        })
                    except Exception:
                        continue
    else:
        # assume CSV
        with p.open("r", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            for r in reader:
                items.append({
                    "ticker": r.get("ticker") or ticker,
                    "headline": r.get("headline") or r.get("title") or "",
                    "source": r.get("source", "local-csv"),
                    "published_at": r.get("published_at") or r.get("published") or None,
                })
    return items
