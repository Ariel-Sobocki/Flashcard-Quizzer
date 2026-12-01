"""Quiz modes for the Flashcard Quizzer (Strategy pattern).

Each ``QuizMode`` decides which card is asked next. The engine only talks to
the ``QuizMode`` interface, so modes can be swapped without touching it.
This module never prints or reads from the console.
"""

import random
from abc import ABC, abstractmethod
from collections import Counter, deque

from models import Flashcard


class QuizMode(ABC):
    """Strategy interface: picks the next card and learns from each answer."""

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
        (rng or random.Random()).shuffle(self._cards)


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

    def __init__(self, cards: list[Flashcard], max_rounds: int = 3) -> None:
        """Queue the whole deck for the first round.

        Args:
            cards: The deck to quiz on.
            max_rounds: Maximum number of rounds, the first pass included.

        Raises:
            ValueError: If ``cards`` is empty or ``max_rounds`` is below 1.
        """
        super().__init__(cards)
        if max_rounds < 1:
            raise ValueError(f"max_rounds must be at least 1, got {max_rounds}.")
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
            self._misses[card] > 0
            and self._hits_after_miss[card] < self.HITS_TO_CLEAR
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
