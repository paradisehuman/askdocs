# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

askdocs is a CLI and small web app that answers questions about a folder of Markdown, text and PDF files, with citations. Retrieval runs locally; answers come from Ollama (default) or Claude.

## Commands

```sh
uv sync --all-extras                                  # install, including the optional Claude SDK
uv run pytest                                         # fake models, no downloads or network
uv run pytest tests/test_search.py::test_heading_words_are_searchable   # one test
uv run ruff check && uv run ruff format --check && uv run mypy          # all three run in CI

uv run askdocs search FOLDER "question"               # retrieval only, no LLM needed
uv run askdocs ask FOLDER "question" [--llm claude] [--rerank]
uv run askdocs serve FOLDER                           # http://127.0.0.1:8000
```

Retrieval quality (these download real models on first use):

```sh
uv run askdocs eval evals/corpus evals/questions.jsonl --min-hit5 0.70   # the CI gate
uv run python evals/benchmark.py [--split test] [--misses]               # compare settings
```

mypy is strict but covers only `src`. CI tests Python 3.12 to 3.14, and also builds the Docker image and smoke-tests it.

## Architecture

Indexing, driven by `index.sync()`: `loader` (file → `Document` of `Section`s, one per PDF page) → `chunker` (→ `Chunk`s with line range, heading path and page) → `embedder` → SQLite.

Asking: `search.Searcher` (vector and BM25 rankings → reciprocal rank fusion → optional rerank of the top 20) → `answer.answer_question()` (numbered prompt → LLM → citation check).

`cli.py` and `web.py` are thin layers over the same `Searcher` and `answer_question`. `cli._open()` syncs the index and builds the `Searcher` for every command. `serve` does this once at startup, so document changes need a restart.

Things that span files:

- **Index invalidation.** The index is reset when `_FORMAT` (in `index.py`), the embedder name or the chunk size changes; otherwise only files whose digest changed are re-embedded. Changing how text is loaded, chunked or turned into `Chunk.search_text` leaves existing indexes stale unless you raise `_FORMAT`.
- **`Chunk.text` vs `Chunk.search_text`.** `search_text` prepends the heading path and is what gets embedded, keyword-indexed and reranked. `text` is what users and the LLM see, and what eval quotes are matched against.
- **Vectors are unit length float32**, so `Searcher` uses a plain dot product over all of them in memory. There is deliberately no vector database.
- **Citations are positional.** `[n]` in an answer means `answer.hits[n - 1]`. Refusals are detected by finding the `NO_ANSWER` phrase in the reply, and the system prompt asks for that exact phrase.
- **`LLMError` messages are shown to users** and should say what to do. The CLI prints them and exits; the web API returns the passages with the `error` field set.
- **Swappable models.** `Embedder`, `Reranker` and `LLM` are Protocols. `fastembed` and `anthropic` are imported lazily, because fastembed is slow to import and anthropic is an optional extra.
- **The documents folder is never written to.** Indexes and models live in `~/.cache/askdocs`, or under `ASKDOCS_CACHE`.
- **The web page has no login.** On a local host, `create_app` adds `TrustedHostMiddleware` to block DNS rebinding.

## Tests

`tests/conftest.py` has `FakeEmbedder` (hashed bag of words) and an autouse fixture that points `ASKDOCS_CACHE` at a temp folder. CLI tests monkeypatch `cli.make_embedder` and `cli.make_llm`. LLM clients are tested against a real local HTTP server, `replay()` in `tests/fakes.py`, rather than by mocking the client.

## Evals

- `evals/corpus` is an unmodified copy of Homebrew's docs. Don't edit or reformat it; ruff excludes it.
- Labels in `questions.jsonl` are quotes from the documents, not passage numbers, so they survive chunking changes. `load_questions` fails if a quote isn't in its source file. Empty `evidence` marks a question the documents can't answer.
- Tune on the `dev` split only; `test` is held out. With 36 answerable questions per split, one question is worth almost 3 points, so small differences are noise.
- The README's benchmark table and `evals/results/` record benchmark results, so changes to retrieval defaults can make them out of date.
