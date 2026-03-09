"""Research Trends Analyzer: topic growth and publication counts over time."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import ResearchTrendsResponse
from ..services import GraphService

router = APIRouter(prefix="/trends", tags=["research-trends"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


@router.get("/topic/{topic}", response_model=ResearchTrendsResponse)
def get_trends(topic: str, request: Request) -> ResearchTrendsResponse:
    graph = _get_graph_service(request)
    # Try topic match (topics in graph are from arXiv categories, e.g. "Machine Learning", "Artificial Intelligence")
    rows = graph.run(
        """
        MATCH (t:Topic)
        WHERE toLower(t.name) CONTAINS toLower($topic)
        MATCH (p:Paper)-[:HAS_TOPIC]->(t)
        WITH p.year AS year, count(p) AS cnt
        RETURN year, cnt
        ORDER BY year
        """,
        {"topic": topic},
    )
    yearly_counts: dict[str, int] = {}
    for r in rows:
        y = r.get("year")
        if y is not None:
            yearly_counts[str(y)] = r.get("cnt", 0)

    # If no match, fall back to overall yearly counts so the user sees data
    note = None
    if not yearly_counts:
        rows = graph.run(
        """
        MATCH (p:Paper)
        WHERE p.year IS NOT NULL
        WITH p.year AS year, count(p) AS cnt
        RETURN year, cnt
        ORDER BY year
        """,
        )
        for r in rows:
            y = r.get("year")
            if y is not None:
                yearly_counts[str(y)] = r.get("cnt", 0)
        if yearly_counts:
            note = f"No topic matching \"{topic}\". Topics in the graph are from arXiv categories (e.g. Machine Learning, Artificial Intelligence). Showing overall publication trend."
    return ResearchTrendsResponse(topic=topic, yearly_counts=yearly_counts, note=note)
