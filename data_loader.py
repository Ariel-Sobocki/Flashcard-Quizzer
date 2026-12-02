"""Load flashcard decks from JSON files.

Two layouts are accepted:

* A list of cards: ``[{"front": "...", "back": "..."}, ...]``
* An object with a ``cards`` list: ``{"cards": [{"front": ..., "back": ...}]}``

Every failure, including low-level I/O and JSON errors, is reported as
``FlashcardLoadError`` with the original exception chained as its cause.
"""

import json
import unicodedata
from pathlib import Path
from typing import Any

from models import Flashcard
from utils.file_handler import read_json_file

REQUIRED_FIELDS = ("front", "back")

# Control characters a card may contain: they only move the cursor within
# the text. Any other one (ESC, BEL, CR, DEL, C1 codes such as CSI...) could
# let a shared deck clear the screen or change the terminal's title.
ALLOWED_CONTROL_CHARS = frozenset("\n\t")

# Unicode bidirectional controls (category Cf, so the Cc check misses them).
# They make the terminal show text in a different order than it is stored,
# so a shared deck could display one answer and expect another.
BIDI_CONTROL_CHARS = frozenset(
    "\u061c"  # ARABIC LETTER MARK
    "\u200e\u200f"  # LEFT-TO-RIGHT and RIGHT-TO-LEFT MARK
    "\u202a\u202b\u202c\u202d\u202e"  # LRE, RLE, PDF, LRO, RLO
    "\u2066\u2067\u2068\u2069"  # LRI, RLI, FSI, PDI
)

# The zero-width joiner (U+200D, category Cf) is allowed in ``back``: emoji
# keyboards insert it to build emoji such as the technologist.
ZERO_WIDTH_JOINER = "\u200d"


class FlashcardLoadError(Exception):
    """Raised when a deck cannot be read or is not a valid deck."""


def load_flashcards(path: str | Path) -> list[Flashcard]:
    """Load a deck from a JSON file.

    Args:
        path: Path to a JSON file with a list of cards or ``{"cards": [...]}``.

    Returns:
        The cards in file order, with ``front`` and ``back`` stripped and
        in Unicode NFC form.

    Raises:
        FlashcardLoadError: If the file cannot be read, is not valid JSON,
            or does not describe a valid, non-empty deck.

    Note:
        The whole file is loaded into memory (see ``read_json_file``). Peak
        memory is roughly 12 times the file size, so very large decks (for
        example 500 MB, about 6 GB of RAM), or an endless source such as
        ``/dev/zero``, run out of memory; that is reported as
        ``FlashcardLoadError``. Decks are expected to be small, so no size
        limit is enforced.

        Reading never times out: a path to a named pipe (FIFO) or to
        ``/dev/stdin`` waits until something writes to it and closes it.
    """
    data = _read_deck_json(path)
    raw_cards = _extract_card_list(data, path)
    return [_validate_card(raw, index, path) for index, raw in enumerate(raw_cards)]


def _read_deck_json(path: str | Path) -> Any:
    """Read and parse the JSON file, translating errors to ``FlashcardLoadError``.

    Raises:
        FlashcardLoadError: If the file is missing, is a directory, cannot be
            read (any ``OSError``), is not UTF-8, is not valid JSON (the
            message includes the line and column of the syntax error), is
            nested too deeply, contains a value Python cannot convert
            (such as an integer with more than 4300 digits), or does not
            fit in memory.
    """
    try:
        return read_json_file(path)
    except FileNotFoundError as err:
        raise FlashcardLoadError(f"File not found: {path}") from err
    except IsADirectoryError as err:
        raise FlashcardLoadError(f"Path is a directory: {path}") from err
    except PermissionError as err:
        raise FlashcardLoadError(f"Permission denied: {path}") from err
    except UnicodeDecodeError as err:
        raise FlashcardLoadError(f"File is not valid UTF-8: {path}") from err
    except json.JSONDecodeError as err:
        raise FlashcardLoadError(
            f"Malformed JSON in {path}: line {err.lineno}, "
            f"column {err.colno}: {err.msg}"
        ) from err
    except ValueError as err:
        # Must come after JSONDecodeError, which is a ValueError subclass.
        # Raised, for example, by integers longer than Python's digit limit.
        raise FlashcardLoadError(f"Invalid JSON value in {path}: {err}") from err
    except RecursionError as err:
        raise FlashcardLoadError(
            f"JSON nested too deeply in {path}: cannot be processed"
        ) from err
    except MemoryError as err:
        # By the time this runs, the partly read data has been released.
        raise FlashcardLoadError(f"File too large to load: {path}") from err
    except OSError as err:
        # Must come after the specific OSError subclasses above. Covers, for
        # example, a file name that is too long or a loop of symbolic links.
        raise FlashcardLoadError(
            f"Could not read file {path}: {err.strerror or err}"
        ) from err


def _extract_card_list(data: Any, source: str | Path) -> list[Any]:
    """Return the list of raw cards from either supported layout.

    Raises:
        FlashcardLoadError: If an object has no ``cards`` key, the cards are
            not a list, or the list is empty.
    """
    if isinstance(data, dict):
        if "cards" not in data:
            raise FlashcardLoadError(f'{source}: missing the "cards" key')
        data = data["cards"]
    if not isinstance(data, list):
        raise FlashcardLoadError(f"{source}: the deck must be a list of cards")
    if not data:
        raise FlashcardLoadError(f"{source}: the deck is empty")
    return data


def _validate_card(raw: Any, index: int, source: str | Path) -> Flashcard:
    """Validate one raw card and build a ``Flashcard`` with clean values.

    The values are stripped and put in Unicode NFC form.

    Args:
        raw: The card as parsed from JSON.
        index: 0-based position of the card in the deck, used in messages.
        source: The deck path, used in messages.

    Raises:
        FlashcardLoadError: If the card is not an object, lacks ``front`` or
            ``back``, one of them is not a non-empty string, it contains
            a control character other than newline and tab or a Unicode
            bidirectional control (after stripping the surrounding
            whitespace), or ``back`` contains a newline (the answer is
            typed on a single line) or a character that cannot be typed
            (see ``_has_untypeable_char``).
    """
    if not isinstance(raw, dict):
        raise FlashcardLoadError(
            f"{source}: the card at index {index} is not an object"
        )
    for field in REQUIRED_FIELDS:
        if field not in raw:
            raise FlashcardLoadError(
                f'{source}: the card at index {index} is missing "{field}"'
            )
        value = raw[field]
        if not isinstance(value, str) or not value.strip():
            raise FlashcardLoadError(
                f'{source}: in the card at index {index}, "{field}" must be a '
                "non-empty string"
            )
        if _has_forbidden_control_char(value.strip()):
            raise FlashcardLoadError(
                f'{source}: in the card at index {index}, "{field}" contains '
                "forbidden control characters"
            )
    # The answer is typed with input(), which reads a single line: a back
    # with a line break could never be answered correctly.
    if "\n" in raw["back"].strip():
        raise FlashcardLoadError(
            f'{source}: in the card at index {index}, "back" contains a line '
            "break, but answers are typed on a single line"
        )
    if _has_untypeable_char(raw["back"].strip()):
        raise FlashcardLoadError(
            f'{source}: in the card at index {index}, "back" contains an '
            "invisible character or a special space that cannot be typed as "
            "the answer"
        )
    # NFC joins a letter and its combining accent into one character, the
    # form keyboards type: an answer stored as "e" + U+0301 would otherwise
    # look like "é" and never match it.
    return Flashcard(
        front=unicodedata.normalize("NFC", raw["front"].strip()),
        back=unicodedata.normalize("NFC", raw["back"].strip()),
    )


def _has_forbidden_control_char(text: str) -> bool:
    """Whether ``text`` has a forbidden control character.

    Forbidden: any ``Cc`` character outside ``ALLOWED_CONTROL_CHARS``, and
    any of ``BIDI_CONTROL_CHARS``.
    """
    return any(
        (unicodedata.category(char) == "Cc" and char not in ALLOWED_CONTROL_CHARS)
        or char in BIDI_CONTROL_CHARS
        for char in text
    )


def _has_untypeable_char(text: str) -> bool:
    """Whether ``text`` has a character the user cannot type as the answer.

    These characters look like nothing or like a plain space, so the user
    would see the right answer and still never match it: format characters
    (``Cf``, such as the zero-width space or the soft hyphen) except
    ``ZERO_WIDTH_JOINER``, line and paragraph separators (``Zl``, ``Zp``) and
    any space other than U+0020 (``Zs``, such as the no-break space).
    """
    for char in text:
        category = unicodedata.category(char)
        if category == "Cf" and char != ZERO_WIDTH_JOINER:
            return True
        if category in ("Zl", "Zp") or (category == "Zs" and char != " "):
            return True
    return False
