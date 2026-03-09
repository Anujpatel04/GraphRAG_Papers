"""Paper Insight Extraction: structured methods, datasets, key contributions from abstracts."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import InsightsRequest, InsightsResponse
from ..services import GraphService, LLMService

router = APIRouter(tags=["paper-insights"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


def _get_llm_service(request: Request) -> LLMService:
    return request.app.state.llm_service


@router.post("/insights", response_model=InsightsResponse)
def extract_insights(body: InsightsRequest, request: Request) -> InsightsResponse:
    graph = _get_graph_service(request)
    llm = _get_llm_service(request)
    rows = graph.run(
        """
        MATCH (p:Paper {id: $id})
        OPTIONAL MATCH (p)-[:WRITTEN_BY]->(a:Author)
        OPTIONAL MATCH (p)-[:HAS_TOPIC]->(t:Topic)
        RETURN p.id AS id, p.title AS title, p.abstract AS abstract,
               collect(DISTINCT a.name) AS authors, collect(DISTINCT t.name) AS topics
        """,
        {"id": body.paper_id},
    )
    if not rows:
        return InsightsResponse(paper_id=body.paper_id, methods=[], datasets=[], key_contributions=[])
    row = rows[0]
    abstract = row.get("abstract") or ""
    title = row.get("title") or ""
    # Use LLM to extract structured insights from abstract (optional; if no LLM, return placeholder)
    papers = [{"title": title, "abstract": abstract, "authors": row.get("authors") or [], "topics": row.get("topics") or []}]
    prompt = (
        "From this paper abstract only, list exactly:\n"
        "1) Methods used (comma-separated, or 'None')\n"
        "2) Datasets used (comma-separated, or 'None')\n"
        "3) Key contributions (short bullet list, or 'None').\n"
        "Format your reply as: METHODS: ... DATASETS: ... CONTRIBUTIONS: ..."
    )
    try:
        raw = llm.synthesize_text_only(prompt, papers)
        methods, datasets, contributions = _parse_insights_response(raw)
    except Exception:
        methods, datasets, contributions = [], [], []
    return InsightsResponse(
        paper_id=body.paper_id,
        methods=methods,
        datasets=datasets,
        key_contributions=contributions,
    )


def _parse_insights_response(raw: str) -> tuple[list[str], list[str], list[str]]:
    methods: list[str] = []
    datasets: list[str] = []
    contributions: list[str] = []
    raw_lower = raw.lower()
    for part in ["methods:", "datasets:", "contributions:"]:
        if part in raw_lower:
            start = raw_lower.index(part) + len(part)
            end = len(raw)
            for p in ["methods:", "datasets:", "contributions:"]:
                idx = raw_lower.find(p, start)
                if idx != -1 and idx < end:
                    end = idx
            chunk = raw[start:end].strip()
            if "none" in chunk.lower() and len(chunk) < 10:
                continue
            if part == "methods:":
                methods = [x.strip() for x in chunk.replace(",", "\n").split("\n") if x.strip()]
            elif part == "datasets:":
                datasets = [x.strip() for x in chunk.replace(",", "\n").split("\n") if x.strip()]
            else:
                contributions = [x.strip().lstrip("-•").strip() for x in chunk.split("\n") if x.strip()]
    return methods, datasets, contributions
