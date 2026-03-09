"""Paper Recommendation Engine: related papers by graph proximity (and optional embeddings)."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..services import GraphService

router = APIRouter(prefix="/recommendations", tags=["recommender"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


@router.get("/{paper_id}")
def get_recommendations(paper_id: str, request: Request) -> dict:
    graph = _get_graph_service(request)
    # Same authors
    by_author = graph.run(
        """
        MATCH (p:Paper {id: $id})-[:WRITTEN_BY]->(a:Author)<-[:WRITTEN_BY]-(rec:Paper)
        WHERE rec.id <> $id
        RETURN rec.id AS id, rec.title AS title, rec.year AS year
        LIMIT 10
        """,
        {"id": paper_id},
    )
    # Same topics
    by_topic = graph.run(
        """
        MATCH (p:Paper {id: $id})-[:HAS_TOPIC]->(t:Topic)<-[:HAS_TOPIC]-(rec:Paper)
        WHERE rec.id <> $id
        RETURN rec.id AS id, rec.title AS title, rec.year AS year
        LIMIT 10
        """,
        {"id": paper_id},
    )
    seen: set[str] = set()
    recommended: list[dict] = []
    for r in list(by_author) + list(by_topic):
        pid = r.get("id")
        if pid and pid not in seen:
            seen.add(pid)
            recommended.append({"id": r["id"], "title": r.get("title"), "year": r.get("year")})
        if len(recommended) >= 15:
            break
    return {"paper_id": paper_id, "recommendations": recommended}
