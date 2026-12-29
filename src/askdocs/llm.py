"""Talk to a language model: a local one through Ollama, or Claude."""

import os
from typing import Protocol

import httpx

DEFAULT_MODELS = {"ollama": "llama3.2:3b", "claude": "claude-opus-5-6"}


class LLMError(Exception):
    """The model could not answer. The message tells the user what to do about it."""


class LLM(Protocol):
    @property
    def name(self) -> str: ...

    def complete(self, system: str, prompt: str) -> str: ...


def make_llm(provider: str, model: str | None = None) -> LLM:
    if provider not in DEFAULT_MODELS:
        raise LLMError(f"unknown LLM {provider!r}; choose from {', '.join(DEFAULT_MODELS)}")
    model = model or DEFAULT_MODELS[provider]
    return OllamaLLM(model) if provider == "ollama" else ClaudeLLM(model)


class OllamaLLM:
    def __init__(self, model: str, host: str | None = None, timeout: float = 300) -> None:
        self.name = model
        host = host or os.environ.get("OLLAMA_HOST") or "http://localhost:11434"
        self._host = (host if "://" in host else f"http://{host}").rstrip("/")
        self._timeout = timeout

    def complete(self, system: str, prompt: str) -> str:
        body = {
            "model": self.name,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "stream": False,
            # Ollama cuts long prompts to its small default context without saying so.
            "options": {"temperature": 0, "num_ctx": 8192},
        }
        try:
            response = httpx.post(f"{self._host}/api/chat", json=body, timeout=self._timeout)
        except httpx.TimeoutException as e:
            raise LLMError(f"Ollama took longer than {self._timeout:.0f} seconds") from e
        except httpx.TransportError as e:
            raise LLMError(f"no Ollama server at {self._host}; start it with: ollama serve") from e
        if response.status_code == 404:
            raise LLMError(
                f"Ollama does not have {self.name}; get it with: ollama pull {self.name}"
            )
        if response.is_error:
            raise LLMError(f"Ollama error {response.status_code}: {response.text[:200]}")
        try:
            return str(response.json()["message"]["content"]).strip()
        except (ValueError, KeyError, TypeError) as e:
            raise LLMError(f"{self._host} did not reply like an Ollama server") from e


class ClaudeLLM:
    def __init__(self, model: str) -> None:
        try:
            import anthropic
        except ImportError as e:
            raise LLMError("Claude needs an extra package: pip install 'askdocs[claude]'") from e
        self.name = model
        self._sdk = anthropic
        self._client = anthropic.Anthropic()

    def complete(self, system: str, prompt: str) -> str:
        sdk = self._sdk
        try:
            response = self._client.beta.messages.create(
                model=self.name,
                max_tokens=16000,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                # Reading a few passages needs little thinking.
                output_config={"effort": "low"},
                # If a safety classifier declines, let the API retry on another model.
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
            )
        except sdk.AuthenticationError as e:
            raise LLMError("Claude rejected the credentials; check ANTHROPIC_API_KEY") from e
        except sdk.NotFoundError as e:
            raise LLMError(f"Claude has no model named {self.name}") from e
        except sdk.RateLimitError as e:
            raise LLMError("Claude's rate limit was reached; try again shortly") from e
        except sdk.APIStatusError as e:
            raise LLMError(f"Claude error {e.status_code}: {e.message}") from e
        except sdk.APIConnectionError as e:
            raise LLMError("could not reach the Claude API; check your connection") from e
        except TypeError as e:
            # The SDK raises this before sending anything when it finds no credentials.
            if "authentication" not in str(e):
                raise
            raise LLMError("no Claude credentials found; set ANTHROPIC_API_KEY") from e
        if response.stop_reason == "refusal":
            raise LLMError("Claude declined to answer this question")
        if response.stop_reason == "max_tokens":
            raise LLMError("Claude's answer was cut off because it was too long")
        return "".join(b.text for b in response.content if b.type == "text").strip()
