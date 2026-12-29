import socket
from typing import Any

import pytest
from fakes import replay

from askdocs.llm import LLMError, OllamaLLM, make_llm


def claude_reply(**changes: Any) -> dict[str, Any]:
    return {
        "id": "msg_1",
        "type": "message",
        "role": "assistant",
        "model": "claude-opus-5-6",
        "content": [
            {"type": "thinking", "thinking": "", "signature": "x"},
            {"type": "text", "text": " Nine [1]. "},
        ],
        "stop_reason": "end_turn",
        "stop_sequence": None,
        "usage": {"input_tokens": 1, "output_tokens": 1},
    } | changes


@pytest.fixture
def claude_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Any) -> pytest.MonkeyPatch:
    for name in ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_PROFILE", "ANTHROPIC_BASE_URL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))  # hides any saved sign-in
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    return monkeypatch


def test_ollama_sends_the_prompt_and_reads_the_reply() -> None:
    with replay(200, {"message": {"content": " Nine [1].\n"}}) as server:
        assert OllamaLLM("tiny", server.url).complete("rules", "question") == "Nine [1]."
    (request,) = server.requests
    assert request["path"] == "/api/chat"
    assert request["body"]["model"] == "tiny"
    assert [m["content"] for m in request["body"]["messages"]] == ["rules", "question"]
    assert request["body"]["stream"] is False


def test_ollama_host_works_without_a_scheme(monkeypatch: pytest.MonkeyPatch) -> None:
    with replay(200, {"message": {"content": "ok"}}) as server:
        monkeypatch.setenv("OLLAMA_HOST", server.url.removeprefix("http://"))
        assert make_llm("ollama").complete("s", "p") == "ok"


def test_ollama_not_running_says_how_to_start_it() -> None:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        url = f"http://127.0.0.1:{s.getsockname()[1]}"
    with pytest.raises(LLMError, match="ollama serve"):
        OllamaLLM("tiny", url).complete("s", "p")


@pytest.mark.parametrize(
    ("status", "body", "message"),
    [(404, {}, "ollama pull tiny"), (500, {"error": "boom"}, "500"), (200, {}, "did not reply")],
)
def test_ollama_errors(status: int, body: Any, message: str) -> None:
    with replay(status, body) as server, pytest.raises(LLMError, match=message):
        OllamaLLM("tiny", server.url).complete("s", "p")


def test_claude_sends_the_prompt_and_reads_the_reply(claude_env: pytest.MonkeyPatch) -> None:
    with replay(200, claude_reply()) as server:
        claude_env.setenv("ANTHROPIC_BASE_URL", server.url)
        assert make_llm("claude").complete("rules", "question") == "Nine [1]."
    body = server.requests[0]["body"]
    assert body["model"] == "claude-opus-5-6"
    assert body["system"] == "rules"
    assert body["fallbacks"] == "default"


@pytest.mark.parametrize(
    ("status", "body", "message"),
    [
        (200, claude_reply(stop_reason="refusal", content=[]), "declined"),
        (200, claude_reply(stop_reason="max_tokens"), "cut off"),
        (401, {"error": {"type": "authentication_error", "message": "no"}}, "credentials"),
        (404, {"error": {"type": "not_found_error", "message": "no"}}, "no model named"),
        (400, {"error": {"type": "invalid_request_error", "message": "bad"}}, "400"),
    ],
)
def test_claude_errors(
    claude_env: pytest.MonkeyPatch, status: int, body: Any, message: str
) -> None:
    with replay(status, body) as server:
        claude_env.setenv("ANTHROPIC_BASE_URL", server.url)
        with pytest.raises(LLMError, match=message):
            make_llm("claude").complete("s", "p")


def test_claude_without_credentials(claude_env: pytest.MonkeyPatch) -> None:
    claude_env.delenv("ANTHROPIC_API_KEY")
    with pytest.raises(LLMError, match="ANTHROPIC_API_KEY"):
        make_llm("claude").complete("s", "p")


def test_unknown_provider() -> None:
    with pytest.raises(LLMError, match="ollama, claude"):
        make_llm("other")
