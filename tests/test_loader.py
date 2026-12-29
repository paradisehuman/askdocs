from pathlib import Path

import pytest

from askdocs.loader import LoadError, find_files, load_document


def write_pdf(path: Path, pages: list[str]) -> None:
    """Write a minimal PDF by hand, so tests need no PDF-writing library."""
    objects = ["<< /Type /Catalog /Pages 2 0 R >>"]
    kids = " ".join(f"{4 + 2 * i} 0 R" for i in range(len(pages)))
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(pages)} >>")
    objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    for i, text in enumerate(pages):
        stream = f"BT /F1 12 Tf 72 720 Td ({text}) Tj ET"
        objects.append(
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 3 0 R >> >> /Contents {5 + 2 * i} 0 R >>"
        )
        objects.append(f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream")
    out, offsets = b"%PDF-1.4\n", []
    for n, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{n} 0 obj\n{body}\nendobj\n".encode()
    xref = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{o:010} 00000 n \n".encode() for o in offsets)
    out += f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode()
    path.write_bytes(out)


def test_finds_supported_files_and_skips_hidden_ones(tmp_path: Path) -> None:
    for name in ["b.md", "a.txt", "sub/c.PDF", "image.png", ".hidden.md", ".git/d.md"]:
        file = tmp_path / name
        file.parent.mkdir(exist_ok=True)
        file.touch()
    found = [p.relative_to(tmp_path).as_posix() for p in find_files(tmp_path)]
    assert found == ["a.txt", "b.md", "sub/c.PDF"]


def test_source_is_relative_to_the_folder(tmp_path: Path) -> None:
    (tmp_path / "sub").mkdir()
    file = tmp_path / "sub" / "note.txt"
    file.write_text("hello")
    document = load_document(file, tmp_path)
    assert document.source == "sub/note.txt"
    assert document.sections[0].text == "hello"


def test_invalid_utf8_does_not_fail(tmp_path: Path) -> None:
    file = tmp_path / "latin.txt"
    file.write_bytes(b"caf\xe9 opens at nine")
    assert "opens at nine" in load_document(file, tmp_path).sections[0].text


def test_pdf_keeps_page_numbers(tmp_path: Path) -> None:
    file = tmp_path / "report.pdf"
    write_pdf(file, ["First page", "", "Third page"])
    sections = load_document(file, tmp_path).sections
    assert [(s.page, s.text.strip()) for s in sections] == [(1, "First page"), (3, "Third page")]


def test_pdf_without_text_says_why(tmp_path: Path) -> None:
    file = tmp_path / "scan.pdf"
    write_pdf(file, [""])
    with pytest.raises(LoadError, match="OCR"):
        load_document(file, tmp_path)


def test_broken_pdf_raises_load_error(tmp_path: Path) -> None:
    file = tmp_path / "broken.pdf"
    file.write_bytes(b"this is not a pdf")
    with pytest.raises(LoadError):
        load_document(file, tmp_path)
