"""Observer interface of the quiz: who learns about each event of a run.

It lives in its own module so that both ``quiz_engine`` (which notifies)
and ``stats`` (an observer the engine creates) can import it without
importing each other in a circle.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from models import Flashcard

if TYPE_CHECKING:
    # Only for the annotation of on_finish: SessionStats is itself a
    # QuizObserver, so stats.py imports this module at run time.
    from stats import SessionStats


class QuizObserver(ABC):
    """Observer interface: learns about every event of a quiz run."""

    @abstractmethod
    def on_question(self, card: Flashcard) -> None:
        """Called when ``card`` is about to be asked."""

    @abstractmethod
    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None:
        """Called after ``card`` was answered and checked.

        Args:
            card: The card that was asked.
            answer: The user's answer, as typed.
            correct: Whether ``answer`` matches the card.
        """

    @abstractmethod
    def on_finish(self, stats: "SessionStats") -> None:
        """Called once when the quiz ends, finished or stopped.

        Args:
            stats: The statistics of the whole run.
        """
