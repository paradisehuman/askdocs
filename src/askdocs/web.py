"""A small web page and JSON API over the same search and answer code as the CLI."""

from importlib.resources import files
from typing import Annotated

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, StringConstraints
from starlette.middleware.trustedhost import TrustedHostMiddleware

from askdocs.answer import answer_question
from askdocs.llm import LLM, LLMError
from askdocs.search import Searcher

LOCAL_HOSTS = ("127.0.0.1", "localhost", "::1")


class AskRequest(BaseModel):
    question: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)
    ]


class Passage(BaseModel):
    number: int
    location: str
    heading: str
    text: str
    cited: bool


class AskResponse(BaseModel):
    answer: str | None
    warning: str | None
    error: str | None
    passages: list[Passage]


class Status(BaseModel):
    folder: str
    documents: int
    passages: int
    model: str


def create_app(
    searcher: Searcher, llm: LLM, folder: str, *, host: str = "127.0.0.1", top: int = 5
) -> FastAPI:
    app = FastAPI(title="askdocs")
    if host in LOCAL_HOSTS:
        # Stops other websites from reaching private documents through DNS rebinding.
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "[::1]"])
    page = files("askdocs").joinpath("static/index.html").read_text(encoding="utf-8")
    documents = len({chunk.source for chunk in searcher.chunks})

    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    def index() -> str:
        return page

    @app.get("/api/status")
    def status() -> Status:
        return Status(
            folder=folder, documents=documents, passages=len(searcher.chunks), model=llm.name
        )

    # Plain functions run in worker threads, so a slow model does not block other requests.
    @app.post("/api/ask")
    def ask(request: AskRequest) -> AskResponse:
        hits = searcher.search(request.question, top)
        text = warning = error = None
        cited: tuple[int, ...] = ()
        try:
            answer = answer_question(request.question, hits, llm)
            text, warning, cited = answer.text, answer.warning, answer.cited
        except LLMError as e:
            # The passages are still useful without an answer.
            error = str(e)
        passages = [
            Passage(
                number=n,
                location=hit.chunk.location,
                heading=hit.chunk.heading,
                text=hit.chunk.text,
                cited=n in cited,
            )
            for n, hit in enumerate(hits, 1)
        ]
        return AskResponse(answer=text, warning=warning, error=error, passages=passages)

    return app
