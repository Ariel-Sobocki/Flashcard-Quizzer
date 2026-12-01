"""Domain models for the Flashcard Quizzer."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Flashcard:
    """A single flashcard with a prompt and its expected answer.

    Instances are immutable and hashable, so a card can be shared safely
    between the quiz strategies, the engine and the statistics collector,
    and it can be used as a dictionary key (e.g. to count misses per card).

    This class does not validate its fields: ``data_loader`` checks that
    ``front`` and ``back`` are non-empty strings before building a card.

    Attributes:
        front: The prompt shown to the user, e.g. ``"API"``.
        back: The expected answer, e.g. ``"Application Programming Interface"``.
    """

    front: str
    back: str
