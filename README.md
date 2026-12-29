# askdocs

[![CI](https://github.com/paradisehuman/askdocs/actions/workflows/ci.yml/badge.svg)](https://github.com/paradisehuman/askdocs/actions/workflows/ci.yml)

Ask questions about your own documents and see which passages each answer came from.
It reads Markdown, plain text and PDF files, and search runs entirely on your computer.

![Searching a folder and measuring accuracy in a terminal](docs/demo.gif)

The demo shows search and its accuracy test, which need no language model.

## Quick start

You need [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/paradisehuman/askdocs && cd askdocs
uv sync --all-extras

# Find matching passages. The first run downloads a small embedding model.
uv run askdocs search ~/notes "When does the lease end?"
```

To get written answers, choose where the language model runs:

```sh
# Free and local, with Ollama (https://ollama.com)
ollama pull llama3.2:3b
uv run askdocs ask ~/notes "When does the lease end?"

# Or Claude, which charges per use and is sent the matching passages
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
uv run askdocs ask ~/notes "When does the lease end?" --llm claude
```

| Command | What it does |
|---|---|
| `askdocs search FOLDER QUESTION` | Shows the best matching passages |
| `askdocs ask FOLDER QUESTION` | Answers, then shows the passages it cited |
| `askdocs serve FOLDER` | Opens a web page and JSON API on http://127.0.0.1:8000 |
| `askdocs eval FOLDER QUESTIONS` | Measures accuracy on your own test questions |

Add `--rerank` to any of them for [better results](#benchmarks) at about 240 ms more per question.
Run a command with `--help` for all options.

### Docker

This starts the web page together with Ollama and downloads the model (about 2 GB) once:

```sh
DOCS=~/notes docker compose up
```

The web page has no login. Compose publishes it to your own computer only; think twice before
changing that.

## How it works

```mermaid
flowchart LR
    subgraph Indexing["Indexing (only new and changed files)"]
        F[Folder<br>.md .txt .pdf] --> L[Loader] --> C[Chunker<br>keeps lines, pages, headings]
        C --> E[Embedding model] --> DB[(SQLite)]
    end
    subgraph Asking
        Q[Question] --> V[Vector search]
        Q --> K[Keyword search<br>BM25]
        V --> R[Rank fusion]
        K --> R
        R -.->|--rerank| X[Reranker]
        R --> P[Top 5 passages]
        X -.-> P
        P --> M[Ollama or Claude] --> A[Answer]
        A --> CH[Citation check]
    end
    DB --> V
    DB --> K
```

## Benchmarks

### Finding the right passage

The test set is 84 questions about 80 pages of
[Homebrew's documentation](evals/corpus) (1,527 passages): 72 with an answer in the docs, and 12
without. Half of the 72 reuse the docs' wording. The other half avoid it on purpose, the way
people ask when they don't know the right terms.

I compared settings on 36 *dev* questions, then ran each one once on 36 held-out *test* questions.
**hit@5** is how often a passage containing the answer is in the top 5. **MRR** rewards ranking it
higher. Times are from an M1 Pro.

| Setting | dev hit@1 | dev hit@5 | dev MRR | test hit@1 | test hit@5 | test MRR | ms per query |
|---|---|---|---|---|---|---|---|
| **Default**: hybrid search, 1000-character passages, headings | 53% | 75% | 0.639 | 53% | 72% | 0.609 | 5 |
| **`--rerank`** | 67% | 83% | 0.719 | **69%** | **81%** | **0.745** | 244 |
| Vectors only | 58% | 81% | 0.661 | 53% | 69% | 0.593 | 4 |
| Keywords only (BM25) | 47% | 64% | 0.533 | 44% | 53% | 0.491 | <1 |
| Without headings | 44% | 75% | 0.562 | 58% | 69% | 0.635 | 4 |
| 500-character passages | 47% | 72% | 0.583 | 47% | 67% | 0.553 | 5 |
| 2000-character passages | 58% | 83% | 0.687 | 50% | 72% | 0.611 | 4 |
| all-MiniLM-L6-v2 embeddings | 47% | 81% | 0.609 | 58% | 75% | 0.652 | 3 |
| Query prefix suggested for bge models | 50% | 78% | 0.621 | 56% | 78% | 0.646 | 6 |
| 2000-character passages and reranker | 58% | 78% | 0.670 | 58% | 78% | 0.674 | 314 |

[Full results](evals/results) include confidence intervals and the questions it missed.

**The weak spot is reworded questions.** On the test questions, the default finds 100% of answers
in the top 5 when the question shares the docs' words, but only 44% when it doesn't. The reranker
raises that to 61%.

### Answering

`llama3.2:3b`, a small local model, answered all 84 questions from the top 5 passages. Claude read
each answer and [graded it](evals/results/answer-grades.md) against the labelled passage.

| | Default | `--rerank` |
|---|---|---|
| **Correct** | 47 of 72 (65%) | **52 of 72 (72%)** |
| Wrong | 12 (17%) | 7 (10%) |
| Said it couldn't find the answer | 13 (18%) | 13 (18%) |
| Correct when the question shares the docs' words | 33 of 36 | 34 of 36 |
| Correct when it doesn't | 14 of 36 | 18 of 36 |
| Refused a question the docs can't answer | 12 of 12 | 12 of 12 |
| Cites a passage labelled as right | 38 of 72 (53%) | 41 of 72 (57%) |
| Median time per answer | 21 s | 21 s |

- **Check the cited passage.** About a quarter of the correct answers cite a passage that isn't
  labelled as right. Sometimes that passage does support the answer; often the model gave the
  wrong number.
- **A right citation doesn't make an answer right.** Asked what a setting does *not* stop, the
  model named the correct command, cited the correct passage and said it *does* stop it.
- **Reworded questions are the weak spot here too**, mostly because search misses the passage.
- **It is slow in Docker on a Mac**, where the model can't use the graphics chip. These times are
  from an M1 Pro. Ollama installed directly on macOS can use it.

### What didn't work

- **Longer passages.** 2000 characters looked better on dev, but the gain vanished on test, and
  the model has to read about 45% more text.
- **Shorter passages.** 500 characters scored lower on both sets.
- **Longer passages with the reranker.** Two changes that each helped on dev did worse together
  than the reranker alone.
- **Headings, probably.** Searching headings along with the text looked like a clear win on dev
  (MRR +0.076). On test it was slightly worse. I kept them because they cost nothing, but I can't
  claim they help.
- **Hybrid search, partly.** It clearly beats keywords alone. Its lead over vectors alone is
  within the noise.

### How far to trust these numbers

- With 36 questions per set, one question is worth almost 3 points. Only large differences mean
  anything. On test, the reranker's gain is outside the noise (MRR +0.135, 95% interval +0.037 to
  +0.241).
- An AI model (Claude) wrote the questions and labels, from randomly sampled passages.
- Some passages that answer a question were missing from the first labels. I added those I found
  by reading the top results, for both sets, before the test run.
- Claude also graded the answers, so a person might judge some of them differently. Every
  [answer](evals/results/answers-llama3.2-3b.md) and
  [grade](evals/results/answer-grades.md) is in the repository.
- The answer scores cover one small model, run once. The gap between 47 and 52 correct is only
  5 questions, too few to be sure of. Most of the 12 questions without an answer are about other
  topics entirely, which makes them easy to refuse.
- Answers from Claude are not benchmarked. That connection is only tested against a fake server.

To reproduce the search table, run `uv run python evals/benchmark.py`, and add `--split test` for
the second set. For the answers, start Ollama and run `uv run python evals/answers.py`, with and
without `--rerank`. The *correct* and *wrong* rows are graded by reading, not by the script.

## Design decisions

**Labels are quotes, not passage numbers.** Each test question points to a sentence in a document.
The labels stay valid when the way documents are split changes, so different splits can be
compared fairly.

**Citations are checked in code.** The model gets numbered passages and must cite them. askdocs
warns when an answer cites a number that doesn't exist, or cites nothing. It can't tell whether a
cited passage truly supports the sentence, so it prints the passages for you to read.

**No vector database.** Comparing a question with all 1,527 passages takes a few milliseconds
with NumPy. SQLite stores the vectors in one file, and there is no server to run. Millions of
passages would need a proper vector index.

**Rank fusion instead of adding scores.** BM25 scores and cosine similarities are on different
scales. Fusion uses only the position in each list, so there are no weights to tune.

**Only changed files are re-embedded.** Embedding the test documents takes about 30 seconds;
checking that nothing changed takes about 10 ms. A new embedding model or passage size triggers a
full rebuild, because old and new vectors can't be compared.

**Your documents folder is never written to.** Indexes and models live in `~/.cache/askdocs`, or
wherever `ASKDOCS_CACHE` points.

**Search still works when the model doesn't.** If Ollama isn't running, the web page shows the
matching passages and says how to fix the problem.

**The reranker is optional.** It is the most accurate setting, but needs a second model download
and makes search about 50 times slower. That matters for `search`, and much less for `ask`, where
the language model takes most of the time.

## Limits

- Scanned PDFs have no text to read, so they are skipped with a message. Run OCR on them first.
- The embedding model and reranker are made for English.
- Each question stands alone; there is no chat history.
- With `--llm claude`, the matching passages leave your computer, and the default model there
  (Claude Opus 5.6) requires 30-day data retention. With Ollama, nothing leaves.

## Development

```sh
uv sync --all-extras
uv run pytest            # uses fake models, so there is nothing to download
uv run ruff check && uv run mypy
```

CI runs these on Python 3.12 to 3.14 and tests the Docker image. It also runs the benchmark
questions with the real embedding model, and fails if hit@5 drops below 70%.

## Licence

[MIT](LICENSE). The documents in `evals/corpus` belong to Homebrew's contributors and are included
unchanged under the [BSD 2-Clause licence](evals/corpus/LICENSE).
