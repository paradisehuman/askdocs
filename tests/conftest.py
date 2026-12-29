import zlib
from collections.abc import Sequence
from pathlib import Path

import numpy as np
import pytest

from askdocs.embedder import Vectors, normalize
from askdocs.search import tokenize


class FakeEmbedder:
    """Hashes words into buckets: texts sharing words get similar vectors, no download."""

    def __init__(self, name: str = "fake") -> None:
        self.name = name
        self.embedded: list[str] = []

    def embed_passages(self, texts: Sequence[str]) -> Vectors:
        self.embedded.extend(texts)
        vectors = np.zeros((len(texts), 256))
        for row, text in zip(vectors, texts, strict=True):
            for word in tokenize(text):
                row[zlib.crc32(word.encode()) % 256] += 1
        return normalize(vectors)

    def embed_query(self, text: str) -> Vectors:
        return self.embed_passages([text])[0]


@pytest.fixture
def embedder() -> FakeEmbedder:
    return FakeEmbedder()


@pytest.fixture(autouse=True)
def cache(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Keep tests away from the real cache."""
    path = tmp_path_factory.mktemp("cache")
    monkeypatch.setenv("ASKDOCS_CACHE", str(path))
    return path


@pytest.fixture
def docs(tmp_path: Path) -> Path:
    folder = tmp_path / "docs"
    folder.mkdir()
    (folder / "cafe.md").write_text("# Cafe\n\n## Hours\n\nThe cafe opens at nine on Sundays.\n")
    (folder / "garden.txt").write_text("Water the tomatoes every second evening.\n")
    return folder
