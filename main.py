"""Entry point for the Flashcard Quizzer CLI.

Usage::

    python main.py -f data/python_basics.json -m adaptive [--stats]
"""

import argparse
import sys

from data_loader import FlashcardLoadError, load_flashcards
from quiz_engine import QuizEngine, QuizModeFactory
from ui import ConsoleUI, prompt_answer, render_summary

# Conventional exit code for a program stopped with Ctrl+C (128 + SIGINT).
EXIT_INTERRUPTED = 130

EPILOG = """\
modos:
  sequential  pregunta cada tarjeta una vez, en el orden del mazo
  random      pregunta cada tarjeta una vez, en orden aleatorio
  adaptive    repite las tarjetas falladas, primero las más falladas
              (hasta 3 rondas)

Durante el quiz, escribí 'exit' o apretá Ctrl+C (o Ctrl+D) para terminar:
igual se muestran las estadísticas de lo respondido."""


def _normalize_mode(name: str) -> str:
    """Ignore case and surrounding spaces in -m, like QuizModeFactory does."""
    return name.strip().lower()


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Practicá con tarjetas de memoria (flashcards) en la terminal.",
        epilog=EPILOG,
        # Keeps the line breaks of the epilog (one line per mode).
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="Archivo JSON con el mazo de tarjetas.",
    )
    parser.add_argument(
        "-m",
        "--mode",
        # argparse applies ``type`` before checking ``choices``.
        type=_normalize_mode,
        choices=QuizModeFactory.available_modes(),
        default="sequential",
        help="Modo de quiz (por defecto: %(default)s).",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help=(
            "Muestra la tabla de estadísticas detallada "
            "en lugar del resumen compacto."
        ),
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the quiz and always show the summary at the end.

    Args:
        argv: Command-line arguments; ``None`` uses ``sys.argv[1:]``.

    Returns:
        0 when the quiz ends (also if the user quits with exit, Ctrl+C or
        Ctrl+D at the answer prompt), 1 if the deck cannot be loaded, and
        130 if Ctrl+C arrives anywhere else (for example, while the deck
        loads). Invalid arguments make argparse exit with code 2.
    """
    args = build_parser().parse_args(argv)
    try:
        return _run(args)
    except KeyboardInterrupt:
        # Ctrl+C at the answer prompt never gets here: prompt_answer turns
        # it into None. This covers the rest of the run.
        print("\nCancelado.", file=sys.stderr)
        return EXIT_INTERRUPTED


def _run(args: argparse.Namespace) -> int:
    """Load the deck, run the quiz and print the summary.

    Returns:
        0 when the quiz ends, 1 if the deck cannot be loaded.
    """
    try:
        cards = load_flashcards(args.file)
    except FlashcardLoadError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    engine = QuizEngine(QuizModeFactory.create(args.mode, cards), prompt_answer)
    engine.attach(ConsoleUI())
    stats = engine.run()
    print()
    print(render_summary(stats, detailed=args.stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
