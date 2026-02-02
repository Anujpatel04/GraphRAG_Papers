from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    neo4j_uri: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user: str = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password: str = os.getenv("NEO4J_PASSWORD", "password")

    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    arxiv_query: str = os.getenv("ARXIV_QUERY", "graph neural networks")
    arxiv_max_results: int = int(os.getenv("ARXIV_MAX_RESULTS", "20"))

    app_name: str = os.getenv("APP_NAME", "Graph-RAG arXiv")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
