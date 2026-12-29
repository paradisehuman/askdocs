"""Keep passages and their vectors in a SQLite file, updating only what changed."""

import hashlib
import sqlite3
from collections.abc import Callable
from contextlib import closing
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from askdocs.chunker import DEFAULT_CHUNK_SIZE, Chunk, chunk_document
from askdocs.embedder import Embedder, Vectors, cache_dir
from askdocs.loader import LoadError, file_digest, find_files, load_document

# Raise this when the tables or the way passages are cut change, to force a rebuild.
_FORMAT = "1"

_SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS files (source TEXT PRIMARY KEY, digest TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS chunks (
    source TEXT NOT NULL REFERENCES files (source) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    text TEXT NOT NULL,
    start_line INTEGER NOT NULL,
    end_line INTEGER NOT NULL,
    heading TEXT NOT NULL,
    page INTEGER,
    vector BLOB NOT NULL,
    PRIMARY KEY (source, position)
);
"""


@dataclass
class SyncReport:
    added: int = 0
    updated: int = 0
    removed: int = 0
    unchanged: int = 0
    failed: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Index:
    chunks: list[Chunk]
    vectors: Vectors


def index_path(folder: Path) -> Path:
    """Indexes live in the cache, so the documents folder is never written to."""
    key = hashlib.sha256(str(folder.resolve()).encode()).hexdigest()[:16]
    return cache_dir() / "indexes" / f"{key}.db"


def sync(
    folder: Path,
    embedder: Embedder,
    *,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    db_path: Path | None = None,
    on_file: Callable[[str], None] = lambda source: None,
) -> tuple[Index, SyncReport]:
    """Bring the index for a folder up to date and return it."""
    if not folder.is_dir():
        raise NotADirectoryError(f"{folder} is not a folder")
    db_path = db_path or index_path(folder)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    report = SyncReport()
    with closing(sqlite3.connect(db_path)) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.executescript(_SCHEMA)
        _reset_if_settings_changed(db, f"{_FORMAT}|{embedder.name}|{chunk_size}")
        known = dict(db.execute("SELECT source, digest FROM files"))
        seen = set()
        for path in find_files(folder):
            source = path.relative_to(folder).as_posix()
            try:
                digest = file_digest(path)
                if known.get(source) == digest:
                    seen.add(source)
                    report.unchanged += 1
                    continue
                on_file(source)
                chunks = chunk_document(load_document(path, folder), chunk_size)
            except (LoadError, OSError) as e:
                report.failed[source] = str(e)
                continue
            _store(db, source, digest, chunks, embedder)
            seen.add(source)
            if source in known:
                report.updated += 1
            else:
                report.added += 1
        # A file that can no longer be read is dropped too: its old text may be wrong.
        for source in known.keys() - seen:
            with db:
                db.execute("DELETE FROM files WHERE source = ?", (source,))
            report.removed += 1
        return _load(db), report


def _reset_if_settings_changed(db: sqlite3.Connection, settings: str) -> None:
    """Vectors from different models or passage sizes cannot be mixed."""
    if db.execute("SELECT value FROM settings").fetchall() != [(settings,)]:
        with db:
            db.execute("DELETE FROM files")
            db.execute("DELETE FROM settings")
            db.execute("INSERT INTO settings VALUES (?)", (settings,))


def _store(
    db: sqlite3.Connection, source: str, digest: str, chunks: list[Chunk], embedder: Embedder
) -> None:
    vectors = list(embedder.embed_passages([c.search_text for c in chunks])) if chunks else []
    # One transaction per file: stopping halfway keeps finished files and nothing partial.
    with db:
        db.execute("DELETE FROM files WHERE source = ?", (source,))
        db.execute("INSERT INTO files VALUES (?, ?)", (source, digest))
        db.executemany(
            "INSERT INTO chunks VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (source, i, c.text, c.start_line, c.end_line, c.heading, c.page, v.tobytes())
                for i, (c, v) in enumerate(zip(chunks, vectors, strict=True))
            ],
        )


def _load(db: sqlite3.Connection) -> Index:
    rows = db.execute(
        "SELECT source, text, start_line, end_line, heading, page, vector"
        " FROM chunks ORDER BY source, position"
    ).fetchall()
    if not rows:
        return Index([], np.empty((0, 0), dtype=np.float32))
    return Index(
        [Chunk(*row[:6]) for row in rows],
        np.stack([np.frombuffer(row[6], dtype=np.float32) for row in rows]),
    )
