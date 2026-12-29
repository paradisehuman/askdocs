"""The retrieval settings the benchmark compares, and a cache for their vectors."""

import hashlib
from collections.abc import Sequence
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

from askdocs.chunker import DEFAULT_CHUNK_SIZE, Chunk, chunk_document
from askdocs.embedder import DEFAULT_EMBED_MODEL, Embedder, FastEmbedder, Vectors, cache_dir
from askdocs.index import Index
from askdocs.loader import find_files, load_document

CORPUS = Path(__file__).parent / "corpus"
MINILM = "sentence-transformers/all-MiniLM-L6-v2"
BGE_PREFIX = "Represent this sentence for searching relevant passages: "


@dataclass(frozen=True)
class Variant:
    chunk_size: int = DEFAULT_CHUNK_SIZE
    model: str = DEFAULT_EMBED_MODEL
    headings: bool = True
    query_prefix: str = ""


VARIANTS = [
    Variant(),
    Variant(headings=False),
    Variant(chunk_size=500),
    Variant(chunk_size=2000),
    Variant(model=MINILM),
]


class CachedEmbedder:
    """Saves passage vectors by content, so repeated benchmark runs skip the slow part."""

    def __init__(self, inner: Embedder, query_prefix: str = "") -> None:
        self._inner = inner
        self._query_prefix = query_prefix
        self.name = inner.name

    def embed_passages(self, texts: Sequence[str]) -> Vectors:
        key = hashlib.sha256("\0".join([self.name, *texts]).encode()).hexdigest()[:16]
        path = cache_dir() / "benchmark" / f"{key}.npy"
        if path.exists():
            return np.load(path)
        vectors = self._inner.embed_passages(texts)
        path.parent.mkdir(parents=True, exist_ok=True)
        np.save(path, vectors)
        return vectors

    def embed_query(self, text: str) -> Vectors:
        return self._inner.embed_query(self._query_prefix + text)


def load_chunks(variant: Variant) -> list[Chunk]:
    chunks = [
        chunk
        for path in find_files(CORPUS)
        for chunk in chunk_document(load_document(path, CORPUS), variant.chunk_size)
    ]
    return chunks if variant.headings else [replace(c, heading="") for c in chunks]


def build(variant: Variant) -> tuple[Index, CachedEmbedder]:
    embedder = CachedEmbedder(FastEmbedder(variant.model), variant.query_prefix)
    chunks = load_chunks(variant)
    return Index(chunks, embedder.embed_passages([c.search_text for c in chunks])), embedder


if __name__ == "__main__":
    for variant in VARIANTS:
        print(variant, len(build(variant)[0].chunks), flush=True)
