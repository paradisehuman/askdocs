"""Reorder search results with a model that reads the question and passage together."""

from collections.abc import Sequence
from functools import cached_property
from typing import Any, Protocol

from askdocs.embedder import cache_dir

RERANK_MODEL = "Xenova/ms-marco-MiniLM-L-6-v2"


class Reranker(Protocol):
    def scores(self, query: str, texts: Sequence[str]) -> list[float]: ...


class FastReranker:
    """More accurate than comparing vectors, but too slow to run on every passage."""

    @cached_property
    def _model(self) -> Any:
        from fastembed.rerank.cross_encoder import TextCrossEncoder

        return TextCrossEncoder(RERANK_MODEL, cache_dir=str(cache_dir() / "models"))

    def scores(self, query: str, texts: Sequence[str]) -> list[float]:
        return [float(score) for score in self._model.rerank(query, list(texts))]
