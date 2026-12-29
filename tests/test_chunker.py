import pytest

from askdocs.chunker import chunk_document
from askdocs.loader import Document, Section


def chunk(text: str, max_chars: int = 1000, source: str = "doc.md"):
    return chunk_document(Document(source, (Section(text),)), max_chars)


def test_headings_split_chunks_and_form_a_path() -> None:
    chunks = chunk("# Guide\n\nIntro.\n\n## Setup\n\nStep one.\n\n# Other\n\nEnd.\n")
    assert [(c.heading, c.text) for c in chunks] == [
        ("Guide", "Intro."),
        ("Guide > Setup", "Step one."),
        ("Other", "End."),
    ]


def test_line_numbers_point_at_the_text() -> None:
    text = "# Title\n\nfirst\nsecond\n\nthird\n"
    (only,) = chunk(text)
    assert (only.start_line, only.end_line) == (3, 6)
    assert only.location == "doc.md:3-6"


def test_hash_inside_code_fence_is_not_a_heading() -> None:
    text = "# Real\n\n```sh\n# a comment\n\nrun me\n```\n"
    (only,) = chunk(text)
    assert only.heading == "Real"
    assert "# a comment\n\nrun me" in only.text


def test_hash_in_plain_text_is_not_a_heading() -> None:
    (only,) = chunk("# not a heading\n", source="notes.txt")
    assert only.heading == ""
    assert only.text == "# not a heading"


def test_paragraphs_are_packed_up_to_the_limit() -> None:
    chunks = chunk("aaaa\n\nbbbb\n\ncccc\n", max_chars=10)
    assert [c.text for c in chunks] == ["aaaa\n\nbbbb", "cccc"]


@pytest.mark.parametrize("max_chars", [1, 7, 50, 200])
def test_no_chunk_is_too_long_and_no_word_is_lost(max_chars: int) -> None:
    text = "One sentence here. Another one follows!\nNew line\n\n" + "x" * 120 + "\n\nLast words.\n"
    chunks = chunk(text, max_chars)
    assert all(len(c.text) <= max_chars for c in chunks)
    squash = "".join(text.split())
    assert "".join("".join(c.text.split()) for c in chunks) == squash


def test_long_single_line_paragraph_breaks_between_sentences() -> None:
    chunks = chunk("First sentence. Second sentence. Third one.", max_chars=33)
    assert [c.text for c in chunks] == ["First sentence. Second sentence.", "Third one."]
    assert all(c.start_line == c.end_line == 1 for c in chunks)


def test_pdf_chunks_cite_the_page() -> None:
    document = Document("report.pdf", (Section("alpha", 1), Section("beta", 4)))
    assert [c.location for c in chunk_document(document)] == [
        "report.pdf, page 1",
        "report.pdf, page 4",
    ]


def test_empty_document_has_no_chunks() -> None:
    assert chunk("\n\n  \n") == []
