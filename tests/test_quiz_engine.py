"""Tests for QuizEngine and QuizObserver in quiz_engine.py (step 5, Observer).

Behaviour under test comes from docs/architecture.md:

* ``check_answer`` ignores case and surrounding spaces on both sides; an
  empty answer is wrong.
* For each card ``run()`` does: ``on_question`` -> ``answer_provider`` ->
  ``check_answer`` -> ``mode.record_result`` -> ``on_answer``.
* If ``answer_provider`` returns ``None`` the quiz stops; ``on_finish`` is
  called exactly once at the end in both cases.
* Open point 3, resolved in step 5: the engine creates its own
  ``SessionStats``. ``run()`` returns it and ``on_finish`` receives it, so
  the statistics exist even if the caller attaches no observer.
"""

from collections.abc import Callable

import pytest

from models import Flashcard
from quiz_engine import QuizEngine, QuizMode, QuizObserver, SequentialMode
from stats import SessionStats

Event = tuple[object, ...]


def make_cards(n: int) -> list[Flashcard]:
    """Return ``n`` distinct cards: Q1/A1, Q2/A2, ..."""
    return [Flashcard(front=f"Q{i}", back=f"A{i}") for i in range(1, n + 1)]


class SpyObserver(QuizObserver):
    """Test observer that appends every event it receives to ``events``."""

    def __init__(self, events: list[Event]) -> None:
        """Share ``events`` so the answer provider can log into it too."""
        self.events = events

    def on_question(self, card: Flashcard) -> None:
        """Record the question."""
        self.events.append(("question", card))

    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None:
        """Record the answer and its result."""
        self.events.append(("answer", card, answer, correct))

    def on_finish(self, stats: SessionStats) -> None:
        """Record the end of the quiz."""
        self.events.append(("finish", stats))


class FakeMode(QuizMode):
    """Mode that asks the deck in order and remembers every recorded result."""

    def __init__(self, cards: list[Flashcard]) -> None:
        """Start at the first card with no results."""
        super().__init__(cards)
        self._index = 0
        self.results: list[tuple[Flashcard, bool]] = []

    def next_card(self) -> Flashcard | None:
        """Return the next card in order, or ``None`` after the last one."""
        if self._index >= len(self._cards):
            return None
        card = self._cards[self._index]
        self._index += 1
        return card

    def record_result(self, card: Flashcard, correct: bool) -> None:
        """Remember the result."""
        self.results.append((card, correct))


def scripted_provider(
    answers: list[str | None], events: list[Event] | None = None
) -> Callable[[Flashcard], str | None]:
    """Answer provider that returns ``answers`` in order.

    If ``events`` is given, each call is logged as ``("provide", card)`` so a
    test can check when the engine asks for the answer.
    """
    remaining = iter(answers)

    def provide(card: Flashcard) -> str | None:
        if events is not None:
            events.append(("provide", card))
        return next(remaining)

    return provide


# --------------------------------------------------------------------------- #
# check_answer
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    ("back", "answer", "expected"),
    [
        ("Python", "Python", True),
        ("Python", "python", True),
        ("Python", "PYTHON", True),
        ("Python", "  python  ", True),
        ("Python", "\tPython\n", True),
        ("  Python ", "python", True),
        ("Domain Name System", "domain name system", True),
        ("Python", "Java", False),
        ("Python", "Pyth on", False),
        ("Python", "", False),
        ("Python", "   ", False),
        # Documented limits of the rule (code review checklist, finding #7).
        ("Straße", "STRASSE", False),
        ("Domain Name System", "domain  name system", False),
    ],
)
def test_check_answer(back: str, answer: str, expected: bool) -> None:
    """Case and surrounding spaces are ignored; an empty answer is wrong."""
    card = Flashcard(front="Q", back=back)

    assert QuizEngine.check_answer(card, answer) is expected


# --------------------------------------------------------------------------- #
# run() and the observers
# --------------------------------------------------------------------------- #


def test_observer_receives_events_in_order() -> None:
    """Per card: on_question, then the answer is asked, then on_answer.

    on_finish comes once, at the end, with the stats that run() returns.
    """
    q1, q2 = cards = make_cards(2)
    events: list[Event] = []
    engine = QuizEngine(SequentialMode(cards), scripted_provider(["a1", "x"], events))
    engine.attach(SpyObserver(events))

    stats = engine.run()

    assert events == [
        ("question", q1),
        ("provide", q1),
        ("answer", q1, "a1", True),
        ("question", q2),
        ("provide", q2),
        ("answer", q2, "x", False),
        ("finish", stats),
    ]
    assert [event[0] for event in events].count("finish") == 1


def test_none_answer_stops_quiz_and_still_finishes() -> None:
    """None stops the quiz: no on_answer for that card, no more questions,
    on_finish once, and the stats count only the answered cards."""
    q1, q2, _ = cards = make_cards(3)
    events: list[Event] = []
    engine = QuizEngine(SequentialMode(cards), scripted_provider(["A1", None]))
    engine.attach(SpyObserver(events))

    stats = engine.run()

    assert events == [
        ("question", q1),
        ("answer", q1, "A1", True),
        ("question", q2),
        ("finish", stats),
    ]
    assert stats.total == 1
    assert stats.correct == 1


def test_none_on_first_card_gives_empty_stats() -> None:
    """Quitting at the first card still finishes, with zero questions."""
    events: list[Event] = []
    engine = QuizEngine(SequentialMode(make_cards(2)), scripted_provider([None]))
    engine.attach(SpyObserver(events))

    stats = engine.run()

    assert [event[0] for event in events] == ["question", "finish"]
    assert stats.total == 0
    assert stats.accuracy == 0.0


def test_empty_answer_is_wrong_but_does_not_stop_the_quiz() -> None:
    """An empty string is a wrong answer; only None stops the quiz."""
    cards = make_cards(2)
    engine = QuizEngine(SequentialMode(cards), scripted_provider(["", "A2"]))

    stats = engine.run()

    assert stats.total == 2
    assert stats.correct == 1


def test_run_records_each_result_in_the_mode() -> None:
    """run() calls mode.record_result with the card and check_answer's result."""
    q1, q2, q3 = cards = make_cards(3)
    mode = FakeMode(cards)
    engine = QuizEngine(mode, scripted_provider([" a1 ", "wrong", "A3"]))

    engine.run()

    assert mode.results == [(q1, True), (q2, False), (q3, True)]


def test_run_does_not_record_the_card_left_unanswered() -> None:
    """The card where the user quit is not reported to the mode."""
    q1, _ = cards = make_cards(2)
    mode = FakeMode(cards)
    engine = QuizEngine(mode, scripted_provider(["A1", None]))

    engine.run()

    assert mode.results == [(q1, True)]


def test_run_without_observers_returns_stats() -> None:
    """The engine creates its own SessionStats; attach is optional."""
    provider = scripted_provider(["A1", "x", "A3"])
    engine = QuizEngine(SequentialMode(make_cards(3)), provider)

    stats = engine.run()

    assert isinstance(stats, SessionStats)
    assert stats.total == 3
    assert stats.correct == 2


def test_every_attached_observer_gets_the_same_stats() -> None:
    """Two observers both get on_finish with the object run() returns."""
    first: list[Event] = []
    second: list[Event] = []
    engine = QuizEngine(SequentialMode(make_cards(1)), scripted_provider(["A1"]))
    engine.attach(SpyObserver(first))
    engine.attach(SpyObserver(second))

    stats = engine.run()

    assert first[-1] == ("finish", stats)
    assert second[-1] == ("finish", stats)
    assert first[-1][1] is stats


# --------------------------------------------------------------------------- #
# Review findings (step 5, prompt D)
# --------------------------------------------------------------------------- #


def test_run_twice_raises_and_does_not_finish_again() -> None:
    """Finding #2: a second run() is an error; on_finish is not repeated."""
    events: list[Event] = []
    engine = QuizEngine(SequentialMode(make_cards(1)), scripted_provider(["A1"]))
    engine.attach(SpyObserver(events))
    engine.run()

    with pytest.raises(RuntimeError, match="can only be called once"):
        engine.run()

    assert [event[0] for event in events].count("finish") == 1
