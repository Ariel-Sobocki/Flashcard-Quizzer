"""Low-level file access: read a UTF-8 file and parse it as JSON.

This module knows nothing about flashcards. It lets the standard
exceptions propagate so that ``data_loader`` can wrap them in
``FlashcardLoadError`` (importing that error here would create a
circular import).
"""

import json
from pathlib import Path
from typing import Any


def read_json_file(path: str | Path) -> Any:
    """Read a UTF-8 text file and return its parsed JSON content.

    Args:
        path: Path to the JSON file.

    Returns:
        The parsed JSON value (a ``list``, ``dict``, ``str``, number,
        ``bool`` or ``None``).

    Raises:
        FileNotFoundError: If the file does not exist.
        IsADirectoryError: If ``path`` is a directory.
        PermissionError: If the file cannot be read.
        UnicodeDecodeError: If the file is not valid UTF-8.
        json.JSONDecodeError: If the content is not valid JSON.
        ValueError: If a value cannot be converted, e.g. an integer with
            more than 4300 digits.
        RecursionError: If the JSON is nested too deeply.
        MemoryError: If the content does not fit in memory (e.g. an endless
            source such as ``/dev/zero``).
        OSError: For any other I/O error (e.g. a file name that is too long
            or a loop of symbolic links).

    Note:
        ``json.load`` reads and parses the whole file in memory; there is no
        streaming. Measured peak memory is about 12 times the file size
        (a ~45 MB deck peaked at ~560 MB), so a 500 MB file would need
        roughly 6 GB of RAM. This is acceptable for flashcard decks, which
        are small, but it is a known limitation.
    """
    with open(path, encoding="utf-8") as file:
        return json.load(file)
