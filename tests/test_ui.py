"""Tests for ui.py (step 6): console observer, answer prompt and summary.

Behaviour under test comes from docs/architecture.md:

* ``prompt_answer`` returns the typed text, or ``None`` with "exit" (any
  case), Ctrl+C (``KeyboardInterrupt``) or Ctrl+D (``EOFError``).
* ``ConsoleUI`` shows a hit in green and a miss in red (ANSI codes); a miss
  shows the correct answer. ``use_color=None`` detects it: no colors if
  stdout is not a TTY or if ``NO_COLOR`` is set.
* ``render_summary`` always includes the total, the accuracy with one decimal
  and every missed term ("Missed: none" if there are none).
  ``detailed=False`` is one line; ``detailed=True`` is a multi-line table
  that also shows "Correct answers" and "Incorrect answers".
"""

import re
from collections.abc import Iterator
from types import SimpleNamespace

import pytest

import ui
from models import Flashcard
from stats import SessionStats
from ui import ConsoleUI, prompt_answer, render_summary

GREEN = re.compile(r"\033\[(?:1;)?(?:32|92)m")
RED = re.compile(r"\033\[(?:1;)?(?:31|91)m")

CARD = Flashcard(front="DNS", back="Domain Name System")


def make_stats(results: list[tuple[str, bool]]) -> SessionStats:
    """Build stats from ``(front, correct)`` pairs, as the engine would."""
    stats = SessionStats()
    for front, correct in results:
        stats.on_answer(Flashcard(front=front, back="x"), "answer", correct)
    return stats


@pytest.fixture
def stdout_is_tty(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Make ui.py see stdout as a terminal.

    pytest swaps ``sys.stdout`` for capsys only when the test body starts,
    after the fixtures run, so patching ``sys.stdout.isatty`` here would hit
    an object the test never uses. Instead, ui.py's ``sys`` is replaced by a
    stand-in whose ``stdout.isatty()`` is True; ``print`` still writes to the
    real (captured) stdout.
    """
    fake_stdout = SimpleNamespace(isatty=lambda: True)
    monkeypatch.setattr(ui, "sys", SimpleNamespace(stdout=fake_stdout))
    yield


# --------------------------------------------------------------------------- #
# prompt_answer
# --------------------------------------------------------------------------- #


def test_prompt_answer_returns_typed_text(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("builtins.input", lambda prompt="": "Domain Name System")

    assert prompt_answer(CARD) == "Domain Name System"


@pytest.mark.parametrize("typed", ["exit", "EXIT"])
def test_prompt_answer_exit_returns_none(
    monkeypatch: pytest.MonkeyPatch, typed: str
) -> None:
    monkeypatch.setattr("builtins.input", lambda prompt="": typed)

    assert prompt_answer(CARD) is None


@pytest.mark.parametrize("error", [KeyboardInterrupt, EOFError])
def test_prompt_answer_ctrl_c_or_ctrl_d_returns_none(
    monkeypatch: pytest.MonkeyPatch, error: type[BaseException]
) -> None:
    """Ctrl+C and Ctrl+D become None instead of escaping (contract of step 5)."""

    def raise_error(prompt: str = "") -> str:
        raise error

    monkeypatch.setattr("builtins.input", raise_error)

    assert prompt_answer(CARD) is None


# --------------------------------------------------------------------------- #
# ConsoleUI
# --------------------------------------------------------------------------- #


def test_hit_is_green_and_miss_is_red_with_color(
    capsys: pytest.CaptureFixture[str],
) -> None:
    ui = ConsoleUI(use_color=True)

    ui.on_answer(CARD, "domain name system", True)
    hit = capsys.readouterr().out
    ui.on_answer(CARD, "wrong", False)
    miss = capsys.readouterr().out

    assert GREEN.search(hit)
    assert RED.search(miss)


def test_no_escape_codes_without_color(capsys: pytest.CaptureFixture[str]) -> None:
    ui = ConsoleUI(use_color=False)

    ui.on_question(CARD)
    ui.on_answer(CARD, "domain name system", True)
    ui.on_answer(CARD, "wrong", False)

    assert "\033" not in capsys.readouterr().out


@pytest.mark.usefixtures("stdout_is_tty")
def test_no_color_env_disables_colors(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """With a TTY, NO_COLOR alone is what turns the colors off."""
    monkeypatch.setenv("NO_COLOR", "1")
    ui = ConsoleUI(use_color=None)

    ui.on_answer(CARD, "domain name system", True)
    ui.on_answer(CARD, "wrong", False)

    assert "\033" not in capsys.readouterr().out


@pytest.mark.usefixtures("stdout_is_tty")
def test_auto_detection_uses_color_on_a_tty(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Control case for the test above: TTY and no NO_COLOR means colors."""
    monkeypatch.delenv("NO_COLOR", raising=False)
    ui = ConsoleUI(use_color=None)

    ui.on_answer(CARD, "domain name system", True)

    assert GREEN.search(capsys.readouterr().out)


def test_auto_detection_has_no_color_when_not_a_tty(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """capsys's stdout is not a TTY, so auto-detection turns colors off."""
    monkeypatch.delenv("NO_COLOR", raising=False)
    ui = ConsoleUI(use_color=None)

    ui.on_answer(CARD, "domain name system", True)

    assert "\033" not in capsys.readouterr().out


def test_miss_shows_the_correct_answer(capsys: pytest.CaptureFixture[str]) -> None:
    ui = ConsoleUI(use_color=False)

    ui.on_answer(CARD, "wrong", False)

    assert "Domain Name System" in capsys.readouterr().out


# --------------------------------------------------------------------------- #
# render_summary
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("detailed", [True, False])
def test_summary_has_total_accuracy_and_missed_terms(detailed: bool) -> None:
    """Functional requirement: both formats show the three numbers."""
    stats = make_stats(  # 4 of 6 correct -> 66.7%
        [
            ("DNS", False),
            ("API", True),
            ("TLS", False),
            ("HTTP", True),
            ("URL", True),
            ("CPU", True),
        ]
    )

    summary = render_summary(stats, detailed)

    assert re.search(r"\b6\b", summary)
    assert "66.7%" in summary
    assert "DNS" in summary
    assert "TLS" in summary


def test_compact_summary_is_one_line() -> None:
    stats = make_stats([("DNS", False), ("API", True), ("TLS", True)])

    assert "\n" not in render_summary(stats, detailed=False).strip()


def test_detailed_summary_has_correct_and_incorrect_on_several_lines() -> None:
    stats = make_stats([("DNS", False), ("API", True), ("TLS", True)])

    summary = render_summary(stats, detailed=True)

    assert re.search(r"Correct answers\D*2\b", summary)
    assert re.search(r"Incorrect answers\D*1\b", summary)
    assert len(summary.strip().splitlines()) > 1


@pytest.mark.parametrize("detailed", [True, False])
def test_summary_without_missed_terms_says_none(detailed: bool) -> None:
    stats = make_stats([("DNS", True), ("API", True)])

    assert "Missed: none" in render_summary(stats, detailed)


@pytest.mark.parametrize("detailed", [True, False])
def test_summary_with_no_answers_shows_zero_accuracy(detailed: bool) -> None:
    summary = render_summary(SessionStats(), detailed)

    assert "0.0%" in summary


# --------------------------------------------------------------------------- #
# Review findings (step 6, prompt D)
# --------------------------------------------------------------------------- #


def test_compact_summary_uses_singular_for_one_question() -> None:
    """Finding #6: "1 question", not "1 questions"."""
    summary = render_summary(make_stats([("DNS", True)]), detailed=False)

    assert "1 question " in summary
    assert "1 questions" not in summary


# --------------------------------------------------------------------------- #
# Review findings (code review checklist)
# --------------------------------------------------------------------------- #


def assert_box_is_aligned(table: str) -> None:
    """Every line of the box table ends at the same terminal column."""
    widths = {ui._display_width(line) for line in table.splitlines()}
    assert len(widths) == 1, table


@pytest.mark.parametrize("detailed", [True, False])
def test_summary_shows_a_multiline_front_on_one_line(detailed: bool) -> None:
    """Finding #1: a front with a line break or a tab must not split the summary."""
    stats = make_stats([("line 1\nline 2", False), ("a\tb", False)])

    summary = render_summary(stats, detailed)

    assert "Missed: line 1 line 2, a b" in summary
    assert "\t" not in summary
    if not detailed:
        assert "\n" not in summary


def test_detailed_summary_with_a_multiline_front_keeps_the_box() -> None:
    """Finding #1: the footer stays inside the box (one line per row)."""
    summary = render_summary(make_stats([("line 1\nline 2", False)]), True)

    assert len(summary.splitlines()) == 8  # 3 borders + 4 rows + footer
    assert_box_is_aligned(summary)


@pytest.mark.parametrize(
    "front", ["日本語のカード", "ＡＰＩ", "café", "cafe\u0301", "🐍 Python"]
)
def test_detailed_summary_aligns_wide_characters(front: str) -> None:
    """Finding #2: wide (CJK, emoji) and combining characters keep the box."""
    summary = render_summary(make_stats([(front, False)]), detailed=True)

    assert_box_is_aligned(summary)


@pytest.mark.parametrize(
    ("text", "width"),
    [("abc", 3), ("日本", 4), ("ＡＰＩ", 6), ("cafe\u0301", 4), ("", 0)],
)
def test_display_width_counts_terminal_columns(text: str, width: int) -> None:
    assert ui._display_width(text) == width


@pytest.mark.parametrize(
    ("text", "width"),
    [
        pytest.param("\U0001f469\u200d\U0001f4bb", 2, id="zwj-technologist"),
        pytest.param("\U0001f468\u200d\U0001f469\u200d\U0001f467", 2, id="zwj-family"),
        pytest.param("a\u200bb", 2, id="zero-width-space"),
        pytest.param("x\u20dd", 1, id="enclosing-mark"),
    ],
)
def test_display_width_ignores_zero_width_characters(text: str, width: int) -> None:
    """Third checklist pass, finding #2: ZWJ sequences take one emoji's columns."""
    assert ui._display_width(text) == width


# --------------------------------------------------------------------------- #
# Review findings (fourth checklist pass)
# --------------------------------------------------------------------------- #


def footer_text(table: str) -> str:
    """Return the footer of a box table, its lines joined with a space."""
    lines = table.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("├")) + 1
    return " ".join(line[2:-2].rstrip() for line in lines[start:-1])


def test_detailed_summary_wraps_a_long_missed_list() -> None:
    """Fourth checklist pass, finding #1: the table fits 80 columns.

    The footer used to keep every missed term on one line, so two long
    fronts already made the table 100 columns wide.
    """
    fronts = [f"Which keyword is number {i} in this deck?" for i in range(30)]
    stats = make_stats([(front, False) for front in fronts])

    summary = render_summary(stats, detailed=True)

    assert_box_is_aligned(summary)
    assert ui._display_width(summary.splitlines()[0]) <= ui.TABLE_MAX_WIDTH
    assert footer_text(summary) == "Missed: " + ", ".join(fronts)


def test_detailed_summary_cuts_a_term_wider_than_the_table() -> None:
    """Fourth checklist pass, finding #1: a word too long for a line is cut."""
    front = "x" * 200
    summary = render_summary(make_stats([(front, False)]), detailed=True)

    assert_box_is_aligned(summary)
    assert ui._display_width(summary.splitlines()[0]) <= ui.TABLE_MAX_WIDTH
    assert front in footer_text(summary).replace(" ", "")


def test_detailed_summary_keeps_a_short_footer_on_one_line() -> None:
    """Fourth checklist pass, finding #1: a short footer does not wrap."""
    summary = render_summary(make_stats([("DNS", False)]), detailed=True)

    assert len(summary.splitlines()) == 8  # 3 borders + 4 rows + footer
    assert footer_text(summary) == "Missed: DNS"


@pytest.mark.parametrize(
    ("text", "width", "lines"),
    [
        pytest.param("a bb ccc", 4, ["a bb", "ccc"], id="breaks-at-spaces"),
        pytest.param(
            "abcdefg h", 3, ["abc", "def", "g h"], id="cuts-a-long-first-word"
        ),
        pytest.param("日本語", 5, ["日本", "語"], id="never-splits-a-wide-char"),
        pytest.param("cafe\u0301s", 4, ["cafe\u0301", "s"], id="keeps-accent"),
    ],
)
def test_wrap_measures_terminal_columns(
    text: str, width: int, lines: list[str]
) -> None:
    assert ui._wrap(text, width) == lines
