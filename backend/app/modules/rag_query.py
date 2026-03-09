"""Graph-RAG Question Answering: answer research questions via graph traversal and LLM synthesis."""
from __future__ import annotations

from fastapi import APIRouter, Request
from ..models import QueryRequest, QueryResponse, Paper
from ..retrieval import retrieve_papers
from ..services import LLMService, GraphService

router = APIRouter(tags=["rag-query"])


def _get_graph_service(request: Request) -> GraphService:
    return request.app.state.graph_service


def _get_llm_service(request: Request) -> LLMService:
    return request.app.state.llm_service


@router.post("/query", response_model=QueryResponse)
def query(request_body: QueryRequest, request: Request) -> QueryResponse:
    question = request_body.get_question()
    if len(question) < 3:
        return QueryResponse(answer="Please provide a question (min 3 characters).", papers=[])

    graph = _get_graph_service(request)
    llm = _get_llm_service(request)
    retrieval = retrieve_papers(graph.client, question.strip())
    if not retrieval.papers:
        return QueryResponse(
            answer="Insufficient information in the current knowledge graph.",
            papers=[],
        )
    answer, used_fallback, fallback_reason = llm.synthesize(question.strip(), retrieval.papers)
    papers = [Paper(**p) for p in retrieval.papers]
    return QueryResponse(
        answer=answer,
        papers=papers,
        fallback=used_fallback,
        fallback_reason=fallback_reason,
    )
