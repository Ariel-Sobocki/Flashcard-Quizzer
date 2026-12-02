# Flashcard Quizzer

A command-line app for practicing with flashcards. It loads a deck from a JSON file and asks you each card in the terminal, in one of three modes:

- **sequential:** every card once, in deck order.
- **random:** every card once, in random order.
- **adaptive:** repeats the cards you missed, most missed first.

Each answer gets feedback in green (correct) or red (incorrect, with the right answer). At the end, a summary always shows the total number of questions, the accuracy percentage and the terms you missed.

## Requirements

- Python 3.10 or later.
- The program uses only the Python standard library. `requirements.txt` installs the development tools: pytest, pytest-cov, black, flake8, isort, mypy and bandit.

## Installation

```bash
git clone https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git
cd Flashcard-Quizzer
python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

With the virtual environment active, `python` points to the environment's Python. Every command in this README assumes the environment is active and that you are in the repository folder.

## Usage

```text
python main.py -f FILE [-m {sequential,random,adaptive}] [--stats]
```

| Option | What it does |
| --- | --- |
| `-f FILE`, `--file FILE` | JSON file with the deck. Required. |
| `-m MODE`, `--mode MODE` | `sequential` (default), `random` or `adaptive`. Case-insensitive: `-m Adaptive` also works. |
| `--stats` | Shows the detailed statistics table instead of the compact summary. |
| `-h`, `--help` | Shows the help, with one line per mode. |

### Examples

```bash
# Sequential mode (default): every card, in order
python main.py -f data/glossary.json
python main.py --mode sequential --file data/glossary.json

# Random mode: every card, in random order
python main.py -m random -f data/server_acronyms.json

# Adaptive mode: repeats the missed cards
python main.py -m adaptive -f data/python_basics.json

# Any mode with the detailed table at the end
python main.py -m adaptive -f data/python_basics.json --stats

# Help
python main.py --help
```

This is what a game looks like. In the terminal, "Correct!" is green and misses are red:

```text
$ python main.py -f data/server_acronyms.json

SLA
Your answer ('exit' to quit): service level agreement
Correct!

LB
Your answer ('exit' to quit): Load Balancing
Incorrect. The answer was: Load Balancer
```

- **Answers:** case and leading or trailing spaces are ignored. An empty answer counts as incorrect. Spaces inside the answer must match ("a  b" is not "a b"), and special case rules are not applied ("STRASSE" is not "Straße").
- **Quitting early:** type `exit`, or press Ctrl+C or Ctrl+D. The summary of what you answered is still shown. For that reason, a card whose answer is `exit` cannot be answered correctly.
- **Colors:** turned off when the output is not a terminal (for example, with `| cat` or when redirecting to a file) or when the `NO_COLOR` environment variable is set.

### Adaptive mode

1. The first round asks the whole deck in order.
2. A card you miss stays pending until you answer it correctly 2 times.
3. Each following round asks only the pending cards, the most missed first. Ties keep deck order.
4. The quiz ends when no cards are pending or after 3 rounds, counting the first one.

### Exit codes

| Code | When |
| --- | --- |
| 0 | The quiz finished, including when you quit with `exit`, Ctrl+C or Ctrl+D while answering. |
| 1 | The deck could not be loaded. `Error: <reason>` is printed to stderr, without a traceback. |
| 2 | Invalid arguments (for example, `-f` is missing or the mode does not exist). |
| 130 | Ctrl+C at any other moment, for example while a large deck is loading. `Cancelled.` is printed. |

## Statistics

At the end, the program always shows a one-line compact summary with the total number of questions, the accuracy percentage and the missed terms (the ones you got wrong at least once):

```text
$ python main.py -f data/glossary.json
...
Summary: 10 questions · 80.0% accuracy · Missed: DNS, TLS
```

With `--stats`, the summary is replaced by a detailed table that also shows the correct and incorrect answers:

```text
$ python main.py -f data/glossary.json --stats
...
┌───────────────────┬───────┐
│ Total questions   │ 10    │
│ Correct answers   │ 8     │
│ Incorrect answers │ 2     │
│ Accuracy          │ 80.0% │
├───────────────────┴───────┤
│ Missed: DNS, TLS          │
└───────────────────────────┘
```

If you missed none, it says `Missed: none`. A long list of missed terms wraps over several lines, so the table never gets wider than 78 columns.

**Why the summary is always shown and `--stats` only expands it.** The specification asks that every quiz end with the total, the accuracy percentage and the missed terms, and separately asks for a `--stats` flag without saying what it does. If the statistics appeared only with `--stats`, the basic command (`python main.py -m adaptive -f data/python_basics.json`) would not show what the specification requires. If they always appeared the same way, the flag would do nothing. So:

- the summary with the three required figures is always shown, regardless of the flag;
- `--stats` has a real job: the detailed view;
- it follows the CLI convention of short output by default and a flag for detail, like `-v`;
- both views come from the same `SessionStats` object, and `render_summary(stats, detailed)` only changes the format, so no calculation is duplicated.

## Deck format

A deck is a UTF-8 JSON file. Two layouts are accepted.

**A list of cards** (like `data/glossary.json`):

```json
[
  {"front": "API", "back": "Application Programming Interface"},
  {"front": "DNS", "back": "Domain Name System"}
]
```

**An object with a `cards` key** (like `data/python_basics.json` and `data/server_acronyms.json`):

```json
{
  "cards": [
    {"front": "SLA", "back": "Service Level Agreement"},
    {"front": "LB", "back": "Load Balancer"}
  ]
}
```

`front` is what is asked and `back` is the expected answer. Leading and trailing spaces are stripped from both, and accented letters are stored in their usual (NFC) form, so an answer typed with an accent matches. The program rejects the deck with a clear message, without a traceback, when:

- the file does not exist, cannot be read or is not valid UTF-8;
- the JSON is malformed (the message gives the line and column);
- the deck is empty (`[]` or `{"cards": []}`), or the root is neither a list nor an object with `cards`;
- a card is not an object, or is missing `front` or `back` (the message gives the card's index, starting at 0);
- `front` or `back` is not text, is empty or has only spaces;
- `front` or `back` contains control characters other than newline and tab. This way, a deck someone shares with you cannot send sequences to the terminal, such as clearing the screen or changing the window title;
- `front` or `back` contains Unicode bidirectional controls (such as U+202E), which would make the terminal show the text in a different order than it is stored;
- `back` contains an invisible character (such as a zero-width space or a soft hyphen) or a space other than the normal one (such as a no-break space). They look like nothing or like a plain space, so you would see the right answer and never be able to type it. The zero-width joiner used in emoji is allowed;
- the file is too large to fit in memory;
- `back` contains a line break (allowed in `front`): the answer is typed on a single line, so that card could never be answered correctly.

### Included decks

| File | Layout | Cards |
| --- | --- | --- |
| `data/glossary.json` | List | 10 general computing acronyms (API, DNS, TLS...) |
| `data/python_basics.json` | Object | 8 basic Python questions |
| `data/server_acronyms.json` | Object | 15 server infrastructure acronyms (SLA, K8s, CI/CD, IaC...) |

## Tests and coverage

```bash
# All tests
python -m pytest

# Coverage in the terminal and as HTML (generates htmlcov/index.html)
python -m pytest --cov=. --cov-report=term-missing --cov-report=html

# Branch coverage as well as line coverage
python -m pytest --cov=. --cov-branch --cov-report=term-missing
```

Coverage is configured in `.coveragerc`: it leaves out `tests/`, `.venv/` and the `if __name__ == "__main__":` block.

The latest result is saved in [`docs/coverage_report.txt`](docs/coverage_report.txt): 203 tests and 100% line and branch coverage.

## Code quality

```bash
python -m flake8 .
python -m mypy .
python -m bandit -r . -x ./.venv,./tests
python -m black --check .
python -m isort --check-only .
```

- **flake8, mypy and isort:** configured in `setup.cfg`. flake8 uses 88-character lines, like black. mypy requires type hints on every function. isort uses `profile = black`.
- **bandit:** its only warning, B311 (`random` is not suitable for cryptography), is silenced with `# nosec B311` on the `shuffle` line of `RandomMode`, with a comment explaining why it does not apply.

## Architecture

```text
                               main.py
               (argparse, wires the pieces, exit codes)
                  │                   │                     │
                  ▼                   ▼                     ▼
           data_loader.py       quiz_engine.py            ui.py
          load_flashcards()     (see below)          ConsoleUI, prompt_answer,
                  │                                    render_summary
                  ▼
        utils/file_handler.py           models.py: Flashcard(front, back),
          read_json_file()              immutable, shared by all


  Inside quiz_engine.py:

  ┌─ FACTORY ────────────────────┐     ┌─ STRATEGY ───────────────────────┐
  │ QuizModeFactory              │     │ QuizMode (ABC)                   │
  │   _modes = {                 │     │   next_card() -> Flashcard|None  │
  │     "sequential": ───────────┼────>│   record_result(card, correct)   │
  │     "random":     ───────────┼────>│     ├── SequentialMode           │
  │     "adaptive":   ───────────┼────>│     │     └── RandomMode         │
  │   }                          │     │     └── AdaptiveMode             │
  │   create(name, cards)        │     └──────────────────────────────────┘
  │   register(name, mode_cls)   │                   ▲
  └──────────────────────────────┘                   │ next_card(),
                                                     │ record_result()
  ┌─ OBSERVER ────────────────────────────────────────┼──────────────────┐
  │                                    QuizEngine.run()                  │
  │      answer_provider (prompt_answer, ui.py) ──> the user's answer    │
  │                                         │                            │
  │                     on_question / on_answer / on_finish              │
  │                                         ▼                            │
  │                       QuizObserver (ABC, observers.py)               │
  │                         ├── SessionStats (stats.py): counts          │
  │                         │   hits, accuracy and missed terms          │
  │                         └── ConsoleUI (ui.py): shows the question    │
  │                             and the correct/incorrect feedback       │
  └──────────────────────────────────────────────────────────────────────┘
```

- **Strategy:** each mode decides which card comes next. `QuizEngine` only knows the `QuizMode` interface, so modes can be swapped without touching the engine.
- **Factory:** `QuizModeFactory` turns the `-m` name into a mode by looking it up in a registry (`_modes`), without `if`/`elif`. `register` adds new modes.
- **Observer:** `QuizEngine` notifies each event to its observers. The statistics and the console do not know about each other, and `quiz_engine.py` and `stats.py` never print or read from the console: only `ui.py` and `main.py` do.

The signatures and design decisions are detailed in [`docs/architecture.md`](docs/architecture.md).

### Repository layout

```text
.
├── main.py                 # CLI: arguments, flow and exit codes
├── data_loader.py          # Validates the JSON and builds the cards (FlashcardLoadError)
├── models.py               # Flashcard
├── quiz_engine.py          # Modes (Strategy), QuizModeFactory (Factory) and QuizEngine
├── observers.py            # QuizObserver (Observer)
├── stats.py                # SessionStats
├── ui.py                   # Console: questions, colors and summary
├── utils/file_handler.py   # Reads a UTF-8 file and parses it as JSON
├── data/                   # Sample decks
├── tests/                  # pytest suite
├── docs/                   # Architecture, AI edit log and report template
├── ai_guidance/            # Prompting and code review guides
├── requirements.txt        # Development tools
├── setup.cfg               # flake8, mypy and isort configuration
├── .coveragerc             # Coverage configuration
└── pytest.ini              # pytest configuration
```

## Adding a new mode

A mode is a subclass of `QuizMode` registered in the factory with `QuizModeFactory.register`. The engine, the statistics and the console stay untouched.

1. Create a new file, for example `reverse_mode.py`, with the class and the `register` call:

   ```python
   """Quiz mode that asks the deck from the last card to the first."""

   from models import Flashcard
   from quiz_engine import QuizMode, QuizModeFactory


   class ReverseMode(QuizMode):
       """Asks every card exactly once, from the last one to the first."""

       description = "asks every card once, from last to first"

       def next_card(self) -> Flashcard | None:
           """Return the last card not asked yet, or None when none are left."""
           return self._cards.pop() if self._cards else None


   QuizModeFactory.register("reverse", ReverseMode)
   ```

   - `next_card()` is required: it returns the next card, or `None` when the quiz is over.
   - `record_result(card, correct)` is optional: the engine calls it after each answer, in case the mode needs to know whether you were right (like `AdaptiveMode`).
   - `self._cards` is a copy of the deck made by `QuizMode.__init__`, so the mode can modify it without touching the original list.
   - `description` is the line shown in `--help`.
   - If the constructor takes extra parameters, `QuizModeFactory.create(name, cards, **kwargs)` passes them along.

2. Import the file in `main.py`, among the project imports. `register` only runs when someone imports the file. Then run `python -m isort .`, which puts it where the tools expect it (before the `from ... import` lines):

   ```python
   import reverse_mode  # noqa: F401  (importing it registers the "reverse" mode)
   ```

3. Add `"reverse"` to the `BUILT_IN_MODES` list in `tests/test_quiz_modes.py`, in alphabetical order: `["adaptive", "random", "reverse", "sequential"]`. The test `test_factory_available_modes_lists_the_three_built_ins` checks that the registry has exactly the expected modes, and since the tests import `main.py`, the new mode is registered.

Done: `-m reverse` works and the mode shows up in `python main.py --help`, because the `-m` choices and the list of modes in the help are built from the registry.

```bash
python main.py -m reverse -f data/glossary.json
```

To test it, `QuizModeFactory.create("reverse", cards)` returns the mode, and you can step through it with `next_card()` just like in `tests/test_quiz_modes.py`.
