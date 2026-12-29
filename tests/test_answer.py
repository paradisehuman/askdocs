import pytest
from fakes import FakeLLM

from askdocs.answer import NO_ANSWER, answer_question, build_prompt
from askdocs.chunker import Chunk
from askdocs.search import Hit

HITS = [
    Hit(Chunk("cafe.md", "Opens at nine.", 5, 5, "Cafe > Hours"), 1.0),
    Hit(Chunk("garden.txt", "Water in the evening.", 1, 1), 0.5),
]


def ask(reply: str):
    return answer_question("when?", HITS, FakeLLM(reply))


def test_prompt_numbers_passages_and_names_their_source() -> None:
    prompt = build_prompt("when?", HITS)
    assert "[1] cafe.md:5 (Cafe > Hours)\nOpens at nine." in prompt
    assert "[2] garden.txt:1\nWater in the evening." in prompt
    assert prompt.endswith("Question: when?")


@pytest.mark.parametrize(
    ("reply", "cited", "invalid"),
    [
        ("Nine [1].", (1,), ()),
        ("Both [2][1], again [2].", (2, 1), ()),
        ("Grouped [1, 2].", (1, 2), ()),
        ("Made up [7] and real [1].", (1,), (7,)),
        ("Zero [0].", (), (0,)),
        ("Not a citation [see below].", (), ()),
    ],
)
def test_citations(reply: str, cited: tuple[int, ...], invalid: tuple[int, ...]) -> None:
    answer = ask(reply)
    assert (answer.cited, answer.invalid) == (cited, invalid)


def test_warnings() -> None:
    assert ask("Nine [1].").warning is None
    assert "do not exist: 9" in (ask("Nine [9].").warning or "")
    assert "cites no passage" in (ask("Nine.").warning or "")


@pytest.mark.parametrize("reply", [NO_ANSWER, "I can\u2019t find that in these documents", ""])
def test_refusal_is_recognised(reply: str) -> None:
    answer = ask(reply)
    assert answer.refused
    assert answer.warning is None


def test_no_passages_means_no_model_call() -> None:
    llm = FakeLLM()
    assert answer_question("when?", [], llm).refused
    assert llm.prompts == []
