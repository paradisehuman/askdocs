from pathlib import Path

import numpy as np
import pytest
from conftest import FakeEmbedder

from askdocs.index import index_path, sync


def test_first_sync_indexes_everything(docs: Path, embedder: FakeEmbedder) -> None:
    index, report = sync(docs, embedder)
    assert (report.added, report.unchanged) == (2, 0)
    assert [c.location for c in index.chunks] == ["cafe.md:5", "garden.txt:1"]
    assert index.vectors.shape == (2, 256)
    assert index.vectors.dtype == np.float32


def test_second_sync_embeds_nothing(docs: Path, embedder: FakeEmbedder) -> None:
    first, _ = sync(docs, embedder)
    embedder.embedded.clear()
    second, report = sync(docs, embedder)
    assert embedder.embedded == []
    assert report.unchanged == 2
    assert second.chunks == first.chunks
    assert np.array_equal(second.vectors, first.vectors)


def test_only_changed_files_are_embedded(docs: Path, embedder: FakeEmbedder) -> None:
    sync(docs, embedder)
    embedder.embedded.clear()
    (docs / "garden.txt").write_text("Plant garlic in autumn.")
    (docs / "cafe.md").unlink()
    (docs / "new.md").write_text("Fresh text.")
    index, report = sync(docs, embedder)
    assert (report.added, report.updated, report.removed) == (1, 1, 1)
    assert embedder.embedded == ["Plant garlic in autumn.", "Fresh text."]
    assert [c.source for c in index.chunks] == ["garden.txt", "new.md"]


@pytest.mark.parametrize(("model", "chunk_size"), [("other", 1000), ("fake", 20)])
def test_new_settings_rebuild_the_index(docs: Path, model: str, chunk_size: int) -> None:
    sync(docs, FakeEmbedder())
    _, report = sync(docs, FakeEmbedder(model), chunk_size=chunk_size)
    assert (report.added, report.unchanged) == (2, 0)


def test_unreadable_file_is_reported_and_others_still_load(
    docs: Path, embedder: FakeEmbedder
) -> None:
    (docs / "broken.pdf").write_bytes(b"nope")
    index, report = sync(docs, embedder)
    assert list(report.failed) == ["broken.pdf"]
    assert len(index.chunks) == 2


def test_empty_folder(tmp_path: Path, embedder: FakeEmbedder) -> None:
    index, _ = sync(tmp_path, embedder)
    assert index.chunks == []


def test_missing_folder(tmp_path: Path, embedder: FakeEmbedder) -> None:
    with pytest.raises(NotADirectoryError):
        sync(tmp_path / "nope", embedder)


def test_documents_folder_is_not_written_to(docs: Path, embedder: FakeEmbedder) -> None:
    before = sorted(docs.rglob("*"))
    sync(docs, embedder)
    assert sorted(docs.rglob("*")) == before
    assert index_path(docs).exists()
