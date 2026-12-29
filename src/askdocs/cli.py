"""Command line interface."""

import shutil
import sys
from enum import StrEnum
from pathlib import Path
from typing import Annotated, NoReturn

import typer

from askdocs import __version__
from askdocs.answer import answer_question
from askdocs.embedder import DEFAULT_EMBED_MODEL, Embedder, FastEmbedder
from askdocs.evaluate import (
    QuestionFileError,
    evaluate_answers,
    evaluate_retrieval,
    load_questions,
)
from askdocs.index import sync
from askdocs.llm import LLMError, make_llm
from askdocs.rerank import FastReranker, Reranker
from askdocs.search import Hit, Searcher

app = typer.Typer(
    help="Ask questions about your documents and get answers with sources.",
    no_args_is_help=True,
    add_completion=False,
    pretty_exceptions_enable=False,
)


class ModeName(StrEnum):
    hybrid = "hybrid"
    vector = "vector"
    keyword = "keyword"


class Provider(StrEnum):
    ollama = "ollama"
    claude = "claude"


Folder = Annotated[
    Path,
    typer.Argument(
        help="Folder with .md, .txt and .pdf files.", exists=True, file_okay=False, readable=True
    ),
]
QuestionText = Annotated[str, typer.Argument(help="Your question, in quotes.")]
Top = Annotated[int, typer.Option("--top", "-k", min=1, max=20, help="Passages to use.")]
ModeOption = Annotated[ModeName, typer.Option(help="How to search.")]
EmbedModel = Annotated[
    str, typer.Option(envvar="ASKDOCS_EMBED_MODEL", help="Embedding model, from fastembed's list.")
]
RerankOption = Annotated[
    bool,
    typer.Option(
        "--rerank",
        envvar="ASKDOCS_RERANK",
        help="Reorder results with a second model: slower, better.",
    ),
]
LLMOption = Annotated[
    Provider, typer.Option("--llm", envvar="ASKDOCS_LLM", help="Where the answering model runs.")
]
ModelOption = Annotated[
    str | None,
    typer.Option("--model", envvar="ASKDOCS_MODEL", help="Answering model.", show_default=False),
]


def make_embedder(name: str) -> Embedder:
    """Tests replace this to avoid downloading a model."""
    return FastEmbedder(name)


def make_reranker() -> Reranker:
    return FastReranker()


def _note(message: str) -> None:
    typer.secho(message, fg="bright_black", err=True)


def _fail(message: str) -> NoReturn:
    typer.secho(f"Error: {message}", fg="red", err=True)
    raise typer.Exit(1)


def _open(folder: Path, embed_model: str, rerank: bool) -> Searcher:
    embedder = make_embedder(embed_model)
    index, report = sync(folder, embedder, on_file=lambda source: _note(f"Indexing {source}"))
    for source, reason in report.failed.items():
        typer.secho(f"Skipped {source}: {reason}", fg="yellow", err=True)
    if not index.chunks:
        _fail(f"no text found in {folder}; askdocs reads .md, .txt and .pdf files")
    return Searcher(index, embedder, make_reranker() if rerank else None)


def _print_hits(hits: list[tuple[int, Hit]]) -> None:
    width = max(shutil.get_terminal_size().columns - 5, 40)
    for number, hit in hits:
        typer.echo()
        typer.secho(f"[{number}] {hit.chunk.location}", fg="cyan", bold=True, nl=False)
        typer.secho(f"  {hit.chunk.heading}" if hit.chunk.heading else "", fg="bright_black")
        lines = [line for line in hit.chunk.text.splitlines() if line.strip()]
        for line in lines[:4]:
            typer.echo(f"    {line if len(line) <= width else line[: width - 1] + '…'}")
        if len(lines) > 4:
            typer.secho(f"    … {len(lines) - 4} more lines", fg="bright_black")


@app.command()
def search(
    folder: Folder,
    question: QuestionText,
    top: Top = 5,
    mode: ModeOption = ModeName.hybrid,
    rerank: RerankOption = False,
    embed_model: EmbedModel = DEFAULT_EMBED_MODEL,
) -> None:
    """Show the passages that best match a question. Needs no language model."""
    hits = _open(folder, embed_model, rerank).search(question, top, mode.value)
    if not hits:
        _fail("nothing matched")
    _print_hits(list(enumerate(hits, 1)))


@app.command()
def ask(
    folder: Folder,
    question: QuestionText,
    top: Top = 5,
    mode: ModeOption = ModeName.hybrid,
    llm: LLMOption = Provider.ollama,
    model: ModelOption = None,
    rerank: RerankOption = False,
    embed_model: EmbedModel = DEFAULT_EMBED_MODEL,
) -> None:
    """Answer a question and show the passages the answer came from."""
    hits = _open(folder, embed_model, rerank).search(question, top, mode.value)
    try:
        answer = answer_question(question, hits, make_llm(llm.value, model))
    except LLMError as e:
        _fail(f"{e}\nTo see matching passages without a language model, use: askdocs search")
    typer.echo(answer.text)
    if answer.warning:
        typer.secho(f"\nWarning: {answer.warning}", fg="yellow", err=True)
    if not answer.refused:
        numbers = answer.cited or range(1, len(answer.hits) + 1)
        _print_hits([(n, answer.hits[n - 1]) for n in numbers])


@app.command()
def serve(
    folder: Folder,
    host: Annotated[str, typer.Option(help="Address to listen on.")] = "127.0.0.1",
    port: Annotated[int, typer.Option(min=1, max=65535)] = 8000,
    llm: LLMOption = Provider.ollama,
    model: ModelOption = None,
    rerank: RerankOption = False,
    embed_model: EmbedModel = DEFAULT_EMBED_MODEL,
) -> None:
    """Open a web page for asking questions."""
    import uvicorn

    from askdocs.web import create_app

    try:
        answering_model = make_llm(llm.value, model)
    except LLMError as e:
        _fail(str(e))
    searcher = _open(folder, embed_model, rerank)
    uvicorn.run(
        create_app(searcher, answering_model, folder.resolve().name, host=host),
        host=host,
        port=port,
    )


@app.command(name="eval")
def eval_(
    folder: Folder,
    questions_file: Annotated[
        Path, typer.Argument(metavar="QUESTIONS", exists=True, dir_okay=False, help="JSONL file.")
    ],
    split: Annotated[str | None, typer.Option(help="Use only questions with this split.")] = None,
    mode: ModeOption = ModeName.hybrid,
    min_hit5: Annotated[
        float | None, typer.Option(min=0, max=1, help="Exit with an error below this hit@5.")
    ] = None,
    answers: Annotated[
        bool, typer.Option("--answers", help="Also ask the language model every question.")
    ] = False,
    top: Top = 5,
    llm: LLMOption = Provider.ollama,
    model: ModelOption = None,
    rerank: RerankOption = False,
    embed_model: EmbedModel = DEFAULT_EMBED_MODEL,
) -> None:
    """Measure accuracy with a file of test questions."""
    try:
        questions = load_questions(questions_file, folder)
    except QuestionFileError as e:
        _fail(str(e))
    questions = [q for q in questions if split is None or q.split == split]
    if not any(q.evidence for q in questions):
        _fail("no questions with evidence to score")
    searcher = _open(folder, embed_model, rerank)
    report = evaluate_retrieval(searcher, questions, mode.value)
    typer.echo(
        f"Retrieval ({mode.value}{' + reranker' if rerank else ''}, {report.questions} questions)"
    )
    for k, rate in report.hit_rate.items():
        typer.echo(f"  hit@{k:<3} {rate:6.1%}")
    typer.echo(f"  MRR@10  {report.mrr:.3f}")
    if answers:
        try:
            result = evaluate_answers(
                searcher,
                questions,
                make_llm(llm.value, model),
                top,
                mode.value,
                on_question=lambda done: _note(f"Asked {done}/{len(questions)}"),
            )
        except LLMError as e:
            _fail(str(e))
        typer.echo(f"\nAnswers ({model or llm.value})")
        typer.echo(f"  cites a right passage  {result.cited_right}/{result.answerable}")
        typer.echo(f"  wrongly refused        {result.wrongly_refused}/{result.answerable}")
        typer.echo(f"  rightly refused        {result.correctly_refused}/{result.unanswerable}")
    if min_hit5 is not None and report.hit_rate[5] < min_hit5:
        _fail(f"hit@5 is {report.hit_rate[5]:.1%}, below the required {min_hit5:.1%}")


def _version(show: bool) -> None:
    if show:
        typer.echo(f"askdocs {__version__}")
        raise typer.Exit


@app.callback()
def main(
    version: Annotated[
        bool, typer.Option("--version", callback=_version, is_eager=True, help="Show the version.")
    ] = False,
) -> None:
    # Answers may contain characters a non-UTF-8 terminal cannot show.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
