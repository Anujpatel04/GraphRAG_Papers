from __future__ import annotations
from pydantic import BaseModel, Field, model_validator
from typing import Any, Dict, List


class QueryRequest(BaseModel):
    question: str | None = Field(None, min_length=3, max_length=500, description="Research question")
    query: str | None = None  # backward compat: alias for question

    @model_validator(mode="after")
    def require_question_or_query(self) -> "QueryRequest":
        q = (self.question or self.query or "").strip()
        if len(q) < 3:
            raise ValueError("Provide 'question' or 'query' with at least 3 characters.")
        return self

    def get_question(self) -> str:
        return (self.question or self.query or "").strip()


class Paper(BaseModel):
    id: str
    title: str
    year: int
    abstract: str
    authors: List[str]
    topics: List[str]


class QueryResponse(BaseModel):
    answer: str
    papers: List[Paper]
    fallback: bool = False  # True when LLM was unavailable and we returned a summary only
    fallback_reason: str | None = None  # Short reason for fallback (e.g. rate limit)


class GraphStats(BaseModel):
    paper_count: int
    author_count: int
    topic_count: int
    written_by_count: int
    has_topic_count: int


# --- Graph Explorer ---
class GraphExploreResponse(BaseModel):
    nodes: List[Dict[str, Any]]
    relationships: List[Dict[str, Any]]
    metadata: Dict[str, Any]


# --- Citation Network ---
class CitationNetworkResponse(BaseModel):
    paper_id: str
    citing_papers: List[Dict[str, Any]]
    referenced_papers: List[Dict[str, Any]]
    citation_graph_depth: int


# --- Research Trends ---
class ResearchTrendsResponse(BaseModel):
    topic: str
    yearly_counts: Dict[str, int]
    note: str | None = None  # e.g. "No topic match; showing overall trend"


# --- Paper Insights ---
class InsightsRequest(BaseModel):
    paper_id: str


class InsightsResponse(BaseModel):
    paper_id: str
    methods: List[str]
    datasets: List[str]
    key_contributions: List[str]


# --- Research Gaps ---
class GapsRequest(BaseModel):
    topic: str = Field(..., min_length=1, max_length=200)


class GapsResponse(BaseModel):
    topic: str
    gaps: List[str]


# --- Timeline ---
class TimelineEntry(BaseModel):
    year: int
    paper: str


class TimelineResponse(BaseModel):
    topic: str
    entries: List[TimelineEntry]
