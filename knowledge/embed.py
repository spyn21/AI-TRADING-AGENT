from __future__ import annotations

from typing import List


def embed_texts(texts: List[str]) -> List[List[float]]:
    """Create a lightweight deterministic embedding for a list of texts."""

    embeddings: List[List[float]] = []
    for text in texts:
        lowered = text.lower()
        tokens = lowered.split()
        vector = [
            float(len(tokens)),
            float(sum(ord(ch) for ch in lowered) % 97),
            float(sum(len(token) for token in tokens) / max(1, len(tokens))),
        ]
        embeddings.append(vector)
    return embeddings
