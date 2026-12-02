"""Tests for main.py (step 6): command-line arguments and a full run.

Behaviour under test comes from docs/architecture.md:

* ``-f/--file`` is required; ``-m/--mode`` accepts only the registered
  modes; argparse exits with code 2 on invalid arguments.
* The summary is always shown at the end; ``--stats`` only switches it to
  the detailed table.
* A deck that cannot be loaded prints "Error: ..." to stderr and returns 1,
  without a traceback. A finished quiz returns 0, also when the user quits.
"""

import json
import re
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from main import build_parser, main
from models import Flashcard
from quiz_engine import QuizMode, QuizModeFactory


@pytest.fixture
def deck(tmp_path: Path) -> Path:
    """Write a two-card deck in list format and return its path."""
    path = tmp_path / "deck.json"
    cards = [
        {"front": "DNS", "back": "Domain Name System"},
        {"front": "API", "back": "Application Programming Interface"},
    ]
    path.write_text(json.dumps(cards), encoding="utf-8")
    return path


def typed_answers(*answers: str | type[BaseException]) -> Callable[[str], str]:
    """Fake ``input``: returns ``answers`` in order; an exception class is raised."""
    remaining: Iterator[str | type[BaseException]] = iter(answers)

    def fake_input(prompt: str = "") -> str:
        answer = next(remaining)
        if isinstance(answer, type):
            raise answer
        return answer

    return fake_input


def test_missing_file_returns_1_with_error_on_stderr(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code = main(["-f", str(tmp_path / "missing.json")])

    out, err = capsys.readouterr()
    assert code == 1
    assert err.strip()
    assert "Traceback" not in out + err


def test_invalid_mode_exits_with_code_2(deck: Path) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["-f", str(deck), "-m", "turbo"])

    assert excinfo.value.code == 2


def test_file_is_required() -> None:
    with pytest.raises(SystemExit) as excinfo:
        main([])

    assert excinfo.value.code == 2


def test_parser_defaults_to_sequential_without_stats(deck: Path) -> None:
    args = build_parser().parse_args(["-f", str(deck)])

    assert args.mode == "sequential"
    assert args.stats is False


def test_help_describes_stats_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--help"])

    out = capsys.readouterr().out
    assert excinfo.value.code == 0
    assert "--stats" in out
    assert "detallada" in out


def test_full_quiz_shows_compact_summary_without_stats_flag(
    deck: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Without --stats the three required numbers are still shown, in one line."""
    monkeypatch.setattr("builtins.input", typed_answers("domain name system", "x"))

    code = main(["-f", str(deck), "-m", "sequential"])

    out = capsys.readouterr().out
    assert code == 0
    assert "50.0%" in out
    assert "API" in out
    assert "Correctas" not in out


def test_full_quiz_with_stats_flag_shows_detailed_table(
    deck: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", typed_answers("domain name system", "x"))

    code = main(["-f", str(deck), "-m", "sequential", "--stats"])

    out = capsys.readouterr().out
    assert code == 0
    assert "Correctas" in out
    assert "50.0%" in out


@pytest.mark.parametrize("quit_with", ["exit", KeyboardInterrupt, EOFError])
def test_quitting_mid_quiz_returns_0_and_shows_summary(
    deck: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    quit_with: str | type[BaseException],
) -> None:
    """exit, Ctrl+C and Ctrl+D stop the quiz and still show the answered ones."""
    monkeypatch.setattr(
        "builtins.input", typed_answers("domain name system", quit_with)
    )

    code = main(["-f", str(deck), "-m", "sequential"])

    out, err = capsys.readouterr()
    assert code == 0
    assert "100.0%" in out
    assert "Traceback" not in out + err


# --------------------------------------------------------------------------- #
# Review findings (step 6, prompt D)
# --------------------------------------------------------------------------- #


def main_without_escaping_interrupt(argv: list[str]) -> int:
    """Run main(); a KeyboardInterrupt that escapes fails the test.

    Without this, an escaping KeyboardInterrupt would stop the whole pytest
    session instead of failing just this test.
    """
    try:
        return main(argv)
    except KeyboardInterrupt:
        pytest.fail("KeyboardInterrupt escaped from main()")


def test_ctrl_c_while_loading_returns_130_without_traceback(
    deck: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Finding #2: Ctrl+C outside the answer prompt does not show a traceback."""

    def interrupted(path: object) -> None:
        raise KeyboardInterrupt

    monkeypatch.setattr("main.load_flashcards", interrupted)

    code = main_without_escaping_interrupt(["-f", str(deck)])

    out, err = capsys.readouterr()
    assert code == 130
    assert "Cancelado" in err
    assert "Traceback" not in out + err


def test_ctrl_c_between_questions_returns_130_without_traceback(
    deck: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Finding #2: Ctrl+C while the UI prints (not at the prompt) is handled too."""

    def interrupted(self: object, card: object) -> None:
        raise KeyboardInterrupt

    monkeypatch.setattr("ui.ConsoleUI.on_question", interrupted)

    code = main_without_escaping_interrupt(["-f", str(deck)])

    out, err = capsys.readouterr()
    assert code == 130
    assert "Cancelado" in err
    assert "Traceback" not in out + err


@pytest.mark.parametrize(
    ("typed", "expected"), [("Adaptive", "adaptive"), (" RANDOM ", "random")]
)
def test_mode_ignores_case_and_spaces(deck: Path, typed: str, expected: str) -> None:
    """Finding #3: -m normalizes the name like QuizModeFactory does."""
    args = build_parser().parse_args(["-f", str(deck), "-m", typed])

    assert args.mode == expected


def test_full_quiz_with_capitalized_mode(
    deck: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Finding #3: a whole run with -m Sequential works."""
    monkeypatch.setattr("builtins.input", typed_answers("domain name system", "x"))

    assert main(["-f", str(deck), "-m", "Sequential"]) == 0
    assert "50.0%" in capsys.readouterr().out


def test_help_explains_each_mode_and_how_to_quit(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Finding #7: --help says what every mode does and how to leave the quiz."""
    with pytest.raises(SystemExit):
        main(["--help"])

    out = capsys.readouterr().out
    for mode in ["sequential", "random", "adaptive"]:
        assert re.search(rf"^\s+{mode}\s+\S", out, re.MULTILINE), mode
    assert "exit" in out
    assert "Ctrl+C" in out


def test_help_lists_a_newly_registered_mode(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Global finding #1: a registered mode shows up in --help with no edits."""

    class LastFirstMode(QuizMode):
        description = "pregunta el mazo del final al principio"

        def next_card(self) -> Flashcard | None:
            return self._cards.pop() if self._cards else None

    # A copy of the registry, so the new mode never leaks into other tests.
    monkeypatch.setattr(QuizModeFactory, "_modes", dict(QuizModeFactory._modes))
    QuizModeFactory.register("last_first", LastFirstMode)

    with pytest.raises(SystemExit):
        main(["--help"])

    out = capsys.readouterr().out
    assert re.search(
        r"^\s+last_first\s+pregunta el mazo del final al principio$",
        out,
        re.MULTILINE,
    )
