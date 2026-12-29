from pathlib import Path

import pytest
from conftest import FakeEmbedder
from fakes import FakeLLM
from fastapi.testclient import TestClient

from askdocs.index import sync
from askdocs.llm import LLM, LLMError
from askdocs.search import Searcher
from askdocs.web import create_app


class BrokenLLM:
    name = "broken"

    def complete(self, system: str, prompt: str) -> str:
        raise LLMError("no server")


def client(docs: Path, llm: LLM, host: str = "127.0.0.1") -> TestClient:
    embedder = FakeEmbedder()
    app = create_app(Searcher(sync(docs, embedder)[0], embedder), llm, "docs", host=host)
    return TestClient(app, base_url="http://localhost")


def test_answer_marks_cited_passages(docs: Path) -> None:
    response = client(docs, FakeLLM()).post("/api/ask", json={"question": "cafe on Sundays"})
    data = response.json()
    assert data["answer"] == "It opens at nine [1]."
    assert data["error"] is None
    first, second = data["passages"]
    assert (first["location"], first["cited"]) == ("cafe.md:5", True)
    assert second["cited"] is False


def test_passages_are_returned_when_the_model_fails(docs: Path) -> None:
    data = client(docs, BrokenLLM()).post("/api/ask", json={"question": "cafe"}).json()
    assert data["answer"] is None
    assert data["error"] == "no server"
    assert data["passages"][0]["location"] == "cafe.md:5"


@pytest.mark.parametrize("question", ["", "   ", "x" * 2001])
def test_bad_questions_are_rejected(docs: Path, question: str) -> None:
    assert client(docs, FakeLLM()).post("/api/ask", json={"question": question}).status_code == 422


def test_status_and_page(docs: Path) -> None:
    web = client(docs, FakeLLM())
    assert web.get("/api/status").json() == {
        "folder": "docs",
        "documents": 2,
        "passages": 2,
        "model": "fake-llm",
    }
    assert "<title>askdocs</title>" in web.get("/").text


def test_other_host_names_are_refused_when_local(docs: Path) -> None:
    attack = {"host": "evil.example"}
    assert client(docs, FakeLLM()).get("/api/status", headers=attack).status_code == 400
    shared = client(docs, FakeLLM(), host="0.0.0.0")
    assert shared.get("/api/status", headers=attack).status_code == 200
