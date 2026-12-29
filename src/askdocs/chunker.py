"""Split documents into passages small enough to search and cite.

Passages follow the document's own structure: a passage never crosses a Markdown
heading, and a paragraph, list or code block is only cut when it is too long to fit.
"""

import re
from collections.abc import Iterator
from dataclasses import dataclass

from askdocs.loader import Document

DEFAULT_CHUNK_SIZE = 1000

_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
_FENCE = re.compile(r"^\s*(```+|~~~+)")
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


@dataclass(frozen=True)
class Chunk:
    source: str
    text: str
    start_line: int
    end_line: int
    heading: str = ""
    page: int | None = None

    @property
    def location(self) -> str:
        """Where a reader can find this passage, such as ``guide.md:10-14``."""
        if self.page is not None:
            return f"{self.source}, page {self.page}"
        if self.start_line == self.end_line:
            return f"{self.source}:{self.start_line}"
        return f"{self.source}:{self.start_line}-{self.end_line}"

    @property
    def search_text(self) -> str:
        """The passage with its headings, which often hold the words people search for."""
        return f"{self.heading}\n{self.text}" if self.heading else self.text


@dataclass(frozen=True)
class _Block:
    text: str
    start: int
    end: int


def chunk_document(document: Document, max_chars: int = DEFAULT_CHUNK_SIZE) -> list[Chunk]:
    if max_chars < 1:
        raise ValueError("max_chars must be at least 1")
    chunks = []
    for section in document.sections:
        for heading, blocks in _split_sections(section.text, document.is_markdown):
            for text, start, end in _pack(blocks, max_chars):
                chunks.append(Chunk(document.source, text, start, end, heading, section.page))
    return chunks


def _split_sections(text: str, markdown: bool) -> Iterator[tuple[str, list[_Block]]]:
    """Yield (heading path, blocks) for each stretch of text between headings."""
    path: list[tuple[int, str]] = []
    blocks: list[_Block] = []
    current: list[str] = []
    start = 1
    fence = ""

    def close_block(end: int) -> None:
        if current:
            blocks.append(_Block("\n".join(current), start, end))
            current.clear()

    for number, line in enumerate(text.splitlines(), 1):
        if markdown and (marker := _FENCE.match(line)):
            if not fence:
                fence = marker[1]
            elif marker[1].startswith(fence):
                fence = ""
        heading = _HEADING.match(line) if markdown and not fence else None
        if heading:
            close_block(number - 1)
            if blocks:
                yield " > ".join(title for _, title in path), blocks
                blocks = []
            level = len(heading[1])
            path = [(lv, title) for lv, title in path if lv < level]
            path.append((level, heading[2]))
        elif not line.strip() and not fence:
            close_block(number - 1)
        else:
            if not current:
                start = number
            current.append(line.rstrip())
    close_block(len(text.splitlines()))
    if blocks:
        yield " > ".join(title for _, title in path), blocks


def _pack(blocks: list[_Block], max_chars: int) -> Iterator[tuple[str, int, int]]:
    """Join neighbouring blocks until the next one would not fit."""
    group: list[_Block] = []
    size = 0
    for block in (piece for b in blocks for piece in _shrink(b, max_chars)):
        if group and size + 2 + len(block.text) > max_chars:
            yield "\n\n".join(b.text for b in group), group[0].start, group[-1].end
            group, size = [], 0
        size += len(block.text) + (2 if group else 0)
        group.append(block)
    if group:
        yield "\n\n".join(b.text for b in group), group[0].start, group[-1].end


def _shrink(block: _Block, max_chars: int) -> Iterator[_Block]:
    """Cut a block that is too long: between lines, then sentences, then characters."""
    if len(block.text) <= max_chars:
        yield block
        return
    pieces: list[tuple[str, int]] = []
    for offset, line in enumerate(block.text.split("\n")):
        parts = [line] if len(line) <= max_chars else _SENTENCE_END.split(line)
        for part in parts:
            for i in range(0, max(len(part), 1), max_chars):
                pieces.append((part[i : i + max_chars], block.start + offset))
    text, first, last = pieces[0][0], pieces[0][1], pieces[0][1]
    for piece, line_number in pieces[1:]:
        if len(text) + 1 + len(piece) > max_chars:
            yield _Block(text, first, last)
            text, first = piece, line_number
        else:
            text += (" " if line_number == last else "\n") + piece
        last = line_number
    yield _Block(text, first, last)
