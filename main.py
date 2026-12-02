"""Entry point for the Flashcard Quizzer CLI.

Usage::

    python main.py -f data/python_basics.json -m adaptive [--stats]
"""

import argparse
import sys
import textwrap

from data_loader import FlashcardLoadError, load_flashcards
from quiz_engine import QuizEngine, QuizModeFactory
from ui import ConsoleUI, prompt_answer, render_summary

# Conventional exit code for a program stopped with Ctrl+C (128 + SIGINT).
EXIT_INTERRUPTED = 130

HOW_TO_QUIT = """\
During the quiz, type 'exit' or press Ctrl+C (or Ctrl+D) to stop: the
statistics of the answered questions are still shown."""

# Width of the --help text, like argparse's default for an 80-column terminal.
HELP_WIDTH = 78


def _build_epilog() -> str:
    """List every registered mode with its description, then how to quit.

    The list comes from ``QuizModeFactory``, so a mode added with
    ``register`` shows up here without editing this file.
    """
    descriptions = QuizModeFactory.descriptions()
    name_width = max(len(name) for name in descriptions)
    indent = " " * (2 + name_width + 2)
    lines = ["modes:"]
    for name, description in descriptions.items():
        lines.append(
            textwrap.fill(
                description,
                width=HELP_WIDTH,
                initial_indent=f"  {name:<{name_width}}  ",
                subsequent_indent=indent,
            )
        )
    return "\n".join(lines) + "\n\n" + HOW_TO_QUIT


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Practice with flashcards in the terminal.",
        epilog=_build_epilog(),
        # Keeps the line breaks of the epilog (one line per mode).
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="JSON file with the flashcard deck.",
    )
    parser.add_argument(
        "-m",
        "--mode",
        # argparse applies ``type`` before checking ``choices``; the rule is
        # the factory's own, so -m accepts exactly what create() accepts.
        type=QuizModeFactory.normalize_name,
        choices=QuizModeFactory.available_modes(),
        default="sequential",
        help="Quiz mode (default: %(default)s).",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show the detailed statistics table instead of the compact summary.",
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
        print("\nCancelled.", file=sys.stderr)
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
