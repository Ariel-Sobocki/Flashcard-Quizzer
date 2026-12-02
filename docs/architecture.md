# Flashcard Quizzer Architecture

## Modules and responsibilities

| Module | Responsibility | Step |
| --- | --- | --- |
| `models.py` | Domain model: immutable `Flashcard`. No project dependencies. | 1 |
| `utils/file_handler.py` | Read a UTF-8 file and parse it as JSON. Knows nothing about cards. | 2 |
| `data_loader.py` | Validate the JSON (list or `{"cards": [...]}`) and turn it into `list[Flashcard]`. Every failure ends as `FlashcardLoadError`. | 2 |
| `observers.py` | The `QuizObserver` interface (**Observer**). It lives on its own so that `quiz_engine` and `stats` can import it without a circular import. | 8 |
| `quiz_engine.py` | Quiz modes (**Strategy**), mode selection (**Factory**) and the engine that notifies events (**Observer**). Re-exports `QuizObserver`. No `print`/`input` and no `ui` import. | 3, 4, 5 |
| `stats.py` | `SessionStats`: observer that counts answers and missed terms. No `print`/`input` and no `ui` import. | 5 |
| `ui.py` | The only module that prints and reads from the console: questions, colored feedback and summary. | 6 |
| `main.py` | `argparse` CLI: wires the pieces and returns the exit code. | 6 |

## Dependency diagram

The arrow `A --> B` means "A imports B". There are no cycles at run time.

```text
main.py
 ├──> data_loader.py ──> models.py
 │         └──────────> utils/file_handler.py
 ├──> quiz_engine.py ──> models.py, observers.py, stats.py
 ├──> stats.py ───────> observers.py, models.py
 ├──> ui.py ──────────> observers.py, stats.py, models.py
 └ (through the above) observers.py ──> models.py
                           ┆┄┄┄┄┄┄┄┄┄┄> stats.py   (only under TYPE_CHECKING, for the on_finish annotation)
```

## Public signatures

### `models.py` (step 1)

```python
@dataclass(frozen=True)
class Flashcard:
    front: str
    back: str
```

### `utils/file_handler.py` and `data_loader.py` (step 2)

```python
# utils/file_handler.py
def read_json_file(path: str | Path) -> Any
    # Opens with `with open(..., encoding="utf-8")` and `json.load`. No eval, pickle or yaml.load.

# data_loader.py
class FlashcardLoadError(Exception): ...

def load_flashcards(path: str | Path) -> list[Flashcard]
```

Expected behavior of `load_flashcards`:

- Accepts a list of `{"front", "back"}` or a `{"cards": [...]}` object. Applies `strip()` to the values and puts them in Unicode NFC form, so an accent stored as a letter plus a combining mark (NFD) matches what the user types. Fourth checklist pass, finding #2.
- Raises `FlashcardLoadError`, never `json.JSONDecodeError` or another low-level exception, when:
  - the file does not exist;
  - the JSON is malformed (the message mentions the line);
  - the deck is empty (`[]` or `{"cards": []}`);
  - the root is neither a list nor an object;
  - `{"cards": "x"}`, or an object without the `cards` key;
  - a card is missing `front` or `back` (the message mentions the card's index, **starting at 0** as in Python: the third card is index 2);
  - `front` or `back` is not a string, or is empty or only spaces;
  - `front` or `back` contains control characters (Unicode category `Cc`) other than `\n` and `\t`, after `strip()`: ESC, BEL, CR, DEL, C1 codes, etc. This way a shared deck cannot send sequences to the terminal (clear the screen, change the title). Step 8 global review, finding #3.
  - `front` or `back` contains a Unicode bidirectional control (U+061C, U+200E, U+200F, U+202A–U+202E, U+2066–U+2069; `BIDI_CONTROL_CHARS`). They are category `Cf`, so the `Cc` check misses them, and they make the terminal show text in a different order than it is stored. Other `Cf` characters, such as the zero-width joiner used in emoji, are allowed. Review with `code_review_checklist.md`, finding #6.
  - `back` contains a character that cannot be typed as the answer (`_has_untypeable_char`): a `Cf` character other than the zero-width joiner U+200D (zero-width space, soft hyphen, word joiner, U+FEFF...), a line or paragraph separator (`Zl`, `Zp`), or a space other than U+0020 (`Zs`, such as the no-break space). They look like nothing or like a plain space, so the answer could never be matched. `front` is not checked: it is only shown. Third pass with `code_review_checklist.md`, finding #1.
  - the file does not fit in memory (`MemoryError`, e.g. `-f /dev/zero`): "File too large to load". A FIFO or `/dev/stdin` is not detected: reading waits until the writer closes it. Review with `code_review_checklist.md`, finding #5.
  - `back` contains a `\n` (allowed in `front`): the answer is read with `input()`, which reads a single line, so that card could never be answered correctly. Review with `code_review_checklist.md`.
- Catches specific exceptions and chains them with `raise FlashcardLoadError(...) from err`. No bare `except:` and no `except Exception`. Prints nothing.

### `quiz_engine.py`: Strategy (step 3)

```python
class QuizMode(ABC):
    description: ClassVar[str] = ""                         # one line for --help
    def __init__(self, cards: list[Flashcard]) -> None      # ValueError if the list is empty
    @abstractmethod
    def next_card(self) -> Flashcard | None                 # None = the quiz is over
    def record_result(self, card: Flashcard, correct: bool) -> None   # does nothing by default

class SequentialMode(QuizMode): ...                         # deck order, from 1 to N
class RandomMode(QuizMode):
    def __init__(self, cards: list[Flashcard], rng: random.Random | None = None) -> None
        # Shuffles a copy with the injected rng, never the global random module; does not mutate the original list.
class AdaptiveMode(QuizMode):
    HITS_TO_CLEAR = 2
    DEFAULT_MAX_ROUNDS = 3                                  # also used by its description
    def __init__(self, cards: list[Flashcard], max_rounds: int = DEFAULT_MAX_ROUNDS) -> None
        # ValueError if max_rounds < 1. Algorithm in "AdaptiveMode behavior", below.
```

`AdaptiveMode` behavior (resolves open point 2):

- **Round 1:** goes through the whole deck in order, including repeated cards.
- **Pending:** a card is pending from the moment it is missed until it is answered correctly `HITS_TO_CLEAR` (2) times after that first miss. Misses add up across rounds.
- **Later rounds:** ask the pending cards sorted by accumulated misses, most first; ties keep deck order (stable `sort`). Equal cards share their counters, so they appear only once in these rounds.
- **End:** `next_card` returns `None` when no cards are pending or when `max_rounds` rounds have been played (round 1 counts). If the user always misses, each card appears exactly `max_rounds` times. Once it returns `None`, it keeps returning `None` even if a later `record_result` leaves a card pending.
- **Complexity:** O(max_rounds · N log N) time, because of each round's sort; O(1) per `next_card` and per `record_result`; O(N) memory. The round counter has a cap, so an infinite loop is impossible.
- **Example:** deck `[q1, q2, q3]`. In round 1, q1 and q2 are missed and q3 is correct. Round 2 asks q1 (correct) and q2 (missed), in deck order because they are tied. Round 3 asks q2 first (2 misses) and then q1 (1 miss).

### `quiz_engine.py`: Factory (step 4)

```python
class QuizModeFactory:
    _modes: dict[str, type[QuizMode]]                       # registry; choosing the class with if/elif is forbidden
    @classmethod
    def create(cls, name: str, cards: list[Flashcard], **kwargs: Any) -> QuizMode
        # Ignores case and spaces (" Adaptive "). The kwargs reach the constructor (e.g. max_rounds).
        # ValueError listing the valid modes if the name does not exist.
    @classmethod
    def available_modes(cls) -> list[str]                   # ["sequential", "random", "adaptive"]
    @classmethod
    def descriptions(cls) -> dict[str, str]                 # name -> description, in registration order
    @staticmethod
    def normalize_name(name: str) -> str                    # strip().lower(); used by create, register and -m
    @classmethod
    def register(cls, name: str, mode_cls: type[QuizMode]) -> None
        # TypeError if mode_cls does not inherit from QuizMode. Normalizes the name like create;
        # an existing name is replaced.
```

### `quiz_engine.py` and `stats.py`: Observer and engine (step 5)

```python
# observers.py (formerly in quiz_engine.py, which re-exports it)
class QuizObserver(ABC):
    def on_question(self, card: Flashcard) -> None
    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None
    def on_finish(self, stats: SessionStats) -> None

# quiz_engine.py
class QuizEngine:
    def __init__(self, mode: QuizMode,
                 answer_provider: Callable[[Flashcard], str | None]) -> None
    def attach(self, observer: QuizObserver) -> None
    def run(self) -> SessionStats
        # Per card: on_question -> answer_provider -> check_answer -> mode.record_result -> on_answer.
        # If answer_provider returns None, it stops; on_finish is called exactly once at the end, in both cases.
        # Does not catch KeyboardInterrupt: answer_provider, in the UI, handles it by returning None.
        # Catches no exception: if answer_provider or another observer raises, on_finish is not called.
        # The engine creates its own SessionStats (first observer); run() returns it and on_finish receives it.
        # RuntimeError if run() is called twice on the same engine.
    @staticmethod
    def check_answer(card: Flashcard, answer: str) -> bool
        # Case-insensitive, with strip() on both sides; an empty answer is incorrect.
        # Deliberate limits: lower(), not casefold() ("STRASSE" != "Straße"), and inner
        # whitespace must match exactly ("a  b" != "a b"). Checklist review, finding #7.

# stats.py
class SessionStats(QuizObserver):
    total: int
    correct: int
    @property
    def accuracy(self) -> float           # percentage; 0.0 with 0 questions (no ZeroDivisionError)
    @property
    def missed_terms(self) -> list[str]   # fronts missed at least once (even if answered correctly later),
                                          # without duplicates and in order of appearance
```

### `ui.py` and `main.py` (step 6)

```python
# ui.py
class ConsoleUI(QuizObserver):
    def __init__(self, use_color: bool | None = None) -> None
        # None = detect it: no colors if sys.stdout is not a TTY or if NO_COLOR is set.
        # Correct in green and incorrect in red (ANSI, no dependencies); a miss shows the right answer.

def prompt_answer(card: Flashcard) -> str | None
    # Returns the typed text; None on "exit" (case-insensitive), KeyboardInterrupt or EOFError.
    # Known limitation: a card whose answer is "exit" cannot be answered correctly.

def render_summary(stats: SessionStats, detailed: bool) -> str
    # Both formats include the total, the accuracy with 1 decimal and every missed term
    # ("Missed: none" if there are none). With 0 questions it shows 0.0%.
    # detailed=False: a single line, e.g. "Summary: 10 questions · 80.0% accuracy · Missed: DNS, TLS"
    #   (singular with 1: "1 question").
    # detailed=True: aligned multi-line table that also includes "Correct answers" and "Incorrect answers".
    #   At most TABLE_MAX_WIDTH (78) columns: the "Missed:" footer wraps over several lines.

# main.py
def build_parser() -> argparse.ArgumentParser
    # -f/--file (required)
    # -m/--mode (choices=QuizModeFactory.available_modes(), default "sequential");
    #   type=QuizModeFactory.normalize_name, which argparse applies before choices: -m Adaptive works.
    # --stats (action="store_true", help "Show the detailed statistics table instead of the compact summary.")
    # epilog: one line per registered mode, built with QuizModeFactory.descriptions(), and how to quit
    #   the quiz (exit, Ctrl+C or Ctrl+D); RawDescriptionHelpFormatter.
    # A new mode: a file that calls register() and an import in main.py; nothing else changes.
def main(argv: list[str] | None = None) -> int
    # Always shows the summary at the end; --stats only changes detailed.
    # Catches FlashcardLoadError: "Error: <message>" to stderr, returns 1, no traceback.
    # 0 when it finishes normally (also when the user quits with exit, Ctrl+C or Ctrl+D at the prompt);
    #   argparse exits with 2 if the arguments are invalid.
    # Ctrl+C at any other moment (e.g. while loading the deck): "Cancelled." to stderr and returns 130,
    #   no traceback. Catches KeyboardInterrupt, not generic exceptions.
    # The file ends with: if __name__ == "__main__": sys.exit(main())
```

## Rules

- `quiz_engine.py` and `stats.py` do not import `ui.py` or use `print`/`input`.
- Both summary views come from the same `SessionStats`, with no duplicated calculations.
- Type hints, docstrings (with `Raises:` where relevant) and PEP 8 throughout the code.

## Open points (resolve them in the prompt of the given step)

1. **Step 2: where `FlashcardLoadError` is defined.** If `file_handler.py` imported it from `data_loader.py`, there would be a circular import. Proposal: `read_json_file` lets the standard exceptions through (`FileNotFoundError`, `json.JSONDecodeError`, etc.) and `load_flashcards` wraps them in `FlashcardLoadError`.
2. **Step 3: priority in adaptive mode. Resolved on 2026-12-01:** a missed card stays pending until it is answered correctly 2 times (see "`AdaptiveMode` behavior"). The original problem was this: if missed cards are repeated in rounds and a correct card leaves the queue, all the pending cards in a round have the same number of misses, so "prioritize the most missed" never changes the order. However, step 3 requires testing that "the most missed card appears before one missed only once". The algorithm had to be defined so that this priority has an effect: for example, by reinserting each missed card into the queue during the same pass, or by keeping a missed card pending until it is answered correctly twice.
3. **Step 5: the cycle between `quiz_engine.py` and `stats.py`. Resolved on 2026-12-01:** the engine creates its own `SessionStats` in `__init__`, registers it as the first observer and returns it from `run()`, so there are always statistics even if nobody calls `attach`. Since the engine needs the class at run time, `quiz_engine.py` imports it inside `QuizEngine.__init__` (when both modules are already loaded) and uses `TYPE_CHECKING` only for the annotations. The original problem was this: `on_finish(stats: SessionStats)` and `run() -> SessionStats` need the `SessionStats` type, and `SessionStats` inherits from `QuizObserver`. `TYPE_CHECKING` had to be used for the annotation, and it had to be decided who creates the `SessionStats` that `run()` returns: the engine internally or the caller, passing it through `attach`.
   **Updated in step 8 (global review, finding #4):** `QuizObserver` moved to `observers.py`. Now `quiz_engine.py` imports `SessionStats` at the top of the file, without the import inside `__init__`. The only remaining `TYPE_CHECKING` is in `observers.py`, for the `on_finish` annotation.
