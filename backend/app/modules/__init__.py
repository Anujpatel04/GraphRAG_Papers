from __future__ import annotations

from .rag_query import router as rag_query_router
from .graph_explorer import router as graph_explorer_router
from .citation_network import router as citation_network_router
from .research_trends import router as research_trends_router
from .paper_insights import router as paper_insights_router
from .gap_finder import router as gap_finder_router
from .recommender import router as recommender_router
from .timeline import router as timeline_router

__all__ = [
    "rag_query_router",
    "graph_explorer_router",
    "citation_network_router",
    "research_trends_router",
    "paper_insights_router",
    "gap_finder_router",
    "recommender_router",
    "timeline_router",
]
