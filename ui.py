"""Console user interface for the Flashcard Quizzer.

This is the only module, together with ``main.py``, that reads from or writes
to the console. ``ConsoleUI`` is a ``QuizObserver``: it shows each question
and the feedback for each answer. ``prompt_answer`` is the engine's answer
provider, and ``render_summary`` formats the statistics at the end.
"""

import os
import sys

from models import Flashcard
from observers import QuizObserver
from stats import SessionStats

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"

EXIT_COMMAND = "exit"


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
            print(self._paint("¡Correcto!", GREEN))
        else:
            print(self._paint(f"Incorrecto. La respuesta era: {card.back}", RED))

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
        answer = input(f"Tu respuesta ('{EXIT_COMMAND}' para salir): ")
    except (KeyboardInterrupt, EOFError):
        print()  # Ctrl+C / Ctrl+D leave the cursor on the prompt line.
        return None
    if answer.strip().lower() == EXIT_COMMAND:
        return None
    return answer


def render_summary(stats: SessionStats, detailed: bool) -> str:
    """Format the statistics of a quiz.

    Both formats show the total, the accuracy with one decimal and every
    missed term ("Omitidos: ninguno" if there are none).

    Args:
        stats: The statistics of the run.
        detailed: ``False`` for one line; ``True`` for a table that also
            shows the correct and incorrect answers.
    """
    missed = "Omitidos: " + (", ".join(stats.missed_terms) or "ninguno")
    accuracy = f"{stats.accuracy:.1f}%"
    if not detailed:
        questions = "pregunta" if stats.total == 1 else "preguntas"
        return (
            f"Resumen: {stats.total} {questions} · {accuracy} de precisión · {missed}"
        )
    rows = [
        ("Total de preguntas", str(stats.total)),
        ("Correctas", str(stats.correct)),
        ("Incorrectas", str(stats.total - stats.correct)),
        ("Precisión", accuracy),
    ]
    return _render_table(rows, missed)


def _render_table(rows: list[tuple[str, str]], footer: str) -> str:
    """Draw ``rows`` as a two-column box table with ``footer`` below them."""
    label_width = max(len(label) for label, _ in rows)
    value_width = max(len(value) for _, value in rows)
    # The footer spans both columns (and the separator between them).
    value_width = max(value_width, len(footer) - label_width - 3)
    footer_width = label_width + value_width + 3

    lines = [f"┌{'─' * (label_width + 2)}┬{'─' * (value_width + 2)}┐"]
    for label, value in rows:
        lines.append(f"│ {label:<{label_width}} │ {value:<{value_width}} │")
    lines.append(f"├{'─' * (label_width + 2)}┴{'─' * (value_width + 2)}┤")
    lines.append(f"│ {footer:<{footer_width}} │")
    lines.append(f"└{'─' * (footer_width + 2)}┘")
    return "\n".join(lines)
