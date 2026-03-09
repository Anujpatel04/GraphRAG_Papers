"""Embedding service for semantic similarity (stub for graph-based recommendations)."""
from __future__ import annotations


class EmbeddingService:
    """Placeholder for future embedding-based retrieval. Recommendations can use graph proximity only."""

    def embed_text(self, text: str) -> list[float]:
        """Return stub embedding. Replace with real embedder when needed."""
        return []

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_text(t) for t in texts]
