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


class FlashcardLoadError(Exception):
    """Raised when a deck cannot be read or is not a valid deck."""


def load_flashcards(path: str | Path) -> list[Flashcard]:
    """Load a deck from a JSON file.

    Args:
        path: Path to a JSON file with a list of cards or ``{"cards": [...]}``.

    Returns:
        The cards in file order, with ``front`` and ``back`` stripped.

    Raises:
        FlashcardLoadError: If the file cannot be read, is not valid JSON,
            or does not describe a valid, non-empty deck.

    Note:
        The whole file is loaded into memory (see ``read_json_file``). Peak
        memory is roughly 12 times the file size, so very large decks (for
        example 500 MB, about 6 GB of RAM) may fail with ``MemoryError``.
        Decks are expected to be small, so no size limit is enforced.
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
            nested too deeply, or contains a value Python cannot convert
            (such as an integer with more than 4300 digits).
    """
    try:
        return read_json_file(path)
    except FileNotFoundError as err:
        raise FlashcardLoadError(f"No se encontró el archivo: {path}") from err
    except IsADirectoryError as err:
        raise FlashcardLoadError(f"La ruta es un directorio: {path}") from err
    except PermissionError as err:
        raise FlashcardLoadError(f"Sin permiso para leer: {path}") from err
    except UnicodeDecodeError as err:
        raise FlashcardLoadError(f"El archivo no es UTF-8 válido: {path}") from err
    except json.JSONDecodeError as err:
        raise FlashcardLoadError(
            f"JSON mal formado en {path}: línea {err.lineno}, "
            f"columna {err.colno}: {err.msg}"
        ) from err
    except ValueError as err:
        # Must come after JSONDecodeError, which is a ValueError subclass.
        # Raised, for example, by integers longer than Python's digit limit.
        raise FlashcardLoadError(f"Valor JSON no válido en {path}: {err}") from err
    except RecursionError as err:
        raise FlashcardLoadError(
            f"JSON demasiado anidado en {path}: no se puede procesar"
        ) from err
    except OSError as err:
        # Must come after the specific OSError subclasses above. Covers, for
        # example, a file name that is too long or a loop of symbolic links.
        raise FlashcardLoadError(
            f"No se pudo leer el archivo {path}: {err.strerror or err}"
        ) from err


def _extract_card_list(data: Any, source: str | Path) -> list[Any]:
    """Return the list of raw cards from either supported layout.

    Raises:
        FlashcardLoadError: If an object has no ``cards`` key, the cards are
            not a list, or the list is empty.
    """
    if isinstance(data, dict):
        if "cards" not in data:
            raise FlashcardLoadError(f'{source}: falta la clave "cards"')
        data = data["cards"]
    if not isinstance(data, list):
        raise FlashcardLoadError(f"{source}: el mazo debe ser una lista de cartas")
    if not data:
        raise FlashcardLoadError(f"{source}: el mazo está vacío")
    return data


def _validate_card(raw: Any, index: int, source: str | Path) -> Flashcard:
    """Validate one raw card and build a ``Flashcard`` with stripped values.

    Args:
        raw: The card as parsed from JSON.
        index: 0-based position of the card in the deck, used in messages.
        source: The deck path, used in messages.

    Raises:
        FlashcardLoadError: If the card is not an object, lacks ``front`` or
            ``back``, one of them is not a non-empty string, it contains
            a control character other than newline and tab (after
            stripping the surrounding whitespace), or ``back`` contains a
            newline (the answer is typed on a single line).
    """
    if not isinstance(raw, dict):
        raise FlashcardLoadError(
            f"{source}: la carta en el índice {index} no es un objeto"
        )
    for field in REQUIRED_FIELDS:
        if field not in raw:
            raise FlashcardLoadError(
                f'{source}: a la carta en el índice {index} le falta "{field}"'
            )
        value = raw[field]
        if not isinstance(value, str) or not value.strip():
            raise FlashcardLoadError(
                f'{source}: en la carta en el índice {index}, "{field}" debe ser '
                "un texto no vacío"
            )
        if _has_forbidden_control_char(value.strip()):
            raise FlashcardLoadError(
                f'{source}: en la carta en el índice {index}, "{field}" tiene '
                "caracteres de control no permitidos"
            )
    # The answer is typed with input(), which reads a single line: a back
    # with a line break could never be answered correctly.
    if "\n" in raw["back"].strip():
        raise FlashcardLoadError(
            f'{source}: en la carta en el índice {index}, "back" tiene un salto '
            "de línea y la respuesta se escribe en una sola línea"
        )
    return Flashcard(front=raw["front"].strip(), back=raw["back"].strip())


def _has_forbidden_control_char(text: str) -> bool:
    """Whether ``text`` has a control character outside ``ALLOWED_CONTROL_CHARS``."""
    return any(
        unicodedata.category(char) == "Cc" and char not in ALLOWED_CONTROL_CHARS
        for char in text
    )
