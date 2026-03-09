"""LLM orchestration for synthesis and extraction."""
from __future__ import annotations

from typing import Any
from ..llm import synthesize_answer


class LLMService:
    """Wrapper for LLM calls used across modules."""

    def synthesize(self, query: str, papers: list[dict[str, Any]]) -> tuple[str, bool, str | None]:
        """Returns (answer, used_fallback, fallback_reason)."""
        return synthesize_answer(query, papers)

    def synthesize_text_only(self, query: str, papers: list[dict[str, Any]]) -> str:
        """Returns only the answer text (for modules that don't need fallback flag)."""
        return synthesize_answer(query, papers)[0]
