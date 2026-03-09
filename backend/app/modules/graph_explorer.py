"""Graph Explorer: expose nodes, relationships, and metadata for exploration."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import GraphExploreResponse
from ..services import GraphService

router = APIRouter(prefix="/graph", tags=["graph-explorer"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


@router.get("/explore", response_model=GraphExploreResponse)
def explore(request: Request) -> GraphExploreResponse:
    graph = _get_graph_service(request)
    nodes: list[dict] = []
    relationships: list[dict] = []

    # Papers
    papers = graph.run(
        "MATCH (p:Paper) RETURN p.id AS id, p.title AS title, p.year AS year, labels(p) AS labels LIMIT 200"
    )
    for r in papers:
        nodes.append({"id": r["id"], "label": "Paper", "title": r.get("title"), "year": r.get("year")})

    # Authors
    authors = graph.run("MATCH (a:Author) RETURN a.name AS id, labels(a) AS labels LIMIT 200")
    for r in authors:
        nodes.append({"id": r["id"], "label": "Author"})

    # Topics
    topics = graph.run("MATCH (t:Topic) RETURN t.name AS id, labels(t) AS labels LIMIT 200")
    for r in topics:
        nodes.append({"id": r["id"], "label": "Topic"})

    # Relationships: WRITTEN_BY
    written = graph.run(
        """
        MATCH (p:Paper)-[r:WRITTEN_BY]->(a:Author)
        RETURN p.id AS source, a.name AS target, type(r) AS type
        LIMIT 300
        """
    )
    for r in written:
        relationships.append({"source": r["source"], "target": r["target"], "type": r["type"]})

    # Relationships: HAS_TOPIC
    has_topic = graph.run(
        """
        MATCH (p:Paper)-[r:HAS_TOPIC]->(t:Topic)
        RETURN p.id AS source, t.name AS target, type(r) AS type
        LIMIT 300
        """
    )
    for r in has_topic:
        relationships.append({"source": r["source"], "target": r["target"], "type": r["type"]})

    metadata = {
        "node_count": len(nodes),
        "relationship_count": len(relationships),
        "node_labels": ["Paper", "Author", "Topic"],
        "relationship_types": ["WRITTEN_BY", "HAS_TOPIC"],
    }
    return GraphExploreResponse(nodes=nodes, relationships=relationships, metadata=metadata)
