from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .logging import configure_logging
from .graph import Neo4jClient
from .models import GraphStats
from .services import GraphService, LLMService, EmbeddingService
from .modules import (
    rag_query_router,
    graph_explorer_router,
    citation_network_router,
    research_trends_router,
    paper_insights_router,
    gap_finder_router,
    recommender_router,
    timeline_router,
)

configure_logging()
app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    neo4j = Neo4jClient()
    app.state.neo4j = neo4j
    app.state.graph_service = GraphService(neo4j)
    app.state.llm_service = LLMService()
    app.state.embedding_service = EmbeddingService()


@app.on_event("shutdown")
def _shutdown() -> None:
    app.state.neo4j.close()


# --- Routers (modular endpoints) ---
app.include_router(rag_query_router)
app.include_router(graph_explorer_router)
app.include_router(citation_network_router)
app.include_router(research_trends_router)
app.include_router(paper_insights_router)
app.include_router(gap_finder_router)
app.include_router(recommender_router)
app.include_router(timeline_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/graph/stats", response_model=GraphStats)
def graph_stats() -> GraphStats:
    client: Neo4jClient = app.state.neo4j
    result = client.run(
        """
        MATCH (p:Paper) WITH count(p) AS paper_count
        MATCH (a:Author) WITH paper_count, count(a) AS author_count
        MATCH (t:Topic) WITH paper_count, author_count, count(t) AS topic_count
        MATCH ()-[r:WRITTEN_BY]->() WITH paper_count, author_count, topic_count, count(r) AS written_by_count
        MATCH ()-[r:HAS_TOPIC]->() WITH paper_count, author_count, topic_count, written_by_count, count(r) AS has_topic_count
        RETURN paper_count, author_count, topic_count, written_by_count, has_topic_count
        """
    )
    if not result:
        return GraphStats(
            paper_count=0,
            author_count=0,
            topic_count=0,
            written_by_count=0,
            has_topic_count=0,
        )
    row = result[0]
    return GraphStats(**row)
