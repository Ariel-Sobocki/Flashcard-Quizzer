"""Tests for the quiz modes in quiz_engine.py (step 3, Strategy pattern).

Behaviour under test comes from docs/architecture.md:

* ``QuizMode`` is abstract; every mode raises ``ValueError`` on an empty deck.
* ``next_card()`` returns ``None`` once the quiz is over.
* ``SequentialMode`` follows the deck order, 1 to N.
* ``RandomMode`` shuffles a copy with the injected ``random.Random``.
* ``AdaptiveMode`` (open point 2, resolved in step 3): the first round goes
  through the whole deck in order. A missed card stays pending until it is
  answered correctly twice after its first miss. Each later round asks the
  pending cards ordered by accumulated misses (most first, ties in deck
  order). The quiz ends when nothing is pending or after ``max_rounds``
  rounds, the first pass included. ``max_rounds`` below 1 raises
  ``ValueError``. A card that appears twice in the deck is asked twice in
  the first pass, but at most once per retry round.

Answers are simulated by calling ``record_result`` inside a loop over
``next_card``, exactly as the engine will do.
"""

import random
from collections import Counter
from collections.abc import Callable
from typing import Any

import pytest

import quiz_engine
from models import Flashcard
from quiz_engine import AdaptiveMode, QuizMode, RandomMode, SequentialMode

# Upper bound for the simulation loop, so a buggy mode fails instead of hanging.
MAX_STEPS = 200

AnswerFn = Callable[[Flashcard, int], bool]


def make_cards(n: int) -> list[Flashcard]:
    """Return ``n`` distinct cards: Q1/A1, Q2/A2, ..."""
    return [Flashcard(front=f"Q{i}", back=f"A{i}") for i in range(1, n + 1)]


def always(correct: bool) -> AnswerFn:
    """Answer function that ignores the card and always returns ``correct``."""
    return lambda card, attempt: correct


def scripted(script: dict[Flashcard, list[bool]]) -> AnswerFn:
    """Answer function driven by a per-card script.

    ``script[card][k]`` is the answer for the k-th time ``card`` is asked
    (0-based). Cards missing from the script, or asked more times than
    scripted, are answered correctly.
    """

    def answer(card: Flashcard, attempt: int) -> bool:
        answers = script.get(card, [])
        return answers[attempt] if attempt < len(answers) else True

    return answer


def run_quiz(mode: QuizMode, answer: AnswerFn) -> list[Flashcard]:
    """Drive ``mode`` until it returns ``None`` and return the cards asked.

    Raises:
        AssertionError: If the mode asks more than ``MAX_STEPS`` cards.
    """
    asked: list[Flashcard] = []
    attempts: Counter[Flashcard] = Counter()
    while (card := mode.next_card()) is not None:
        asked.append(card)
        assert len(asked) <= MAX_STEPS, "the quiz never ended (infinite loop?)"
        mode.record_result(card, answer(card, attempts[card]))
        attempts[card] += 1
    return asked


# --------------------------------------------------------------------------- #
# QuizMode (abstract base)
# --------------------------------------------------------------------------- #


def test_quiz_mode_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        QuizMode(make_cards(2))  # type: ignore[abstract]


@pytest.mark.parametrize("mode_cls", [SequentialMode, RandomMode, AdaptiveMode])
def test_any_mode_with_empty_deck_raises_value_error(mode_cls: type[QuizMode]) -> None:
    with pytest.raises(ValueError):
        mode_cls([])


# --------------------------------------------------------------------------- #
# SequentialMode
# --------------------------------------------------------------------------- #


def test_sequential_mode_follows_deck_order_then_returns_none() -> None:
    cards = make_cards(5)
    mode = SequentialMode(cards)

    asked = run_quiz(mode, always(True))

    assert asked == cards
    assert mode.next_card() is None
    assert mode.next_card() is None


# --------------------------------------------------------------------------- #
# RandomMode
# --------------------------------------------------------------------------- #


def test_random_mode_is_deterministic_with_seeded_rng() -> None:
    cards = make_cards(10)

    first = run_quiz(RandomMode(cards, rng=random.Random(42)), always(True))
    second = run_quiz(RandomMode(cards, rng=random.Random(42)), always(True))

    assert first == second


def test_random_mode_asks_every_card_exactly_once() -> None:
    cards = make_cards(10)
    mode = RandomMode(cards, rng=random.Random(42))

    asked = run_quiz(mode, always(False))

    assert Counter(asked) == Counter(cards)
    assert mode.next_card() is None


def test_random_mode_does_not_mutate_original_list() -> None:
    cards = make_cards(10)
    original = list(cards)

    run_quiz(RandomMode(cards, rng=random.Random(42)), always(True))

    assert cards == original


# --------------------------------------------------------------------------- #
# AdaptiveMode
# --------------------------------------------------------------------------- #


def test_adaptive_mode_behavior() -> None:
    """A card missed in the first pass comes back after the first pass."""
    q1, q2, q3 = cards = make_cards(3)
    mode = AdaptiveMode(cards)

    asked = run_quiz(mode, scripted({q2: [False]}))

    first_pass, retries = asked[: len(cards)], asked[len(cards) :]
    assert first_pass == cards
    assert q2 in retries
    assert q1 not in retries
    assert q3 not in retries


def test_adaptive_mode_all_correct_repeats_nothing() -> None:
    cards = make_cards(4)
    mode = AdaptiveMode(cards)

    asked = run_quiz(mode, always(True))

    assert asked == cards
    assert mode.next_card() is None


@pytest.mark.parametrize("max_rounds", [1, 2, 3, 5])
def test_adaptive_mode_always_wrong_stops_at_max_rounds(max_rounds: int) -> None:
    cards = make_cards(3)
    mode = AdaptiveMode(cards, max_rounds=max_rounds)

    asked = run_quiz(mode, always(False))

    assert Counter(asked) == {card: max_rounds for card in cards}
    assert mode.next_card() is None


def test_adaptive_mode_most_missed_card_comes_first() -> None:
    """In a retry round the card with more misses is asked before the other.

    Round 1: q1 wrong, q2 wrong, q3 right -> pending q1 (1 miss), q2 (1 miss).
    Round 2: tie, deck order: q1 right, q2 wrong -> q1 (1 miss), q2 (2 misses);
             both still pending (q1 has only one correct answer after missing).
    Round 3: q2 must come before q1, even though q1 is first in the deck.
    """
    q1, q2, q3 = cards = make_cards(3)
    mode = AdaptiveMode(cards, max_rounds=3)

    asked = run_quiz(
        mode,
        scripted({q1: [False, True], q2: [False, False], q3: [True]}),
    )

    assert asked == [q1, q2, q3, q1, q2, q2, q1]


@pytest.mark.parametrize("max_rounds", [0, -1])
def test_adaptive_mode_rejects_max_rounds_below_one(max_rounds: int) -> None:
    with pytest.raises(ValueError):
        AdaptiveMode(make_cards(2), max_rounds=max_rounds)


def test_adaptive_mode_duplicate_card_asked_once_per_retry_round() -> None:
    """Equal cards share their miss count, so a retry round asks them once.

    Round 1 asks the whole deck, duplicates included: q1, q1, q2 (all wrong)
    -> q1 has 2 misses, q2 has 1. Round 2: q1 once, then q2.
    """
    q1, q2 = make_cards(2)
    mode = AdaptiveMode([q1, q1, q2], max_rounds=2)

    asked = run_quiz(mode, always(False))

    assert asked == [q1, q1, q2, q1, q2]


# --------------------------------------------------------------------------- #
# Review findings (step 3, prompt D)
# --------------------------------------------------------------------------- #


def test_adaptive_mode_stays_finished_after_returning_none() -> None:
    """Finding #1: once next_card() returned None, a late miss cannot revive it."""
    cards = make_cards(3)
    mode = AdaptiveMode(cards)
    run_quiz(mode, always(True))

    mode.record_result(cards[0], False)

    assert mode.next_card() is None


def test_random_mode_without_rng_asks_every_card_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Finding #4: the default rng works and never touches the global random."""

    def fail(*args: object, **kwargs: object) -> None:
        raise AssertionError("the global random module must not be used")

    monkeypatch.setattr(random, "shuffle", fail)
    cards = make_cards(10)
    state = random.getstate()

    asked = run_quiz(RandomMode(cards), always(True))

    assert Counter(asked) == Counter(cards)
    assert random.getstate() == state


def test_adaptive_mode_does_not_mutate_original_list() -> None:
    """Finding #4: AdaptiveMode works on a copy of the deck."""
    cards = make_cards(4)
    original = list(cards)

    run_quiz(AdaptiveMode(cards), always(False))

    assert cards == original


# --------------------------------------------------------------------------- #
# QuizModeFactory (step 4)
#
# The factory is reached through the ``factory`` fixture (``quiz_engine.
# QuizModeFactory``) instead of the import at the top of this file, so that
# while it does not exist only these tests fail, each one on its own.
# --------------------------------------------------------------------------- #

BUILT_IN_MODES = ["adaptive", "random", "sequential"]


@pytest.fixture
def factory() -> Any:
    """Return ``quiz_engine.QuizModeFactory``."""
    return quiz_engine.QuizModeFactory


@pytest.fixture
def restore_registry(factory: Any, monkeypatch: pytest.MonkeyPatch) -> Any:
    """Give the test a copy of the registry; the original comes back afterwards.

    ``monkeypatch`` puts the original ``_modes`` dict back when the test ends,
    so a mode registered in one test never leaks into another.
    """
    monkeypatch.setattr(factory, "_modes", dict(factory._modes))
    return factory


class LastFirstMode(QuizMode):
    """Test-only mode: asks the deck from the last card to the first."""

    def next_card(self) -> Flashcard | None:
        """Return the last remaining card, or ``None`` when none are left."""
        return self._cards.pop() if self._cards else None


@pytest.mark.parametrize(
    ("name", "expected_cls"),
    [
        ("sequential", SequentialMode),
        ("random", RandomMode),
        ("adaptive", AdaptiveMode),
    ],
)
def test_quiz_mode_factory(
    factory: Any, name: str, expected_cls: type[QuizMode]
) -> None:
    """Each built-in name creates exactly its mode class."""
    mode = factory.create(name, make_cards(3))

    assert isinstance(mode, expected_cls)
    assert type(mode) is expected_cls


@pytest.mark.parametrize("name", ["turbo", ""])
def test_factory_invalid_name_lists_valid_modes(factory: Any, name: str) -> None:
    """An unknown name raises ValueError and the message names every valid mode."""
    with pytest.raises(ValueError) as excinfo:
        factory.create(name, make_cards(3))

    for valid in BUILT_IN_MODES:
        assert valid in str(excinfo.value)


@pytest.mark.parametrize(
    ("name", "expected_cls"),
    [(" Adaptive ", AdaptiveMode), ("SEQUENTIAL", SequentialMode)],
)
def test_factory_ignores_case_and_surrounding_spaces(
    factory: Any, name: str, expected_cls: type[QuizMode]
) -> None:
    """The name is matched without case and without surrounding spaces."""
    assert type(factory.create(name, make_cards(3))) is expected_cls


def test_factory_available_modes_lists_the_three_built_ins(factory: Any) -> None:
    """available_modes() returns exactly the three built-in names."""
    assert sorted(factory.available_modes()) == BUILT_IN_MODES


def test_factory_register_adds_a_new_mode(restore_registry: Any) -> None:
    """A registered mode can be created by name and shows up in the list."""
    restore_registry.register("last_first", LastFirstMode)
    cards = make_cards(3)

    mode = restore_registry.create("last_first", cards)

    assert type(mode) is LastFirstMode
    assert run_quiz(mode, always(True)) == cards[::-1]
    assert "last_first" in restore_registry.available_modes()


@pytest.mark.parametrize("not_a_mode", [dict, str])
def test_factory_register_rejects_class_not_derived_from_quiz_mode(
    restore_registry: Any, not_a_mode: type
) -> None:
    """register() raises TypeError for a class that is not a QuizMode."""
    with pytest.raises(TypeError):
        restore_registry.register("bad", not_a_mode)


def test_factory_passes_kwargs_to_adaptive_constructor(factory: Any) -> None:
    """max_rounds reaches AdaptiveMode: with 1 round, no card is repeated."""
    cards = make_cards(3)

    asked = run_quiz(factory.create("adaptive", cards, max_rounds=1), always(False))

    assert asked == cards


def test_factory_passes_kwargs_to_random_constructor(factory: Any) -> None:
    """rng reaches RandomMode: same seed, same order as building it directly."""
    cards = make_cards(10)

    from_factory = run_quiz(
        factory.create("random", cards, rng=random.Random(42)), always(True)
    )
    direct = run_quiz(RandomMode(cards, rng=random.Random(42)), always(True))

    assert from_factory == direct


# --------------------------------------------------------------------------- #
# Review findings (step 4, prompt D)
# --------------------------------------------------------------------------- #


def test_factory_invalid_name_message_is_in_spanish(factory: Any) -> None:
    """Finding #1: the -m error reaches the user, in Spanish like data_loader."""
    with pytest.raises(ValueError, match=r"^Modo de quiz desconocido: 'turbo'\. "):
        factory.create("turbo", make_cards(3))


def test_adaptive_mode_max_rounds_message_is_in_spanish() -> None:
    """Finding #1: the max_rounds error is in Spanish too."""
    with pytest.raises(ValueError, match="max_rounds debe ser al menos 1"):
        AdaptiveMode(make_cards(2), max_rounds=0)


def test_factory_register_normalizes_the_name(restore_registry: Any) -> None:
    """Finding #2: register() ignores case and spaces, like create()."""
    restore_registry.register(" Last_First ", LastFirstMode)

    assert type(restore_registry.create("last_first", make_cards(3))) is LastFirstMode
    assert "last_first" in restore_registry.available_modes()


# --------------------------------------------------------------------------- #
# Step 8 global review
# --------------------------------------------------------------------------- #


def test_empty_deck_message_is_in_spanish() -> None:
    """Global finding #7: error messages use the project's language."""
    with pytest.raises(ValueError, match="al menos una tarjeta"):
        SequentialMode([])


def test_register_rejection_message_is_in_spanish(restore_registry: Any) -> None:
    """Global finding #7: error messages use the project's language."""
    with pytest.raises(TypeError, match="no es una subclase de QuizMode"):
        restore_registry.register("bad", dict)


@pytest.mark.parametrize(
    ("name", "expected"),
    [("adaptive", "adaptive"), (" Adaptive ", "adaptive"), ("RANDOM", "random")],
)
def test_factory_normalize_name_is_public(
    factory: Any, name: str, expected: str
) -> None:
    """Global finding #5: the CLI reuses the factory's rule for mode names."""
    assert factory.normalize_name(name) == expected


@pytest.mark.parametrize("mode_cls", [SequentialMode, RandomMode, AdaptiveMode])
def test_every_built_in_mode_has_a_description(mode_cls: type[QuizMode]) -> None:
    """Global finding #1: --help is built from each mode's description."""
    assert mode_cls.description.strip()


def test_adaptive_description_uses_the_default_max_rounds() -> None:
    """Global finding #1: the help text cannot drift from the real default."""
    rounds = AdaptiveMode.DEFAULT_MAX_ROUNDS
    assert f"hasta {rounds} rondas" in AdaptiveMode.description

    mode = AdaptiveMode(make_cards(2))
    asked = run_quiz(mode, always(False))
    assert len(asked) == 2 * rounds
