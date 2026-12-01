"""Statistics of a quiz session (an Observer of ``QuizEngine``).

This module never prints or reads from the console: the UI decides how to
show the numbers.
"""

from models import Flashcard
from quiz_engine import QuizObserver


class SessionStats(QuizObserver):
    """Counts the answers of one quiz run and the terms the user missed.

    Attributes:
        total: Number of answered questions.
        correct: Number of correct answers.
    """

    def __init__(self) -> None:
        """Start with no answers."""
        self.total = 0
        self.correct = 0
        # A dict keeps insertion order and ignores repeated keys, so it works
        # as an ordered set of missed fronts.
        self._missed: dict[str, None] = {}

    def on_question(self, card: Flashcard) -> None:
        """Ignore the question: only answers change the statistics."""

    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None:
        """Count the answer; remember the front the first time it is missed."""
        self.total += 1
        if correct:
            self.correct += 1
        else:
            self._missed.setdefault(card.front, None)

    def on_finish(self, stats: "SessionStats") -> None:
        """Nothing to do: the statistics are already up to date."""

    @property
    def accuracy(self) -> float:
        """Percentage of correct answers, or 0.0 with no answers."""
        if self.total == 0:
            return 0.0
        return 100 * self.correct / self.total

    @property
    def missed_terms(self) -> list[str]:
        """Fronts missed at least once, without duplicates, in order of first miss.

        A card missed and later answered correctly is still listed.
        """
        return list(self._missed)
