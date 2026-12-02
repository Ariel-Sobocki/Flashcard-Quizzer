"""Integration tests: a whole quiz session with the real modules (step 7).

The deck is a real JSON file in ``tmp_path``, read with ``load_flashcards``;
the mode comes from ``QuizModeFactory`` and ``QuizEngine`` runs it with its
own ``SessionStats``. The only fake is the ``answer_provider``, which stands
in for the user typing at the console.
"""

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from data_loader import load_flashcards
from models import Flashcard
from quiz_engine import QuizEngine, QuizModeFactory

DECK = [
    {"front": "API", "back": "Application Programming Interface"},
    {"front": "CPU", "back": "Central Processing Unit"},
    {"front": "RAM", "back": "Random Access Memory"},
]
MISSED_TERM = "CPU"


@pytest.fixture
def deck_path(tmp_path: Path) -> Path:
    """Write the 3-card deck to a JSON file and return its path."""
    path = tmp_path / "deck.json"
    path.write_text(json.dumps(DECK), encoding="utf-8")
    return path


def scripted_provider(
    answers: list[str | None],
) -> tuple[Callable[[Flashcard], str | None], list[str]]:
    """Return a provider that gives ``answers`` in order, and the asked fronts.

    The provider fails the test if it is asked more times than there are
    answers, so an unexpected extra question is never hidden.
    """
    asked: list[str] = []
    remaining = iter(answers)

    def provider(card: Flashcard) -> str | None:
        asked.append(card.front)
        try:
            return next(remaining)
        except StopIteration:
            pytest.fail(f"Pregunta inesperada: {card.front!r}")

    return provider, asked


def test_full_session(deck_path: Path) -> None:
    cards = load_flashcards(deck_path)
    mode = QuizModeFactory.create("sequential", cards)
    provider, asked = scripted_provider(
        [
            "Application Programming Interface",
            "Wrong answer",
            "Random Access Memory",
        ]
    )

    stats = QuizEngine(mode, provider).run()

    assert asked == ["API", "CPU", "RAM"]
    assert stats.total == 3
    assert stats.correct == 2
    assert stats.accuracy == pytest.approx(66.67, abs=0.01)
    assert stats.missed_terms == [MISSED_TERM]


def test_full_session_adaptive(deck_path: Path) -> None:
    # Round 1 asks the whole deck and CPU is missed. AdaptiveMode clears a
    # card after HITS_TO_CLEAR (2) hits following its miss, so CPU comes back
    # in rounds 2 and 3 (default max_rounds=3) and is answered right both
    # times: 3 + 1 + 1 = 5 questions.
    cards = load_flashcards(deck_path)
    mode = QuizModeFactory.create("adaptive", cards)
    provider, asked = scripted_provider(
        [
            "Application Programming Interface",
            "Wrong answer",
            "Random Access Memory",
            "Central Processing Unit",
            "Central Processing Unit",
        ]
    )

    stats = QuizEngine(mode, provider).run()

    assert asked == ["API", "CPU", "RAM", "CPU", "CPU"]
    assert stats.total == 5
    assert stats.correct == 4
    assert stats.missed_terms == [MISSED_TERM]


def test_session_exit_midway(deck_path: Path) -> None:
    cards = load_flashcards(deck_path)
    mode = QuizModeFactory.create("sequential", cards)
    provider, asked = scripted_provider(["Application Programming Interface", None])

    stats = QuizEngine(mode, provider).run()

    # The card where the user quits (CPU) is asked but not counted.
    assert asked == ["API", "CPU"]
    assert stats.total == 1
    assert stats.correct == 1
    assert stats.accuracy == pytest.approx(100.0)
    assert stats.missed_terms == []
