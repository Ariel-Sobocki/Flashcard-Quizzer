"""Edge cases for data_loader.load_flashcards (step 2, review fixes).

Every failure must surface as ``FlashcardLoadError`` with the original
exception chained, never as a traceback with a low-level exception.
"""

import os
from pathlib import Path

import pytest

import data_loader
from data_loader import FlashcardLoadError, load_flashcards

# --------------------------------------------------------------------------
# Finding #1: deeply nested JSON -> RecursionError
# --------------------------------------------------------------------------


def test_deeply_nested_json_raises_load_error(tmp_path: Path) -> None:
    path = tmp_path / "nested.json"
    path.write_text("[" * 100_000 + "]" * 100_000, encoding="utf-8")

    with pytest.raises(FlashcardLoadError, match="nested too deeply") as exc_info:
        load_flashcards(path)

    assert isinstance(exc_info.value.__cause__, RecursionError)


# --------------------------------------------------------------------------
# Finding #2: integer longer than Python's conversion limit -> ValueError
# --------------------------------------------------------------------------


def test_huge_integer_raises_load_error(tmp_path: Path) -> None:
    path = tmp_path / "huge_number.json"
    path.write_text('[{"front": "a", "back": ' + "9" * 5000 + "}]", encoding="utf-8")

    with pytest.raises(FlashcardLoadError, match=str(path)) as exc_info:
        load_flashcards(path)

    assert type(exc_info.value.__cause__) is ValueError


# --------------------------------------------------------------------------
# Finding #3: other OSError subclasses
# --------------------------------------------------------------------------


def test_file_name_too_long_raises_load_error(tmp_path: Path) -> None:
    path = tmp_path / ("a" * 300 + ".json")

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(path)

    assert isinstance(exc_info.value.__cause__, OSError)


def test_symlink_loop_raises_load_error(tmp_path: Path) -> None:
    first = tmp_path / "loop_a.json"
    second = tmp_path / "loop_b.json"
    first.symlink_to(second)
    second.symlink_to(first)

    with pytest.raises(FlashcardLoadError) as exc_info:
        load_flashcards(first)

    assert isinstance(exc_info.value.__cause__, OSError)


# --------------------------------------------------------------------------
# Finding #7: missing coverage for directory, permission and binary file
# --------------------------------------------------------------------------


def test_directory_raises_load_error(tmp_path: Path) -> None:
    with pytest.raises(FlashcardLoadError, match="is a directory") as exc_info:
        load_flashcards(tmp_path)

    assert isinstance(exc_info.value.__cause__, IsADirectoryError)


@pytest.mark.skipif(
    not hasattr(os, "geteuid") or os.geteuid() == 0,
    reason="root can read files without read permission",
)
def test_unreadable_file_raises_load_error(tmp_path: Path) -> None:
    path = tmp_path / "secret.json"
    path.write_text('[{"front": "a", "back": "b"}]', encoding="utf-8")
    path.chmod(0o000)
    try:
        with pytest.raises(FlashcardLoadError, match="Permission denied") as exc_info:
            load_flashcards(path)
    finally:
        path.chmod(0o600)

    assert isinstance(exc_info.value.__cause__, PermissionError)


def test_binary_file_raises_load_error(tmp_path: Path) -> None:
    path = tmp_path / "binary.json"
    path.write_bytes(b"\x89PNG\r\n\x1a\n\xff\xfe\x00\x00")

    with pytest.raises(FlashcardLoadError, match="UTF-8") as exc_info:
        load_flashcards(path)

    assert isinstance(exc_info.value.__cause__, UnicodeDecodeError)


# --------------------------------------------------------------------------
# Code review checklist, finding #5: content that does not fit in memory
# --------------------------------------------------------------------------


def test_out_of_memory_raises_load_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An endless source such as /dev/zero ends in MemoryError while reading.

    Filling the RAM in a test is not an option, so the reader is replaced
    by one that raises the same error.
    """

    def out_of_memory(path: str | Path) -> None:
        raise MemoryError

    monkeypatch.setattr(data_loader, "read_json_file", out_of_memory)
    path = tmp_path / "huge.json"

    with pytest.raises(FlashcardLoadError, match="too large") as exc_info:
        load_flashcards(path)

    assert str(path) in str(exc_info.value)
    assert isinstance(exc_info.value.__cause__, MemoryError)
