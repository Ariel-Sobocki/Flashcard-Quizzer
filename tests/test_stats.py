"""Tests for SessionStats in stats.py (step 5, Observer).

``SessionStats`` is a ``QuizObserver``: it learns the results from
``on_answer``. Behaviour under test comes from docs/architecture.md:

* ``accuracy`` is a percentage and gives 0.0 with no questions.
* ``missed_terms`` lists every ``front`` missed at least once, even if it was
  answered correctly later, without duplicates and in order of appearance.
"""

from collections.abc import Callable

import pytest

import quiz_engine
from models import Flashcard
from stats import SessionStats


def make_cards(n: int) -> list[Flashcard]:
    """Return ``n`` distinct cards: Q1/A1, Q2/A2, ..."""
    return [Flashcard(front=f"Q{i}", back=f"A{i}") for i in range(1, n + 1)]


def answer(stats: SessionStats, card: Flashcard, correct: bool) -> None:
    """Send one on_answer event to ``stats``, as the engine does."""
    stats.on_answer(card, card.back if correct else "wrong", correct)


def test_new_stats_start_at_zero() -> None:
    stats = SessionStats()

    assert stats.total == 0
    assert stats.correct == 0
    assert stats.missed_terms == []


def test_accuracy_with_no_questions_is_zero() -> None:
    """No ZeroDivisionError with 0 questions."""
    assert SessionStats().accuracy == 0.0


def test_total_correct_and_accuracy_two_of_three() -> None:
    q1, q2, q3 = make_cards(3)
    stats = SessionStats()

    answer(stats, q1, True)
    answer(stats, q2, False)
    answer(stats, q3, True)

    assert stats.total == 3
    assert stats.correct == 2
    assert stats.accuracy == pytest.approx(66.67, abs=0.01)


def test_accuracy_all_correct_is_one_hundred() -> None:
    q1, q2 = make_cards(2)
    stats = SessionStats()

    answer(stats, q1, True)
    answer(stats, q2, True)

    assert stats.accuracy == pytest.approx(100.0)


def test_card_missed_then_answered_is_still_missed() -> None:
    (q1,) = make_cards(1)
    stats = SessionStats()

    answer(stats, q1, False)
    answer(stats, q1, True)

    assert stats.missed_terms == ["Q1"]


def test_missed_terms_keep_order_of_first_miss() -> None:
    """Order of the first miss, not deck order; repeated misses add nothing."""
    q1, q2, q3 = make_cards(3)
    stats = SessionStats()

    answer(stats, q3, False)
    answer(stats, q2, True)
    answer(stats, q1, False)
    answer(stats, q3, False)

    assert stats.missed_terms == ["Q3", "Q1"]


def test_missed_terms_without_duplicates_in_adaptive_mode() -> None:
    """In adaptive mode Q2 is missed in every round but is listed once."""
    cards = make_cards(3)
    provider: Callable[[Flashcard], str | None] = lambda card: (
        "wrong" if card.front == "Q2" else card.back
    )
    mode = quiz_engine.AdaptiveMode(cards, max_rounds=3)
    engine = quiz_engine.QuizEngine(mode, provider)

    stats = engine.run()

    assert stats.total == 5  # Q1, Q2, Q3, then Q2 in rounds 2 and 3
    assert stats.missed_terms == ["Q2"]
