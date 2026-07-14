from __future__ import annotations

from typing import Any, Dict, List

from knowledge.vector_store import VectorStore


def retrieval_lookup(store: VectorStore, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
    """Search the in-memory knowledge store for relevant context."""

    return store.search(query, top_k=top_k)
