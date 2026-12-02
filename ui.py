"""Console user interface for the Flashcard Quizzer.

This is the only module, together with ``main.py``, that reads from or writes
to the console. ``ConsoleUI`` is a ``QuizObserver``: it shows each question
and the feedback for each answer. ``prompt_answer`` is the engine's answer
provider, and ``render_summary`` formats the statistics at the end.
"""

import os
import sys
import unicodedata

from models import Flashcard
from observers import QuizObserver
from stats import SessionStats

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"

EXIT_COMMAND = "exit"

ZERO_WIDTH_JOINER = "\u200d"

# Widest the --stats table may be, in terminal columns, so it fits an
# 80-column terminal (the same width as the --help text in main.py).
TABLE_MAX_WIDTH = 78


def _detect_color() -> bool:
    """Whether to use colors: only on a terminal and if NO_COLOR is not set."""
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


class ConsoleUI(QuizObserver):
    """Shows the questions and colored feedback on the console."""

    def __init__(self, use_color: bool | None = None) -> None:
        """Choose whether to color the feedback.

        Args:
            use_color: ``True`` or ``False`` to force it; ``None`` detects it
                (no colors if stdout is not a TTY or if ``NO_COLOR`` is set).
        """
        self._use_color = _detect_color() if use_color is None else use_color

    def on_question(self, card: Flashcard) -> None:
        """Show the front of ``card``."""
        print(f"\n{card.front}")

    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None:
        """Show a green hit, or a red miss with the correct answer."""
        if correct:
            print(self._paint("Correct!", GREEN))
        else:
            print(self._paint(f"Incorrect. The answer was: {card.back}", RED))

    def on_finish(self, stats: SessionStats) -> None:
        """Do nothing: ``main`` prints the summary with ``render_summary``."""

    def _paint(self, text: str, color: str) -> str:
        """Wrap ``text`` in ``color`` if colors are on."""
        return f"{color}{text}{RESET}" if self._use_color else text


def prompt_answer(card: Flashcard) -> str | None:
    """Ask the user for the answer to ``card``.

    This is the engine's answer provider. It turns "exit" (any case), Ctrl+C
    and Ctrl+D into ``None``, so the quiz stops and the summary is still shown.

    Known limitation: "exit" always quits, so a card whose answer is "exit"
    cannot be answered correctly. Treating it as an answer would move the
    engine's matching rule (``QuizEngine.check_answer``) into the UI, and such
    a card is unlikely in a deck.

    Returns:
        The typed text, or ``None`` if the user wants to quit.
    """
    try:
        answer = input(f"Your answer ('{EXIT_COMMAND}' to quit): ")
    except (KeyboardInterrupt, EOFError):
        print()  # Ctrl+C / Ctrl+D leave the cursor on the prompt line.
        return None
    if answer.strip().lower() == EXIT_COMMAND:
        return None
    return answer


def render_summary(stats: SessionStats, detailed: bool) -> str:
    """Format the statistics of a quiz.

    Both formats show the total, the accuracy with one decimal and every
    missed term ("Missed: none" if there are none).

    Args:
        stats: The statistics of the run.
        detailed: ``False`` for one line; ``True`` for a table that also
            shows the correct and incorrect answers.
    """
    # A front may contain line breaks or tabs (the loader allows them), but
    # the summary shows each missed term on the same line.
    terms = [_one_line(term) for term in stats.missed_terms]
    missed = "Missed: " + (", ".join(terms) or "none")
    accuracy = f"{stats.accuracy:.1f}%"
    if not detailed:
        questions = "question" if stats.total == 1 else "questions"
        return f"Summary: {stats.total} {questions} · {accuracy} accuracy · {missed}"
    rows = [
        ("Total questions", str(stats.total)),
        ("Correct answers", str(stats.correct)),
        ("Incorrect answers", str(stats.total - stats.correct)),
        ("Accuracy", accuracy),
    ]
    return _render_table(rows, missed)


def _render_table(rows: list[tuple[str, str]], footer: str) -> str:
    """Draw ``rows`` as a two-column box table with ``footer`` below them.

    Widths are measured in terminal columns (see ``_display_width``), so
    wide characters such as CJK do not push the right border out of place.
    The footer widens the table up to ``TABLE_MAX_WIDTH`` columns and wraps
    over several lines past that; the rows are never wrapped.
    """
    label_width = max(_display_width(label) for label, _ in rows)
    value_width = max(_display_width(value) for _, value in rows)
    # The footer spans both columns and the " │ " between them (3 columns);
    # "│ " and " │" around it take 4 more.
    rows_width = label_width + value_width + 3
    footer_width = max(rows_width, min(_display_width(footer), TABLE_MAX_WIDTH - 4))
    value_width = footer_width - label_width - 3

    lines = [f"┌{'─' * (label_width + 2)}┬{'─' * (value_width + 2)}┐"]
    for label, value in rows:
        lines.append(f"│ {_pad(label, label_width)} │ {_pad(value, value_width)} │")
    lines.append(f"├{'─' * (label_width + 2)}┴{'─' * (value_width + 2)}┤")
    for footer_line in _wrap(footer, footer_width):
        lines.append(f"│ {_pad(footer_line, footer_width)} │")
    lines.append(f"└{'─' * (footer_width + 2)}┘")
    return "\n".join(lines)


def _wrap(text: str, width: int) -> list[str]:
    """Split ``text`` into lines of at most ``width`` terminal columns.

    Lines break at spaces. A word wider than ``width`` (a very long term) is
    cut where the columns run out. ``text`` must be a single line, and
    ``width`` must fit any character (2 columns); the summary table is
    always wider than that.
    """
    lines: list[str] = []
    line = ""
    for word in text.split(" "):
        candidate = f"{line} {word}" if line else word
        if _display_width(candidate) <= width:
            line = candidate
            continue
        if line:
            lines.append(line)
        while _display_width(word) > width:
            head = _fit(word, width)
            lines.append(head)
            word = word[len(head) :]
        line = word
    lines.append(line)
    return lines


def _fit(text: str, width: int) -> str:
    """Return the longest start of ``text`` that fits in ``width`` columns.

    Zero-width characters (accents, joiners) stay with the character before
    them, because adding them does not make the start any wider.
    """
    end = 0
    while end < len(text) and _display_width(text[: end + 1]) <= width:
        end += 1
    return text[:end]


def _one_line(text: str) -> str:
    """Return ``text`` with each run of whitespace (line breaks too) as a space."""
    return " ".join(text.split())


def _display_width(text: str) -> int:
    """Number of terminal columns ``text`` takes.

    Wide and fullwidth characters (CJK, most emoji) take two columns. Marks
    (``Mn``, ``Me``) and format characters (``Cf``) take none, and so does
    the character right after a zero-width joiner, because terminals draw
    a sequence such as the technologist emoji as a single emoji. Everything
    else takes one column. This is an approximation of what terminals do,
    enough to align the summary table.
    """
    width = 0
    after_joiner = False
    for char in text:
        if after_joiner:
            after_joiner = False
            continue
        if char == ZERO_WIDTH_JOINER:
            after_joiner = True
            continue
        if unicodedata.category(char) in ("Mn", "Me", "Cf"):
            continue
        width += 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1
    return width


def _pad(text: str, width: int) -> str:
    """Left-align ``text`` in ``width`` terminal columns."""
    return text + " " * (width - _display_width(text))
