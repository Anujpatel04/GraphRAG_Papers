"""Graph database access for Neo4j operations."""
from __future__ import annotations

from typing import Any
from ..graph import Neo4jClient


class GraphService:
    """Thin wrapper around Neo4jClient for use in modules."""

    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def run(self, query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        return self._client.run(query, params or {})

    @property
    def client(self) -> Neo4jClient:
        return self._client
