"""Ask a real language model every test question and score the answers.

    uv run python evals/answers.py [--rerank] [--model llama3.2:3b]

Replies are saved as they arrive, so a stopped run continues where it left off.
"""

import argparse
import hashlib
import json
import statistics
import time
from pathlib import Path

from variants import CORPUS, Variant, build

from askdocs.answer import answer_question
from askdocs.embedder import cache_dir
from askdocs.evaluate import AnswerReport, evaluate_answers, load_questions
from askdocs.llm import LLM, make_llm
from askdocs.rerank import FastReranker
from askdocs.search import Searcher

HERE = Path(__file__).parent


class SavedLLM:
    """Saves each reply under its exact model and prompt, with the time it took."""

    def __init__(self, inner: LLM) -> None:
        self._inner = inner
        self.name = inner.name
        self.seconds: list[float] = []

    def complete(self, system: str, prompt: str) -> str:
        key = hashlib.sha256("\0".join([self.name, system, prompt]).encode()).hexdigest()[:24]
        path = cache_dir() / "benchmark" / "answers" / f"{key}.json"
        if not path.exists():
            start = time.perf_counter()
            reply = self._inner.complete(system, prompt)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"reply": reply, "seconds": time.perf_counter() - start}))
        saved = json.loads(path.read_text())
        self.seconds.append(saved["seconds"])
        return str(saved["reply"])


def outcome(report: AnswerReport) -> str:
    if report.unanswerable:
        return "rightly refused" if report.correctly_refused else "should have refused"
    if report.wrongly_refused:
        return "wrongly refused"
    return "cites a right passage" if report.cited_right else "cites no right passage"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rerank", action="store_true")
    parser.add_argument("--model")
    args = parser.parse_args()
    questions = load_questions(HERE / "questions.jsonl", CORPUS)
    llm = SavedLLM(make_llm("ollama", args.model))
    searcher = Searcher(*build(Variant()), FastReranker() if args.rerank else None)

    rows = []
    for done, question in enumerate(questions, 1):
        result = outcome(evaluate_answers(searcher, [question], llm))
        # The reply is saved by now, so this does not ask the model again.
        answer = answer_question(question.text, searcher.search(question.text), llm)
        found = any(question.answered_by(hit.chunk) for hit in answer.hits)
        rows.append((question, result, found, answer))
        print(f"{done}/{len(questions)} {result}: {question.text}", flush=True)

    name = f"answers-{llm.name.replace(':', '-')}{'-rerank' if args.rerank else ''}.md"
    lines = [f"# {llm.name}, {'with' if args.rerank else 'without'} the reranker", ""]
    counts: dict[str, int] = {}
    for _, result, _, _ in rows:
        counts[result] = counts.get(result, 0) + 1
    lines += [f"- {result}: {n}" for result, n in sorted(counts.items())]
    given = [r for q, r, found, _ in rows if q.evidence and found]
    lines += [
        f"- cites a right passage when search found one: "
        f"{given.count('cites a right passage')} of {len(given)}",
        f"- answers with a warning: {sum(a.warning is not None for *_, a in rows)}",
        f"- median seconds per answer: {statistics.median(llm.seconds):.0f}",
        "",
    ]
    for question, result, found, answer in rows:
        lines += [f"## {question.text}", "", f"*{result}*"]
        if question.evidence:
            lines[-1] += f" (search {'found' if found else 'did not find'} a right passage)"
        lines += ["", *(f"> {line}".rstrip() for line in answer.text.splitlines()), ""]
        for n in answer.cited:
            chunk = answer.hits[n - 1].chunk
            mark = " (right)" if question.answered_by(chunk) else ""
            lines.append(f"- [{n}] {chunk.location}{mark}")
        lines.append("")
    (HERE / "results" / name).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print("\n".join(lines[: lines.index("", 2)]))


if __name__ == "__main__":
    main()
