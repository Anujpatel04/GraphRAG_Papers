"""Research Gap Finder: identify underexplored areas via graph clusters and LLM."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import GapsRequest, GapsResponse
from ..services import GraphService, LLMService

router = APIRouter(tags=["gap-finder"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


def _get_llm_service(request: Request) -> LLMService:
    return request.app.state.llm_service


@router.post("/gaps", response_model=GapsResponse)
def find_gaps(body: GapsRequest, request: Request) -> GapsResponse:
    graph = _get_graph_service(request)
    llm = _get_llm_service(request)
    topic = body.topic.strip()

    # Sparse areas: topics with few papers
    sparse = graph.run(
        """
        MATCH (t:Topic)
        WHERE toLower(t.name) CONTAINS toLower($topic)
        OPTIONAL MATCH (p:Paper)-[:HAS_TOPIC]->(t)
        WITH t.name AS name, count(p) AS cnt
        WHERE cnt <= 5
        RETURN name, cnt
        ORDER BY cnt
        LIMIT 15
        """,
        {"topic": topic},
    )
    sparse_list = [f"{r['name']} ({r['cnt']} papers)" for r in sparse]

    # Dense areas for contrast
    dense = graph.run(
        """
        MATCH (t:Topic)
        WHERE toLower(t.name) CONTAINS toLower($topic)
        MATCH (p:Paper)-[:HAS_TOPIC]->(t)
        WITH t.name AS name, count(p) AS cnt
        ORDER BY cnt DESC
        LIMIT 5
        RETURN name, cnt
        """,
        {"topic": topic},
    )
    dense_list = [f"{r['name']} ({r['cnt']} papers)" for r in dense]

    context = (
        f"Topic: {topic}. "
        f"Sparse (few papers): {sparse_list}. "
        f"Well-covered: {dense_list}. "
        "Suggest 3–5 potential research gaps or underexplored directions."
    )
    papers_for_llm = [{"title": "", "abstract": context, "authors": [], "topics": []}]
    try:
        raw = llm.synthesize_text_only(context, papers_for_llm)
        gaps = [line.strip().lstrip("-•123456789.)").strip() for line in raw.split("\n") if line.strip()]
        gaps = [g for g in gaps if len(g) > 10][:10]
    except Exception:
        gaps = sparse_list if sparse_list else ["Insufficient graph data to identify gaps."]
    return GapsResponse(topic=topic, gaps=gaps)
