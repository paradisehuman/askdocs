import json
from pathlib import Path

import pytest
from conftest import FakeEmbedder
from fakes import FakeLLM

from askdocs.answer import NO_ANSWER
from askdocs.evaluate import (
    QuestionFileError,
    evaluate_answers,
    evaluate_retrieval,
    load_questions,
    summarize,
)
from askdocs.index import sync
from askdocs.search import Searcher

CAFE = {"source": "cafe.md", "quote": "opens at\nnine"}


def write(path: Path, *rows: object) -> Path:
    path.write_text("\n".join(json.dumps(row) for row in rows) + "\n")
    return path


def test_scores_from_known_ranks() -> None:
    report = summarize([1, 2, None, 4])
    assert report.hit_rate == {1: 0.25, 3: 0.5, 5: 0.75, 10: 0.75}
    assert report.mrr == pytest.approx((1 + 1 / 2 + 1 / 4) / 4)


def test_retrieval_skips_questions_without_evidence(
    docs: Path, tmp_path: Path, embedder: FakeEmbedder
) -> None:
    file = write(
        tmp_path / "q.jsonl",
        {"question": "when does the cafe open on Sundays", "evidence": [CAFE]},
        {"question": "who is the king", "evidence": []},
    )
    questions = load_questions(file, docs)
    report = evaluate_retrieval(Searcher(sync(docs, embedder)[0], embedder), questions)
    assert (report.questions, report.hit_rate[1]) == (1, 1.0)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ({"question": "q", "evidence": [CAFE | {"quote": "opens at ten"}]}, "quote is not in"),
        ({"question": "q", "evidence": [CAFE | {"quote": " "}]}, "quote is not in"),
        ({"question": "q", "evidence": [CAFE | {"source": "x.md"}]}, "no document named"),
        ({"question": "q"}, "not a valid question"),
    ],
)
def test_mistakes_in_the_question_file(
    docs: Path, tmp_path: Path, row: object, message: str
) -> None:
    with pytest.raises(QuestionFileError, match=message):
        load_questions(write(tmp_path / "q.jsonl", row), docs)


@pytest.mark.parametrize(
    ("reply", "expected"),
    [("Nine [1].", (1, 0, 0)), ("Nine.", (0, 0, 0)), (NO_ANSWER, (0, 1, 1))],
)
def test_answer_scores(
    docs: Path,
    tmp_path: Path,
    embedder: FakeEmbedder,
    reply: str,
    expected: tuple[int, int, int],
) -> None:
    file = write(
        tmp_path / "q.jsonl",
        {"question": "when does the cafe open on Sundays", "evidence": [CAFE]},
        {"question": "who is the king", "evidence": []},
    )
    searcher = Searcher(sync(docs, embedder)[0], embedder)
    report = evaluate_answers(searcher, load_questions(file, docs), FakeLLM(reply))
    assert (report.cited_right, report.wrongly_refused, report.correctly_refused) == expected
    assert (report.answerable, report.unanswerable) == (1, 1)
