"""Turn text into vectors with a small model that runs locally."""

import os
from collections.abc import Sequence
from functools import cached_property
from pathlib import Path
from typing import Any, Protocol

import numpy as np
from numpy.typing import NDArray

DEFAULT_EMBED_MODEL = "BAAI/bge-small-en-v1.5"

Vectors = NDArray[np.float32]


class Embedder(Protocol):
    """Anything that maps texts to unit-length vectors, one row per text."""

    @property
    def name(self) -> str: ...

    def embed_passages(self, texts: Sequence[str]) -> Vectors: ...

    def embed_query(self, text: str) -> Vectors: ...


def cache_dir() -> Path:
    """Where indexes and downloaded models live."""
    if custom := os.environ.get("ASKDOCS_CACHE"):
        return Path(custom).expanduser()
    return Path(os.environ.get("XDG_CACHE_HOME", "~/.cache")).expanduser() / "askdocs"


class FastEmbedder:
    """Runs an ONNX model on the CPU. Downloads it on first use, then works offline."""

    def __init__(self, name: str = DEFAULT_EMBED_MODEL) -> None:
        self.name = name

    @cached_property
    def _model(self) -> Any:
        # Importing fastembed takes a while, so commands that never embed skip it.
        from fastembed import TextEmbedding

        return TextEmbedding(self.name, cache_dir=str(cache_dir() / "models"))

    def embed_passages(self, texts: Sequence[str]) -> Vectors:
        # Batches are padded to their longest text, so similar lengths go together.
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        rows = self._model.passage_embed([texts[i] for i in order], batch_size=16)
        vectors = np.stack(list(rows))
        result = np.empty_like(vectors)
        result[order] = vectors
        return normalize(result)

    def embed_query(self, text: str) -> Vectors:
        vector: Vectors = normalize(np.stack(list(self._model.query_embed([text]))))[0]
        return vector


def normalize(vectors: NDArray[Any]) -> Vectors:
    lengths = np.linalg.norm(vectors, axis=1, keepdims=True)
    result: Vectors = (vectors / np.maximum(lengths, 1e-12)).astype(np.float32)
    return result
