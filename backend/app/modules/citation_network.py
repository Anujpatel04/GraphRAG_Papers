"""Citation Network Explorer: citing and referenced papers for a given paper."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import CitationNetworkResponse
from ..services import GraphService

router = APIRouter(prefix="/citations", tags=["citation-network"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


@router.get("/{paper_id}", response_model=CitationNetworkResponse)
def get_citations(paper_id: str, request: Request) -> CitationNetworkResponse:
    graph = _get_graph_service(request)
    # Schema may not have CITES; if not, we return empty and optionally same-topic papers as "related"
    citing = graph.run(
        """
        MATCH (p:Paper {id: $id})<-[:CITES]-(c:Paper)
        RETURN c.id AS id, c.title AS title, c.year AS year
        LIMIT 50
        """,
        {"id": paper_id},
    )
    referenced = graph.run(
        """
        MATCH (p:Paper {id: $id})-[:CITES]->(r:Paper)
        RETURN r.id AS id, r.title AS title, r.year AS year
        LIMIT 50
        """,
        {"id": paper_id},
    )
    depth = 0
    if citing or referenced:
        depth = 1
    return CitationNetworkResponse(
        paper_id=paper_id,
        citing_papers=[dict(x) for x in citing],
        referenced_papers=[dict(x) for x in referenced],
        citation_graph_depth=depth,
    )
