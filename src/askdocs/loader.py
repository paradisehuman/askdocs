"""Read a folder of documents into plain text."""

import hashlib
import os
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PyPdfError

SUPPORTED = {".txt", ".md", ".markdown", ".pdf"}


class LoadError(Exception):
    """A document exists but its text could not be read."""


@dataclass(frozen=True)
class Section:
    """A run of text. PDFs have one per page; other files have exactly one."""

    text: str
    page: int | None = None


@dataclass(frozen=True)
class Document:
    source: str
    sections: tuple[Section, ...]

    @property
    def is_markdown(self) -> bool:
        return self.source.lower().endswith((".md", ".markdown"))


def find_files(folder: Path) -> Iterator[Path]:
    """Yield supported files in a stable order, skipping hidden files and folders."""
    for root, dirs, files in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            path = Path(root) / name
            if not name.startswith(".") and path.suffix.lower() in SUPPORTED:
                yield path


def file_digest(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def load_document(path: Path, folder: Path) -> Document:
    source = path.relative_to(folder).as_posix()
    if path.suffix.lower() == ".pdf":
        return Document(source, _read_pdf(path))
    # A stray byte in one file should not stop the whole folder from loading.
    return Document(source, (Section(path.read_text(encoding="utf-8-sig", errors="replace")),))


def _read_pdf(path: Path) -> tuple[Section, ...]:
    try:
        pages = [page.extract_text() for page in PdfReader(path).pages]
    except (PyPdfError, ValueError, KeyError) as e:
        raise LoadError(f"could not read PDF: {e}") from e
    sections = tuple(Section(text, n) for n, text in enumerate(pages, 1) if text.strip())
    if not sections:
        raise LoadError("no text found; a scanned PDF needs OCR first")
    return sections
