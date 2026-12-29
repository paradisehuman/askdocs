import json
from pathlib import Path

import pytest
from conftest import FakeEmbedder
from fakes import FakeLLM
from typer.testing import CliRunner

from askdocs import cli
from askdocs.llm import LLMError


@pytest.fixture(autouse=True)
def no_models(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "make_embedder", FakeEmbedder)


def run(*args: object):
    return CliRunner().invoke(cli.app, [str(a) for a in args])


def test_search_prints_locations(docs: Path) -> None:
    result = run("search", docs, "water the tomatoes")
    assert result.exit_code == 0
    assert "[1] garden.txt:1" in result.stdout


def test_long_lines_fit_the_terminal(docs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("COLUMNS", "50")
    (docs / "long.txt").write_text("zebra " * 40)
    result = run("search", docs, "zebra", "-k", 1)
    assert max(len(line) for line in result.stdout.splitlines()) <= 50


def test_ask_prints_only_cited_sources(docs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "make_llm", lambda *_: FakeLLM("At nine [1]."))
    result = run("ask", docs, "when does the cafe open on Sundays")
    assert result.exit_code == 0
    assert "At nine [1]." in result.stdout
    assert "[1] cafe.md:5" in result.stdout
    assert "garden.txt" not in result.stdout


def test_ask_without_a_model_suggests_search(docs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(*_: object) -> FakeLLM:
        raise LLMError("no server")

    monkeypatch.setattr(cli, "make_llm", broken)
    result = run("ask", docs, "when")
    assert result.exit_code == 1
    assert "no server" in result.stderr
    assert "askdocs search" in result.stderr


def test_folder_without_documents(tmp_path: Path) -> None:
    result = run("search", tmp_path, "anything")
    assert result.exit_code == 1
    assert "no text found" in result.stderr


def test_skipped_files_are_named(docs: Path) -> None:
    (docs / "broken.pdf").write_bytes(b"nope")
    result = run("search", docs, "water")
    assert result.exit_code == 0
    assert "Skipped broken.pdf" in result.stderr


@pytest.mark.parametrize(("minimum", "exit_code"), [("1.0", 0), (None, 0)])
def test_eval_passes(docs: Path, tmp_path: Path, minimum: str | None, exit_code: int) -> None:
    file = tmp_path / "q.jsonl"
    evidence = [{"source": "garden.txt", "quote": "every second evening"}]
    file.write_text(json.dumps({"question": "water tomatoes", "evidence": evidence}))
    result = run("eval", docs, file, *(["--min-hit5", minimum] if minimum else []))
    assert result.exit_code == exit_code
    assert "hit@1   100.0%" in result.stdout


def test_eval_fails_below_the_minimum(
    docs: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(cli.Searcher, "search", lambda *_: [])
    file = tmp_path / "q.jsonl"
    evidence = [{"source": "garden.txt", "quote": "every second evening"}]
    file.write_text(json.dumps({"question": "water tomatoes", "evidence": evidence}))
    result = run("eval", docs, file, "--min-hit5", "0.5")
    assert result.exit_code == 1
    assert "below the required" in result.stderr


def test_version() -> None:
    assert run("--version").stdout.startswith("askdocs ")
