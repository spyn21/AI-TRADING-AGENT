import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from knowledge.chunker import chunk_texts
from knowledge.vector_store import VectorStore


def test_retrieval_returns_relevant_chunks():
    items = [{"ticker": "AAPL", "headline": "AAPL reports strong quarter", "source": "rss", "text": "AAPL reports strong quarter"}]
    chunks = chunk_texts(items)
    store = VectorStore()
    store.build(chunks)

    results = store.search("quarter", top_k=1)

    assert results
    assert "strong" in results[0]["text"].lower() or "quarter" in results[0]["text"].lower()
