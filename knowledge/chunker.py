from __future__ import annotations

from typing import List, Dict, Any


def chunk_texts(items: List[Dict[str, Any]], chunk_size: int = 180) -> List[Dict[str, Any]]:
    """Split text documents into retrievable chunks with minimal metadata."""

    chunks: List[Dict[str, Any]] = []
    for item in items:
        text = item.get("headline", "") or item.get("text", "")
        if not text:
            continue
        for start in range(0, len(text), chunk_size):
            chunk = text[start:start + chunk_size]
            chunks.append(
                {
                    "id": f"{item.get('ticker', 'unknown')}-{len(chunks)}",
                    "text": chunk,
                    "source": item.get("source", "unknown"),
                }
            )
    return chunks
