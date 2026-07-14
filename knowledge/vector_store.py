from __future__ import annotations

from typing import List, Dict, Any

from knowledge.embed import embed_texts


class VectorStore:
    """Simple local vector store that can be swapped for Chroma later with the same interface."""

    def __init__(self) -> None:
        self.documents: List[Dict[str, Any]] = []

    def build(self, chunks: List[Dict[str, Any]]) -> None:
        self.documents = chunks

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        if not self.documents:
            return []
        query_embedding = embed_texts([query])[0]
        ranked: List[Dict[str, Any]] = []
        for doc in self.documents:
            text = doc.get("text", "")
            embedding = embed_texts([text])[0]
            score = sum(abs(q - e) for q, e in zip(query_embedding, embedding))
            ranked.append({"score": score, **doc})
        ranked.sort(key=lambda item: item["score"])
        return ranked[:top_k]
