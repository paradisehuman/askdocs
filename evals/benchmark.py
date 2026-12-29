"""Compare retrieval settings on the test questions.

uv run python evals/benchmark.py              # tune on the dev questions
uv run python evals/benchmark.py --split test # report the held-out ones
"""

import argparse
import random
import time
from collections.abc import Callable
from functools import cache
from pathlib import Path

from variants import BGE_PREFIX, CORPUS, MINILM, Variant, build

from askdocs.evaluate import DEPTH, Question, first_right_rank, load_questions, summarize
from askdocs.rerank import FastReranker
from askdocs.search import Hit, Mode, Searcher

Search = Callable[[str], list[Hit]]


@cache
def searcher(variant: Variant, rerank: bool = False) -> Searcher:
    return Searcher(*build(variant), FastReranker() if rerank else None)


def plain(variant: Variant, mode: Mode = "hybrid") -> Search:
    return lambda query: searcher(variant).search(query, DEPTH, mode)


def reranked(variant: Variant) -> Search:
    return lambda query: searcher(variant, rerank=True).search(query, DEPTH)


BASE = Variant()
SETTINGS: dict[str, Search] = {
    "hybrid (default)": plain(BASE),
    "vector only": plain(BASE, "vector"),
    "keyword only (BM25)": plain(BASE, "keyword"),
    "hybrid, no headings": plain(Variant(headings=False)),
    "hybrid, 500-char passages": plain(Variant(chunk_size=500)),
    "hybrid, 2000-char passages": plain(Variant(chunk_size=2000)),
    "hybrid, all-MiniLM-L6-v2": plain(Variant(model=MINILM)),
    "hybrid, bge query prefix": plain(Variant(query_prefix=BGE_PREFIX)),
    "hybrid + reranker": reranked(BASE),
    "hybrid, 2000-char passages + reranker": reranked(Variant(chunk_size=2000)),
}


def difference_interval(a: list[float], b: list[float]) -> tuple[float, float]:
    """95% bootstrap interval for mean(b) - mean(a), resampling whole questions."""
    rng = random.Random(0)
    pairs = [y - x for x, y in zip(a, b, strict=True)]
    means = sorted(sum(rng.choices(pairs, k=len(pairs))) / len(pairs) for _ in range(5000))
    return means[125], means[4874]


def reciprocal(ranks: list[int | None]) -> list[float]:
    return [1 / r if r else 0.0 for r in ranks]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    parser.add_argument("--misses", action="store_true", help="list questions missed in the top 5")
    args = parser.parse_args()
    questions = load_questions(Path(__file__).parent / "questions.jsonl", CORPUS)
    questions = [q for q in questions if q.evidence and q.split == args.split]

    def in_kind(ranks: list[int | None], kind: str) -> float:
        kept = [r for q, r in zip(questions, ranks, strict=True) if q.kind == kind]
        return summarize(kept).hit_rate[5]

    print(f"{len(questions)} {args.split} questions\n")
    print(
        "| Setting | hit@1 | hit@5 | hit@10 | MRR@10 | MRR vs default (95% CI) "
        "| hit@5 shared words | hit@5 paraphrase | chars in top 5 | ms/query |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|")
    baseline: list[float] = []
    missed: list[Question] = []
    for name, search in SETTINGS.items():
        search("warm up")
        start = time.perf_counter()
        results = [search(q.text) for q in questions]
        ms = (time.perf_counter() - start) * 1000 / len(questions)
        ranks = [first_right_rank(q, hits) for q, hits in zip(questions, results, strict=True)]
        report = summarize(ranks)
        rr = reciprocal(ranks)
        if not baseline:
            baseline = rr
            missed = [q for q, r in zip(questions, ranks, strict=True) if r is None or r > 5]
            versus = "-"
        else:
            low, high = difference_interval(baseline, rr)
            versus = (
                f"{report.mrr - sum(baseline) / len(baseline):+.3f} ({low:+.3f} to {high:+.3f})"
            )
        # Longer passages reach the answer more easily, but give the model more to read.
        read = sum(len(h.chunk.text) for hits in results for h in hits[:5]) / len(questions)
        rates = " | ".join(f"{report.hit_rate[k]:.0%}" for k in (1, 5, 10))
        kinds = " | ".join(f"{in_kind(ranks, k):.0%}" for k in ("shared-words", "paraphrase"))
        print(
            f"| {name} | {rates} | {report.mrr:.3f} | {versus} | {kinds} | {read:.0f} | {ms:.0f} |",
            flush=True,
        )
    if args.misses:
        print("\nMissed in the top 5 by the default:")
        for q in missed:
            print(f"- {q.text} ({q.evidence[0].source})")


if __name__ == "__main__":
    main()
