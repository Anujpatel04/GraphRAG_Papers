"""Research Timeline Generator: chronological evolution of a topic."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import TimelineResponse, TimelineEntry
from ..services import GraphService

router = APIRouter(prefix="/timeline", tags=["timeline"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


@router.get("/{topic}", response_model=TimelineResponse)
def get_timeline(topic: str, request: Request) -> TimelineResponse:
    graph = _get_graph_service(request)
    rows = graph.run(
        """
        MATCH (t:Topic)
        WHERE toLower(t.name) CONTAINS toLower($topic)
        MATCH (p:Paper)-[:HAS_TOPIC]->(t)
        RETURN p.year AS year, p.title AS title
        ORDER BY p.year, p.title
        LIMIT 100
        """,
        {"topic": topic},
    )
    entries = [TimelineEntry(year=r["year"], paper=r["title"]) for r in rows if r.get("year") and r.get("title")]
    return TimelineResponse(topic=topic, entries=entries)
