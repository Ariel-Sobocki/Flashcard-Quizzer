"""Tests for utils/file_handler.py and data_loader.py (step 2).

Behaviour under test comes from docs/architecture.md:

* ``read_json_file(path)`` reads a UTF-8 file and returns the parsed JSON.
* ``load_flashcards(path)`` accepts a list of cards or ``{"cards": [...]}``,
  strips values, and raises ``FlashcardLoadError`` (never a low-level
  exception) for every invalid input, chaining the original error.
"""

import json
import re
from pathlib import Path

import pytest

from data_loader import FlashcardLoadError, load_flashcards
from models import Flashcard
from quiz_engine import QuizEngine
from utils.file_handler import read_json_file

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def write_deck(tmp_path: Path, content: str, name: str = "deck.json") -> Path:
    """Write ``content`` as-is to a file inside ``tmp_path`` and return its path."""
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    return path


# --------------------------------------------------------------------------
# Required tests
# --------------------------------------------------------------------------


def test_load_valid_flashcards_array(tmp_path: Path) -> None:
    path = write_deck(
        tmp_path,
        '[{"front": "API", "back": "Application Programming Interface"},'
        ' {"front": "CPU", "back": "Central Processing Unit"}]',
    )

    cards = load_flashcards(path)

    assert cards == [
        Flashcard(front="API", back="Application Programming Interface"),
        Flashcard(front="CPU", back="Central Processing Unit"),
    ]


def test_load_invalid_json(tmp_path: Path) -> None:
    path = write_deck(tmp_path, '[{"front": "API", "back": "x"},')

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    assert not isinstance(exc_info.value, json.JSONDecodeError)
    assert isinstance(exc_info.value.__cause__, json.JSONDecodeError)


@pytest.mark.parametrize("missing", ["front", "back"])
def test_load_missing_required_field(tmp_path: Path, missing: str) -> None:
    card = {"front": "API", "back": "Application Programming Interface"}
    del card[missing]
    path = write_deck(tmp_path, json.dumps([card]))

    with pytest.raises(FlashcardLoadError, match=f'is missing "{missing}"'):
        load_flashcards(path)


# --------------------------------------------------------------------------
# Valid inputs
# --------------------------------------------------------------------------


def test_load_valid_flashcards_object_format(tmp_path: Path) -> None:
    path = write_deck(
        tmp_path,
        '{"cards": [{"front": "def", "back": "defines a function"},'
        ' {"front": "len", "back": "returns the length"}]}',
    )

    cards = load_flashcards(path)

    assert cards == [
        Flashcard(front="def", back="defines a function"),
        Flashcard(front="len", back="returns the length"),
    ]


def test_load_accepts_str_path(tmp_path: Path) -> None:
    path = write_deck(tmp_path, '[{"front": "API", "back": "x"}]')

    assert load_flashcards(str(path)) == [Flashcard(front="API", back="x")]


def test_load_strips_values(tmp_path: Path) -> None:
    path = write_deck(
        tmp_path,
        '[{"front": "  API\\t", "back": "\\n Application Programming Interface  "}]',
    )

    cards = load_flashcards(path)

    assert cards == [Flashcard(front="API", back="Application Programming Interface")]


# --------------------------------------------------------------------------
# Invalid inputs
# --------------------------------------------------------------------------


def test_load_missing_file_raises_load_error(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.json"

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(missing)

    assert isinstance(exc_info.value.__cause__, FileNotFoundError)


@pytest.mark.parametrize(
    "content",
    [
        pytest.param("[]", id="empty-array"),
        pytest.param('{"cards": []}', id="empty-cards-object"),
        pytest.param('[{"front": "API", "back": 123}]', id="back-not-string"),
        pytest.param('[{"front": "API", "back": null}]', id="back-null"),
        pytest.param('[{"front": 7, "back": "seven"}]', id="front-not-string"),
        pytest.param('[{"front": "", "back": "x"}]', id="front-empty"),
        pytest.param('[{"front": "   ", "back": "x"}]', id="front-only-spaces"),
        pytest.param('[{"front": "API", "back": " \\t "}]', id="back-only-spaces"),
        pytest.param('[{"back": "x"}]', id="missing-front"),
        pytest.param('["API"]', id="card-not-object"),
        pytest.param("42", id="root-number"),
        pytest.param('"hello"', id="root-string"),
        pytest.param("null", id="root-null"),
        pytest.param('{"cards": "x"}', id="cards-not-list"),
        pytest.param(
            '{"deck": [{"front": "A", "back": "B"}]}', id="object-without-cards"
        ),
    ],
)
def test_load_invalid_deck_raises_load_error(tmp_path: Path, content: str) -> None:
    path = write_deck(tmp_path, content)

    with pytest.raises(FlashcardLoadError):
        load_flashcards(path)


def test_invalid_json_message_mentions_line(tmp_path: Path) -> None:
    # The syntax error (missing comma between cards) is on line 3.
    path = write_deck(
        tmp_path,
        "[\n"
        '  {"front": "API", "back": "x"},\n'
        '  {"front": "CPU", "back": "y"} {"front": "DNS", "back": "z"}\n'
        "]\n",
    )

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    assert re.search(r"(?i)\bline\s*3\b", str(exc_info.value))


def test_missing_field_message_mentions_card_index(tmp_path: Path) -> None:
    # The third card (0-based index 2) has no "back".
    path = write_deck(
        tmp_path,
        '[{"front": "A", "back": "a"}, {"front": "B", "back": "b"}, {"front": "C"}]',
    )

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    message = str(exc_info.value)
    assert re.search(r"(?i)\bindex\s*2\b", message)
    assert "back" in message


@pytest.mark.parametrize(
    ("card", "field"),
    [
        pytest.param({"front": "Hello\x1b[2J", "back": "x"}, "front", id="csi-clear"),
        pytest.param(
            {"front": "A", "back": "\x1b]0;title\x07"}, "back", id="osc-title"
        ),
        pytest.param({"front": "A\x9b2J", "back": "x"}, "front", id="c1-csi"),
        pytest.param({"front": "A", "back": "x\x7f"}, "back", id="delete"),
        pytest.param({"front": "A\rB", "back": "x"}, "front", id="carriage-return"),
    ],
)
def test_control_characters_are_rejected(
    tmp_path: Path, card: dict[str, str], field: str
) -> None:
    """Global finding #3: a deck cannot send terminal control sequences."""
    path = write_deck(tmp_path, json.dumps([{"front": "OK", "back": "ok"}, card]))

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    message = str(exc_info.value)
    assert "index 1" in message
    assert f'"{field}"' in message
    assert "control characters" in message


def test_newline_and_tab_inside_a_card_are_allowed(tmp_path: Path) -> None:
    """Global finding #3: only the harmful control characters are rejected."""
    card = {"front": "line 1\nline 2", "back": "a\tb"}
    path = write_deck(tmp_path, json.dumps([card]))

    assert load_flashcards(path) == [Flashcard(front=card["front"], back=card["back"])]


def test_newline_inside_back_is_rejected(tmp_path: Path) -> None:
    """Checklist review: the answer is read with input(), one line only.

    A ``back`` with a line break could never be answered correctly, so the
    deck is rejected when it loads, naming the card and the field.
    """
    cards = [{"front": "OK", "back": "ok"}, {"front": "Q", "back": "line 1\nline 2"}]
    path = write_deck(tmp_path, json.dumps(cards))

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    message = str(exc_info.value)
    assert "index 1" in message
    assert '"back"' in message
    assert "line break" in message


# --------------------------------------------------------------------------
# utils/file_handler.py
# --------------------------------------------------------------------------


def test_read_json_file_returns_parsed_json(tmp_path: Path) -> None:
    path = write_deck(tmp_path, '{"cards": [{"front": "Ñandú", "back": "bird"}]}')

    assert read_json_file(path) == {"cards": [{"front": "Ñandú", "back": "bird"}]}


def test_read_json_file_accepts_str_path(tmp_path: Path) -> None:
    path = write_deck(tmp_path, "[1, 2, 3]")

    assert read_json_file(str(path)) == [1, 2, 3]


# --------------------------------------------------------------------------
# Smoke test with the real decks
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("filename", "expected_count", "first_front"),
    [
        ("glossary.json", 10, "API"),
        ("python_basics.json", 8, "Which keyword defines a function?"),
    ],
)
def test_smoke_load_real_decks(
    filename: str, expected_count: int, first_front: str
) -> None:
    cards = load_flashcards(DATA_DIR / filename)

    assert len(cards) == expected_count
    assert all(isinstance(card, Flashcard) for card in cards)
    assert cards[0].front == first_front


@pytest.mark.parametrize(
    ("card", "field"),
    [
        pytest.param({"front": "abc\u202edef", "back": "x"}, "front", id="rlo"),
        pytest.param({"front": "A", "back": "\u2067yes\u2069"}, "back", id="rli-pdi"),
        pytest.param({"front": "A\u200f", "back": "x"}, "front", id="rlm"),
        pytest.param({"front": "A", "back": "\u061cx"}, "back", id="alm"),
    ],
)
def test_bidi_control_characters_are_rejected(
    tmp_path: Path, card: dict[str, str], field: str
) -> None:
    """Checklist finding #6: a deck cannot show text in a misleading order."""
    path = write_deck(tmp_path, json.dumps([{"front": "OK", "back": "ok"}, card]))

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    message = str(exc_info.value)
    assert "index 1" in message
    assert f'"{field}"' in message
    assert "control characters" in message


def test_other_format_characters_are_allowed(tmp_path: Path) -> None:
    """Checklist finding #6: only bidi controls are rejected, not every Cf.

    The zero-width joiner (U+200D) builds emoji such as the technologist.
    """
    card = {"front": "\U0001f469\u200d\U0001f4bb", "back": "technologist"}
    path = write_deck(tmp_path, json.dumps([card]))

    assert load_flashcards(path) == [
        Flashcard(front=card["front"], back="technologist")
    ]


@pytest.mark.parametrize(
    "back",
    [
        pytest.param("New\u00a0York", id="no-break-space"),
        pytest.param("New\u202fYork", id="narrow-no-break-space"),
        pytest.param("ab\u200bc", id="zero-width-space"),
        pytest.param("data\u00adbase", id="soft-hyphen"),
        pytest.param("a\u2060b", id="word-joiner"),
        pytest.param("a\ufeffb", id="zero-width-no-break-space"),
        pytest.param("a\u2028b", id="line-separator"),
        pytest.param("a\u2029b", id="paragraph-separator"),
    ],
)
def test_back_with_untypeable_characters_is_rejected(tmp_path: Path, back: str) -> None:
    """Third checklist pass, finding #1: the answer must be typeable.

    These characters look like nothing or like a plain space on screen, so
    the user would see the right answer and still never match it.
    """
    path = write_deck(
        tmp_path,
        json.dumps([{"front": "OK", "back": "ok"}, {"front": "Q", "back": back}]),
    )

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    message = str(exc_info.value)
    assert "index 1" in message
    assert '"back"' in message
    assert "cannot be typed" in message


@pytest.mark.parametrize(
    "card",
    [
        pytest.param({"front": "New\u00a0York?", "back": "yes"}, id="nbsp-in-front"),
        pytest.param({"front": "a\u200bb", "back": "ab"}, id="zwsp-in-front"),
        pytest.param(
            {"front": "Coder emoji", "back": "\U0001f469\u200d\U0001f4bb"},
            id="zwj-emoji-in-back",
        ),
        pytest.param({"front": "Q", "back": "a\tb c"}, id="tab-and-space-in-back"),
    ],
)
def test_typeable_back_and_any_front_are_allowed(
    tmp_path: Path, card: dict[str, str]
) -> None:
    """Third checklist pass, finding #1: only ``back`` is checked.

    ``front`` is only shown, and the zero-width joiner stays allowed in
    ``back`` because emoji keyboards insert it.
    """
    path = write_deck(tmp_path, json.dumps([card]))

    assert load_flashcards(path) == [Flashcard(front=card["front"], back=card["back"])]


@pytest.mark.parametrize("field", ["front", "back"])
def test_values_are_normalized_to_nfc(tmp_path: Path, field: str) -> None:
    """Fourth checklist pass, finding #2: an accent stored in NFD form.

    "e" followed by a combining acute accent (NFD) looks like "é" (NFC), the
    form keyboards type, but compares as a different string.
    """
    card = {"front": "Q", "back": "A", field: "cafe\u0301"}
    path = write_deck(tmp_path, json.dumps([card]))

    loaded = load_flashcards(path)[0]

    assert getattr(loaded, field) == "café"


def test_nfd_back_matches_a_typed_nfc_answer(tmp_path: Path) -> None:
    """Fourth checklist pass, finding #2: the typed answer now matches."""
    path = write_deck(tmp_path, json.dumps([{"front": "Q", "back": "cafe\u0301"}]))

    card = load_flashcards(path)[0]

    assert QuizEngine.check_answer(card, "café")
