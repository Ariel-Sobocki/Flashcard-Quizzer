"""Quiz modes and engine for the Flashcard Quizzer.

Each ``QuizMode`` decides which card is asked next (Strategy). The engine only
talks to the ``QuizMode`` interface, so modes can be swapped without touching
it. ``QuizModeFactory`` turns a mode name (the ``-m`` flag) into a
``QuizMode`` through a registry, so a new mode only needs ``register``, not an
``if`` (Factory). ``QuizEngine`` runs the questions and reports every event
to its ``QuizObserver`` objects (Observer), so the UI and the statistics never
depend on each other. This module never prints or reads from the console.

``QuizObserver`` is defined in ``observers.py`` and re-exported here, so
``from quiz_engine import QuizObserver`` keeps working.
"""

import random
from abc import ABC, abstractmethod
from collections import Counter, deque
from collections.abc import Callable
from typing import Any, ClassVar

from models import Flashcard
from observers import QuizObserver
from stats import SessionStats

__all__ = [
    "AdaptiveMode",
    "QuizEngine",
    "QuizMode",
    "QuizModeFactory",
    "QuizObserver",
    "RandomMode",
    "SequentialMode",
]


class QuizMode(ABC):
    """Strategy interface: picks the next card and learns from each answer.

    Attributes:
        description: One line for ``--help`` saying what the mode does.
            ``main.py`` lists every registered mode with it, so a new mode
            never needs an edit there.
    """

    description: ClassVar[str] = ""

    def __init__(self, cards: list[Flashcard]) -> None:
        """Store a copy of the deck, so the caller's list is never mutated.

        Args:
            cards: The deck to quiz on.

        Raises:
            ValueError: If ``cards`` is empty.
        """
        if not cards:
            raise ValueError("A quiz needs at least one card.")
        self._cards = list(cards)

    @abstractmethod
    def next_card(self) -> Flashcard | None:
        """Return the next card to ask, or ``None`` when the quiz is over."""

    def record_result(self, card: Flashcard, correct: bool) -> None:
        """Receive the result of the card just asked. Does nothing by default.

        Args:
            card: The card that was asked.
            correct: Whether the user answered it correctly.
        """


class SequentialMode(QuizMode):
    """Asks every card exactly once, in deck order (1 to N)."""

    description = "asks every card once, in deck order"

    def __init__(self, cards: list[Flashcard]) -> None:
        """Start at the first card of the deck.

        Raises:
            ValueError: If ``cards`` is empty.
        """
        super().__init__(cards)
        self._index = 0

    def next_card(self) -> Flashcard | None:
        """Return the next card in order, or ``None`` after the last one."""
        if self._index >= len(self._cards):
            return None
        card = self._cards[self._index]
        self._index += 1
        return card


class RandomMode(SequentialMode):
    """Asks every card exactly once, in a shuffled order.

    It is a sequential pass over a shuffled copy of the deck.
    """

    description = "asks every card once, in random order"

    def __init__(
        self, cards: list[Flashcard], rng: random.Random | None = None
    ) -> None:
        """Shuffle the internal copy of the deck with ``rng``.

        Args:
            cards: The deck to quiz on. It is not modified.
            rng: Random generator to shuffle with; pass ``random.Random(seed)``
                for a reproducible order. Defaults to a fresh, unseeded
                ``random.Random`` (the global ``random`` module is never used).

        Raises:
            ValueError: If ``cards`` is empty.
        """
        super().__init__(cards)
        # Bandit B311 does not apply: the order of the cards is not a security
        # concern, and a seedable generator keeps the tests reproducible.
        (rng or random.Random()).shuffle(self._cards)  # nosec B311


class AdaptiveMode(QuizMode):
    """Repeats missed cards, most missed first, for up to ``max_rounds``.

    Round 1 asks the whole deck in order. A missed card stays pending until it
    is answered correctly ``HITS_TO_CLEAR`` times after its first miss. Each
    later round asks the pending cards sorted by misses (most first, ties in
    deck order). The quiz ends when nothing is pending or after ``max_rounds``
    rounds, so it always terminates. A card repeated in the deck is asked
    every time in the first pass, but at most once per retry round.
    """

    HITS_TO_CLEAR = 2
    DEFAULT_MAX_ROUNDS = 3
    description = (
        "repeats the missed cards, most missed first "
        f"(up to {DEFAULT_MAX_ROUNDS} rounds)"
    )

    def __init__(
        self, cards: list[Flashcard], max_rounds: int = DEFAULT_MAX_ROUNDS
    ) -> None:
        """Queue the whole deck for the first round.

        Args:
            cards: The deck to quiz on.
            max_rounds: Maximum number of rounds, the first pass included.

        Raises:
            ValueError: If ``cards`` is empty or ``max_rounds`` is below 1.
        """
        super().__init__(cards)
        if max_rounds < 1:
            raise ValueError(f"max_rounds must be at least 1; got {max_rounds}.")
        self._max_rounds = max_rounds
        self._round = 1
        self._queue: deque[Flashcard] = deque(self._cards)
        self._misses: Counter[Flashcard] = Counter()
        self._hits_after_miss: Counter[Flashcard] = Counter()
        self._finished = False

    def next_card(self) -> Flashcard | None:
        """Return the next card, or ``None`` when the quiz is over.

        Once it returns ``None`` it always does, even if a late
        ``record_result`` would make a card pending again.
        """
        if self._finished:
            return None
        if not self._queue and not self._start_next_round():
            self._finished = True
            return None
        return self._queue.popleft()

    def record_result(self, card: Flashcard, correct: bool) -> None:
        """Count a miss, or a hit if the card had been missed before."""
        if not correct:
            self._misses[card] += 1
        elif self._misses[card] > 0:
            self._hits_after_miss[card] += 1

    def _is_pending(self, card: Flashcard) -> bool:
        """Whether ``card`` was missed and is not yet cleared."""
        return (
            self._misses[card] > 0 and self._hits_after_miss[card] < self.HITS_TO_CLEAR
        )

    def _start_next_round(self) -> bool:
        """Queue the pending cards, most missed first.

        Returns:
            ``False`` if the round limit was reached or nothing is pending.
        """
        if self._round >= self._max_rounds:
            return False
        # dict.fromkeys drops repeated cards and keeps deck order: equal cards
        # share their counters, so a retry round asks them only once.
        unique_cards = dict.fromkeys(self._cards)
        pending = [card for card in unique_cards if self._is_pending(card)]
        if not pending:
            return False
        # sorted() is stable, so cards with the same misses keep deck order.
        pending.sort(key=lambda card: self._misses[card], reverse=True)
        self._queue = deque(pending)
        self._round += 1
        return True


class QuizModeFactory:
    """Builds a quiz mode from its name, looking the class up in a registry."""

    _modes: ClassVar[dict[str, type[QuizMode]]] = {
        "sequential": SequentialMode,
        "random": RandomMode,
        "adaptive": AdaptiveMode,
    }

    @classmethod
    def create(cls, name: str, cards: list[Flashcard], **kwargs: Any) -> QuizMode:
        """Create the mode registered as ``name``.

        Args:
            name: Mode name; case and surrounding spaces are ignored.
            cards: The deck to quiz on.
            **kwargs: Passed to the mode constructor (e.g. ``max_rounds``).

        Raises:
            ValueError: If no mode is registered as ``name``; the message
                lists the valid modes.
        """
        try:
            mode_cls = cls._modes[cls.normalize_name(name)]
        except KeyError:
            valid = ", ".join(cls.available_modes())
            raise ValueError(
                f"Unknown quiz mode: {name!r}. Valid modes: {valid}."
            ) from None
        return mode_cls(cards, **kwargs)

    @classmethod
    def available_modes(cls) -> list[str]:
        """Return the registered mode names, in registration order."""
        return list(cls._modes)

    @classmethod
    def descriptions(cls) -> dict[str, str]:
        """Return each registered name with its mode's ``description``."""
        return {name: mode_cls.description for name, mode_cls in cls._modes.items()}

    @classmethod
    def register(cls, name: str, mode_cls: type[QuizMode]) -> None:
        """Register ``mode_cls`` under ``name``.

        The name is normalized like in ``create`` (case and surrounding
        spaces are ignored). An existing name is replaced.

        Raises:
            TypeError: If ``mode_cls`` is not a subclass of ``QuizMode``.
        """
        if not (isinstance(mode_cls, type) and issubclass(mode_cls, QuizMode)):
            raise TypeError(f"{mode_cls!r} is not a subclass of QuizMode.")
        cls._modes[cls.normalize_name(name)] = mode_cls

    @staticmethod
    def normalize_name(name: str) -> str:
        """Return ``name`` without surrounding spaces and in lower case.

        This is the rule ``create`` and ``register`` apply; ``main.py`` uses
        it too, so ``-m`` accepts exactly the names the factory accepts.
        """
        return name.strip().lower()


class QuizEngine:
    """Runs a quiz: asks the cards that ``mode`` picks and notifies observers.

    The engine knows nothing about the console. Answers come from
    ``answer_provider``, and everything that happens is reported to the
    attached ``QuizObserver`` objects. The engine keeps its own
    ``SessionStats`` as the first observer; ``run()`` returns it.
    """

    def __init__(
        self,
        mode: QuizMode,
        answer_provider: Callable[[Flashcard], str | None],
    ) -> None:
        """Prepare a run of ``mode``.

        Args:
            mode: Strategy that picks each card and learns from the results.
            answer_provider: Returns the user's answer for a card, or
                ``None`` to stop the quiz. Turning Ctrl+C and Ctrl+D into
                ``None`` is the UI's job: the engine does not catch
                ``KeyboardInterrupt`` nor any other exception, so if the
                provider raises, ``on_finish`` is not called.
        """
        self._mode = mode
        self._answer_provider = answer_provider
        self._stats = SessionStats()
        self._observers: list[QuizObserver] = [self._stats]
        self._has_run = False

    def attach(self, observer: QuizObserver) -> None:
        """Add ``observer``; it is notified after the ones already attached."""
        self._observers.append(observer)

    def run(self) -> SessionStats:
        """Ask cards until the mode ends or the provider returns ``None``.

        For each card: ``on_question``, then ``answer_provider``, then
        ``check_answer``, ``mode.record_result`` and ``on_answer``. The card
        where the user stops is not checked nor recorded. ``on_finish`` is
        called exactly once at the end, in both cases.

        Exceptions are not caught: if ``answer_provider`` (or an observer)
        raises, the exception propagates and ``on_finish`` is not called.
        That is why the UI's provider must turn Ctrl+C and Ctrl+D into
        ``None`` instead of letting them escape.

        Returns:
            The statistics of this run.

        Raises:
            RuntimeError: If ``run()`` was already called on this engine.
        """
        if self._has_run:
            raise RuntimeError("run() can only be called once per engine.")
        self._has_run = True
        while (card := self._mode.next_card()) is not None:
            for observer in self._observers:
                observer.on_question(card)
            answer = self._answer_provider(card)
            if answer is None:
                break
            correct = self.check_answer(card, answer)
            self._mode.record_result(card, correct)
            for observer in self._observers:
                observer.on_answer(card, answer, correct)
        for observer in self._observers:
            observer.on_finish(self._stats)
        return self._stats

    @staticmethod
    def check_answer(card: Flashcard, answer: str) -> bool:
        """Whether ``answer`` matches ``card.back``.

        Case and surrounding whitespace are ignored on both sides. An empty
        (or blank) answer is always wrong.

        The rule is deliberately simple, and two cases follow from it:

        * Case is compared with ``lower()``, not ``casefold()``: special
          case mappings are not applied, so "STRASSE" does not match
          "Straße".
        * Whitespace inside the answer must match exactly: "a  b" (two
          spaces) does not match "a b".
        """
        given = answer.strip().lower()
        return bool(given) and given == card.back.strip().lower()
