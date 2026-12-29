from collections.abc import Sequence
from pathlib import Path

import numpy as np
import pytest
from conftest import FakeEmbedder

from askdocs.chunker import Chunk
from askdocs.index import Index, sync
from askdocs.search import MODES, KeywordIndex, Mode, Searcher, _fuse


@pytest.mark.parametrize("mode", MODES)
def test_finds_the_right_passage(docs: Path, embedder: FakeEmbedder, mode: Mode) -> None:
    searcher = Searcher(sync(docs, embedder)[0], embedder)
    hits = searcher.search("when to water tomatoes", mode=mode)
    assert hits[0].chunk.source == "garden.txt"


def test_heading_words_are_searchable(docs: Path, embedder: FakeEmbedder) -> None:
    searcher = Searcher(sync(docs, embedder)[0], embedder)
    (hit,) = searcher.search("hours", mode="keyword")
    assert hit.chunk.source == "cafe.md"


def test_k_limits_results(embedder: FakeEmbedder) -> None:
    chunks = [Chunk("a.txt", f"apple {i}", i, i) for i in range(1, 9)]
    index = Index(chunks, embedder.embed_passages([c.text for c in chunks]))
    assert len(Searcher(index, embedder).search("apple", k=3)) == 3


def test_empty_index_and_blank_query(docs: Path, embedder: FakeEmbedder) -> None:
    empty = Index([], np.empty((0, 0), dtype=np.float32))
    assert Searcher(empty, embedder).search("anything") == []
    assert Searcher(sync(docs, embedder)[0], embedder).search("  ") == []


def test_rare_words_outweigh_common_ones() -> None:
    index = KeywordIndex(["the the cat", "the dog", "the bird", "the zebra"])
    scores = index.scores("the zebra")
    assert scores.argmax() == 3
    assert index.scores("unknown").max() == 0


def test_bm25_matches_a_hand_computed_value() -> None:
    # Two texts of equal length, so the length term is 1; "cat" appears once in one of them.
    # idf = ln(1 + 1.5/1.5) = ln 2, and the weight is 1 * 2.5 / (1 + 1.5) = 1.
    assert KeywordIndex(["cat sat", "dog sat"]).scores("cat")[0] == pytest.approx(np.log(2))


def test_fusion_prefers_passages_both_searches_found() -> None:
    fused = _fuse([[(1, 0.9), (2, 0.8)], [(3, 12.0), (2, 11.0)]])
    assert fused[0][0] == 2


class LastFirst:
    """Prefers texts it is given later, so the order visibly changes."""

    def scores(self, query: str, texts: Sequence[str]) -> list[float]:
        return [float(i) for i in range(len(texts))]


def test_reranker_reorders_more_results_than_requested(embedder: FakeEmbedder) -> None:
    chunks = [Chunk("a.txt", "apple " * i, i, i) for i in range(1, 9)]
    index = Index(chunks, embedder.embed_passages([c.text for c in chunks]))
    plain = Searcher(index, embedder).search("apple", k=8)
    reranked = Searcher(index, embedder, LastFirst()).search("apple", k=3)
    assert [h.chunk for h in reranked] == [h.chunk for h in reversed(plain)][:3]
