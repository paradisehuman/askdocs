"""Find the passages most likely to answer a question."""

import math
import re
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, get_args

import numpy as np
from numpy.typing import NDArray

from askdocs.chunker import Chunk
from askdocs.embedder import Embedder
from askdocs.index import Index
from askdocs.rerank import Reranker

Mode = Literal["hybrid", "vector", "keyword"]
MODES: tuple[Mode, ...] = get_args(Mode)

_WORD = re.compile(r"\w+")
_CANDIDATES = 50
_RERANK_POOL = 20
_RRF_K = 60


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float


def tokenize(text: str) -> list[str]:
    return _WORD.findall(text.lower())


class KeywordIndex:
    """BM25: rare words count for more, and long passages get no unfair advantage."""

    def __init__(self, texts: Sequence[str], k1: float = 1.5, b: float = 0.75) -> None:
        self._size = len(texts)
        counts = [Counter(tokenize(text)) for text in texts]
        lengths = [sum(c.values()) for c in counts]
        average = sum(lengths) / len(lengths) if any(lengths) else 1.0
        self._postings: dict[str, list[tuple[int, float]]] = defaultdict(list)
        for i, (count, length) in enumerate(zip(counts, lengths, strict=True)):
            for word, n in count.items():
                weight = n * (k1 + 1) / (n + k1 * (1 - b + b * length / average))
                self._postings[word].append((i, weight))

    def scores(self, query: str) -> NDArray[np.float64]:
        result = np.zeros(self._size)
        for word in set(tokenize(query)):
            postings = self._postings.get(word, [])
            idf = math.log(1 + (self._size - len(postings) + 0.5) / (len(postings) + 0.5))
            for i, weight in postings:
                result[i] += idf * weight
        return result


class Searcher:
    def __init__(self, index: Index, embedder: Embedder, reranker: Reranker | None = None) -> None:
        self.chunks = index.chunks
        self._vectors = index.vectors
        self._embedder = embedder
        self._reranker = reranker
        self._keywords = KeywordIndex([c.search_text for c in index.chunks])

    def search(self, query: str, k: int = 5, mode: Mode = "hybrid") -> list[Hit]:
        if not self.chunks or not query.strip():
            return []
        rankings = []
        if mode in ("hybrid", "vector"):
            rankings.append(_top(self._vectors @ self._embedder.embed_query(query), _CANDIDATES))
        if mode in ("hybrid", "keyword"):
            keyword_scores = self._keywords.scores(query)
            rankings.append([(i, s) for i, s in _top(keyword_scores, _CANDIDATES) if s > 0])
        ranked = rankings[0] if len(rankings) == 1 else _fuse(rankings)
        if self._reranker and ranked:
            pool = [i for i, _ in ranked[: max(k, _RERANK_POOL)]]
            scores = self._reranker.scores(query, [self.chunks[i].search_text for i in pool])
            ranked = sorted(zip(pool, scores, strict=True), key=lambda item: -item[1])
        return [Hit(self.chunks[i], score) for i, score in ranked[:k]]


def _top(scores: NDArray[np.floating], n: int) -> list[tuple[int, float]]:
    order = np.argsort(-scores, kind="stable")[:n]
    return [(int(i), float(scores[i])) for i in order]


def _fuse(rankings: list[list[tuple[int, float]]]) -> list[tuple[int, float]]:
    """Reciprocal rank fusion. It uses positions only, because BM25 scores and
    cosine similarities are on different scales and cannot be added."""
    fused: dict[int, float] = defaultdict(float)
    for ranking in rankings:
        for rank, (i, _) in enumerate(ranking, 1):
            fused[i] += 1 / (_RRF_K + rank)
    return sorted(fused.items(), key=lambda item: (-item[1], item[0]))
