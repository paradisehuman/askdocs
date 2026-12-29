"""Measure how often the right passage is found, and how often answers cite it.

A question file has one JSON object per line. ``evidence`` lists quotes that answer
the question; leave it empty for a question the documents cannot answer::

    {"question": "When does the cafe open?",
     "evidence": [{"source": "cafe.md", "quote": "opens at nine"}]}

Labels are quotes rather than passage numbers, so they stay valid when the way
documents are cut into passages changes.
"""

import json
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

from askdocs.answer import answer_question
from askdocs.chunker import Chunk
from askdocs.llm import LLM
from askdocs.loader import load_document
from askdocs.search import Hit, Mode, Searcher

CUTOFFS = (1, 3, 5, 10)
DEPTH = max(CUTOFFS)


class QuestionFileError(Exception):
    """The question file has a mistake that would make the scores wrong."""


@dataclass(frozen=True)
class Evidence:
    source: str
    quote: str


@dataclass(frozen=True)
class Question:
    text: str
    evidence: tuple[Evidence, ...]
    split: str = ""
    kind: str = ""

    def answered_by(self, chunk: Chunk) -> bool:
        return any(
            e.source == chunk.source and _squash(e.quote) in _squash(chunk.text)
            for e in self.evidence
        )


def load_questions(path: Path, folder: Path) -> list[Question]:
    """Read questions and check that every quote is really in the documents."""
    questions = []
    texts: dict[str, str] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            evidence = tuple(Evidence(e["source"], e["quote"]) for e in row["evidence"])
            question = Question(
                row["question"], evidence, row.get("split", ""), row.get("kind", "")
            )
        except (ValueError, KeyError, TypeError) as e:
            raise QuestionFileError(f"{path}:{number}: not a valid question: {e!r}") from e
        for e_ in evidence:
            if e_.source not in texts:
                if not (folder / e_.source).is_file():
                    raise QuestionFileError(f"{path}:{number}: no document named {e_.source}")
                sections = load_document(folder / e_.source, folder).sections
                texts[e_.source] = _squash("\n".join(s.text for s in sections))
            if not e_.quote.strip() or _squash(e_.quote) not in texts[e_.source]:
                raise QuestionFileError(f"{path}:{number}: quote is not in {e_.source}")
        questions.append(question)
    return questions


@dataclass(frozen=True)
class RetrievalReport:
    questions: int
    hit_rate: dict[int, float]
    """For each cutoff k, the share of questions with a right passage in the top k."""
    mrr: float
    """Mean of 1/rank of the first right passage, counting 0 when it is not in the top 10."""


def first_right_rank(question: Question, hits: Sequence[Hit]) -> int | None:
    for rank, hit in enumerate(hits, 1):
        if question.answered_by(hit.chunk):
            return rank
    return None


def summarize(ranks: Sequence[int | None]) -> RetrievalReport:
    n = len(ranks)
    if not n:
        raise ValueError("there are no questions with evidence to score")
    return RetrievalReport(
        questions=n,
        hit_rate={k: sum(r is not None and r <= k for r in ranks) / n for k in CUTOFFS},
        mrr=sum(1 / r for r in ranks if r is not None) / n,
    )


def evaluate_retrieval(
    searcher: Searcher, questions: Sequence[Question], mode: Mode = "hybrid"
) -> RetrievalReport:
    return summarize(
        [first_right_rank(q, searcher.search(q.text, DEPTH, mode)) for q in questions if q.evidence]
    )


@dataclass(frozen=True)
class AnswerReport:
    answerable: int
    cited_right: int
    """Answers that cite a passage holding the evidence."""
    wrongly_refused: int
    unanswerable: int
    correctly_refused: int


def evaluate_answers(
    searcher: Searcher,
    questions: Sequence[Question],
    llm: LLM,
    k: int = 5,
    mode: Mode = "hybrid",
    on_question: Callable[[int], None] = lambda done: None,
) -> AnswerReport:
    cited_right = wrongly_refused = unanswerable = correctly_refused = 0
    for done, question in enumerate(questions, 1):
        answer = answer_question(question.text, searcher.search(question.text, k, mode), llm)
        if not question.evidence:
            unanswerable += 1
            correctly_refused += answer.refused
        elif answer.refused:
            wrongly_refused += 1
        else:
            cited_right += any(question.answered_by(answer.hits[n - 1].chunk) for n in answer.cited)
        on_question(done)
    return AnswerReport(
        answerable=len(questions) - unanswerable,
        cited_right=cited_right,
        wrongly_refused=wrongly_refused,
        unanswerable=unanswerable,
        correctly_refused=correctly_refused,
    )


def _squash(text: str) -> str:
    return " ".join(text.split())
