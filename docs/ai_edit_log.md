# AI Edit Log

**Instructions:** Use this document to track all your interactions with AI assistants during the project. This log will help you reflect on your AI collaboration process and demonstrate your learning journey.

## How to Use This Log

For each AI interaction, create a new entry with the following structure:

### Entry Template
```
## [Date] - [Brief Description]

**Context:** What were you trying to accomplish?
**AI Tool Used:** Claude/ChatGPT/Copilot/etc.
**Prompt/Request:** What exactly did you ask the AI?
**AI Response:** Summary of what the AI generated (don't copy entire code blocks)
**Changes Made:** What modifications did you make to the AI's suggestions?
**Reasoning:** Why did you make those changes?
**Outcome:** What was the final result?
**Lessons Learned:** What did you learn from this interaction?
```

---

## Your Log Entries

> These entries were written in Spanish during the project and translated to English on 2026-12-02, when the whole project moved to English. Prompts quoted below are marked "(translated from Spanish)". Until that date the app's own messages were in Spanish too; they are quoted here in translation, using the current English wording where one exists.

### 2026-12-01 - GitHub repository, virtual environment and dependencies

**Context:** Put the project under version control on GitHub from the start and set up a reproducible virtual environment with the dependencies in requirements.txt, without pushing generated files or credentials.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):** "We are going to prepare the repository and the environment of the Flashcard Quizzer project. The repository root is project/starter/. Work only inside that folder and do not write application code. The GitHub repository will be called Flashcard-Quizzer and will be public. gh is already authenticated: do not ask me for tokens or passwords, do not write them in any file or in the remote URL, and do not run gh auth login or change the authentication settings.

Do the following in order, showing me the command and its output at each step:

1. Pre-checks: that python3 --version is 3.10 or later, that python3 -m venv is available, that git is installed and that gh auth status shows an active session. If something fails, stop and explain how to fix it, without installing system packages on your own.
2. .gitignore: review the current one and add only what is missing from this list, without deleting anything: .venv/, .env, .env.*, .claude/settings.local.json, .mypy_cache/ and coverage.xml. Show me the diff.
3. Virtual environment: create .venv with python3 -m venv .venv, upgrade pip inside the venv and run pip install -r requirements.txt with the venv's pip (.venv/bin/pip), never the global pip or sudo. Do not modify requirements.txt. If a package fails, show me the full error and propose a fix before applying it.
4. Environment check: run .venv/bin/python -m pytest --version, .venv/bin/flake8 --version, .venv/bin/mypy --version and .venv/bin/bandit --version. Then run .venv/bin/pip check to detect dependency conflicts.
5. README: add to the installation section of README.md the commands to recreate the environment (clone, create the venv, activate it and install the requirements), without touching the rest of the README.
6. Git: git init -b main (if it is not a repository yet), git status, and then list exactly the files that will be committed. Confirm that .venv/, \_\_pycache\_\_/ and .env files do not appear, and check that none of them contains credentials (for example, by reviewing .claude/mcp.json).
7. Before creating the GitHub repository, committing and pushing, wait for my explicit confirmation. Show me first the exact gh command you will use.
8. With my OK: first commit with the message `chore: estructura inicial del starter y configuración del entorno` (kept as written: it is the real commit message, in Spanish), and then gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push. At the end show me git remote -v, git log --oneline and the repository URL (gh repo view --json url -q .url)."

**AI Response:** Before the push, the AI stopped and asked for confirmation with this summary:

- Pre-checks: all passed. Python 3.10.12, venv available, git 2.34.1 and gh with an active session as Ariel-Sobocki.
- .gitignore: the six entries were missing and it appended them without deleting anything (it showed the diff). .claude/settings.local.json is covered, although that file does not exist yet.
- Virtual environment: it created .venv, upgraded pip from 22.0.2 to 26.3, and every requirement installed without errors with .venv/bin/pip. It did not touch requirements.txt.
- Environment check: pytest 9.2.0, flake8 7.4.1, mypy 2.4.1 and bandit 1.9.4 respond. `.venv/bin/pip check` says "No broken requirements found."
- README: in "Getting started", step 1, it added a block to recreate the environment (`git clone https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git`, creating and activating .venv, installing the requirements). The rest of the README stayed the same.
- Git: it initialized the repository with git init -b main inside project/starter/ and listed the 20 files to commit. .venv/, \_\_pycache\_\_/ and .env files do not appear. It reviewed .claude/mcp.json (only commands and PYTHONPATH/PATH) and searched every file for token and key patterns: the two matches are descriptive text, not secrets.
- It pointed out a difference with the project configuration: .claude/CLAUDE.md says to install directly, without a venv, in the provided Udacity workspace. It used .venv because I asked for it and because this runs in my WSL, not in that workspace.
- It showed the exact commands it was going to run (git add -A, git commit, gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push, and the final checks) and warned that the commit would fail if git config user.name/user.email were not set.

With my confirmation: commit `7e7fbaf` with 20 files and `gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push`. The remote is `https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git`.

**Changes Made:** None: I reviewed the .gitignore diff, the list of files to commit and the gh command, and gave the OK.

**Reasoning:**

- Section 3 (security): the remote URL contains no token, because authentication goes through `gh auth git-credential`. No committed file has credentials (it reviewed .claude/mcp.json and searched for token patterns). .env, .env.\*, .venv/ and .claude/settings.local.json are in the .gitignore, without deleting the original entries.
- Section 6 (dependencies): it installed with the venv's pip (`which pip` → `.venv/bin/pip`), did not modify requirements.txt and `pip check` reported no conflicts.
- Left for the global review of step 8 (section 6, "Are dependencies appropriate and necessary?"): requirements.txt includes requests, click, pydantic and sphinx, which this project does not use.

**Outcome:** Public repository at <https://github.com/Ariel-Sobocki/Flashcard-Quizzer> with the initial commit `7e7fbaf`. .venv/ and \_\_pycache\_\_/ do not appear on GitHub. The venv works with Python 3.10.12, pytest 9.2.0, flake8 7.4.1, mypy 2.4.1 and bandit 1.9.4.

**Lessons Learned:**

- Asking in the prompt for explicit confirmation before the irreversible actions (creating the repository and pushing) worked: the AI stopped, showed the exact commands and waited for the OK.
- Asking for the diff and the list of files before the commit lets me check security before publishing.
- The AI noticed that .claude/CLAUDE.md says to install without a venv. That file should be updated, or kept in mind in the next tasks.

---

### 2026-12-01 - Architecture plan and data model

**Context:** Agree on the module structure and the public signatures before writing code, to use them as the basis for the tests (TDD).

**AI Tool Used:** Claude Code

**Prompt/Request:**

Prompt 1.2, tool configuration (translated from Spanish):

> "In this repo (the Flashcard Quizzer starter) create the configuration of the quality tools, with no application code yet:
>
> - setup.cfg with a [flake8] section (max-line-length = 88, compatible with black, and exclude for .venv, htmlcov and \_\_pycache\_\_).
> - .coveragerc that measures the project's code and omits .venv/\*, tests/\* and .claude/\*.
> - A [mypy] section in setup.cfg with disallow_untyped_defs = True.
> - pytest.ini with testpaths = tests.
>
> Check that .gitignore includes .venv/, htmlcov/ and .coverage. Explain in one line what each option is for."

Prompt 1.3, architecture plan and model (translated from Spanish):

> "I am building a Python 3.10+ CLI called Flashcard Quizzer, starting from the starter in this repo (main.py, data/, utils/, tests/). Requirements:
>
> - Load cards from JSON, as a list or as {"cards": [...]}.
> - Three quiz modes (sequential, random, adaptive), implemented with the Strategy pattern.
> - A Factory that picks the mode from the -m flag.
> - An Observer to decouple the engine from the UI and the statistics.
> - Colored feedback and a statistics table at the end.
>
> Decisions already made:
>
> | Topic | Decision |
> | --- | --- |
> | Python version | 3.10 or later (to write str \| Path and X \| None) |
> | Answer comparison | Case-insensitive, with strip() on both sides |
> | Adaptive | First goes through every card; missed ones go back to the queue, most missed first; stops when nothing is pending or at max_rounds=3 |
> | "Missed terms" | Every front missed at least once, without duplicates and in order of appearance |
> | --stats flag | A compact summary with the three figures the assignment requires is always shown: total questions, % accuracy and missed terms. With --stats the full table is shown instead, which adds correct and incorrect answers, in an aligned tabular format |
> | Quitting | exit, Ctrl+C or Ctrl+D stop the quiz and still show the statistics of what was answered |
> | Colors | ANSI codes with no dependencies, turned off if there is no TTY or if NO_COLOR exists |
>
> Do not write the code of the modules yet. First propose:
>
> 1. The list of modules with the responsibility of each one: main.py, data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py and models.py.
> 2. The public signatures of the main classes and functions, with type hints.
> 3. A dependency diagram in text.
>
> Rule: quiz_engine.py and stats.py must not import ui.py or use print/input. Then generate only models.py: a @dataclass(frozen=True) Flashcard with front: str and back: str, with its docstring."

**AI Response:**

- **Prompt 1.2:** it created setup.cfg, .coveragerc and pytest.ini, and explained each option. On its own, and saying so, it added `extend-ignore = E203, E701, E704` to flake8 (to be really compatible with black), `python_version = 3.10` and an `exclude` for .venv and htmlcov to mypy, and `show_missing = True` to the coverage report. The .gitignore already had .venv/, htmlcov/ and .coverage, so it did not touch it. flake8, mypy and black passed, and the coverage report showed only main.py and utils/\_\_init\_\_.py, so the exclusions work (pytest exits with code 5 because there are no tests yet).
- **Prompt 1.3:** it proposed the modules, the signatures and the diagram, and generated models.py as asked. **But it also wrote every module** (data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py) and rewrote main.py, although the prompt said "Do not write the code of the modules yet". That code changed some signatures of its own proposal without asking for approval (for example, `incorrect` as a property, an added `show_welcome`, a `RuntimeError` in `AdaptiveStrategy.record`, `-f` with `type=Path`). Its names also did not match the guide's A prompts (`load_deck`, `StrategyFactory`, `StatsCollector` instead of `load_flashcards`, `QuizModeFactory`, `SessionStats`).

**Changes Made:**

- I pointed out that the prompt asked only for the proposal and models.py. It acknowledged the mistake ("I read 'let's complete the task' as permission to implement everything. It wasn't") and proposed to revert without touching anything until my OK.
- With my OK, it deleted the five modules, restored main.py with `git checkout -- main.py` and cleaned the \_\_pycache\_\_ caches. Only models.py, setup.cfg, .coveragerc and pytest.ini remained.
- I chose the guide's signatures (those of the A prompts of steps 2 to 6) instead of the AI's and saved them in docs/architecture.md, with three open points to resolve in steps 2, 3 and 5.

**Reasoning:**

- TDD: if the production code already exists, the RED-phase tests do not fail for the expected reason and the RED → GREEN cycle loses its meaning. That is why I reverted the code instead of adapting it.
- The guide's signatures are already in every A prompt and in the mandatory test names. Adopting the AI's would have meant rewriting those prompts.
- Design review: there are no circular dependencies at run time, it did not propose extra modules (they are the 7 requested) and it respected almost the whole decision table.
- The AI found a problem in the table: if a correctly answered card leaves the queue, every pending card in a round has the same number of misses, so "most missed first" never changes the order. I recorded it as an open point for step 3, because that step's A prompt asks to test exactly that priority.

**Outcome:** Tool configuration ready (setup.cfg, .coveragerc and pytest.ini), models.py with `Flashcard`, and docs/architecture.md with the approved signatures, the dependency diagram and the open points. No production code was written ahead of time: the TDD of step 2 starts clean.

**Lessons Learned:**

- "Do not write code yet" was not enough: the AI took it as a suggestion. For design-only tasks it is better to say explicitly which files it may create and to ask it to stop after the proposal.
- Checking `git status` after each prompt shows right away whether the AI touched more files than requested.
- Fixing the signatures before writing code keeps the AI from inventing its own interface. They have to be pasted into every prompt.
- An AI review can find contradictions in my own design decisions (the adaptive priority). It is worth reading those comments even when the answer has other problems.

---

### 2026-12-01 - Data layer and validation (TDD + review)

**Context:** Load decks as a list (`glossary.json`) or as an object `{"cards": [...]}` (`python_basics.json`), and make any problem with the file end in a clear message, never in a traceback.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED):** "We are going to work with TDD. RED phase: write only the tests, do not write production code yet." With the interface in docs/architecture.md (`read_json_file(path: str | Path) -> Any`, `load_flashcards(path: str | Path) -> list[Flashcard]` and `FlashcardLoadError(Exception)`), create tests/test_flashcard_loader.py with the three mandatory tests (`test_load_valid_flashcards_array`, `test_load_invalid_json`, `test_load_missing_required_field`) plus: object format, missing file, empty deck, `back` that is not a string, empty `front`, invalid root, `{"cards": "x"}`, object without `cards`, `strip()`, a message with the line of the JSON error, a message with the card index, and that `json.JSONDecodeError` does not leak. Use `tmp_path`, `parametrize` and a smoke test with the real decks, and show that they all fail for the expected reason.
- **Prompt B (GREEN + REFACTOR):** implement utils/file_handler.py and data_loader.py with the minimum code to make the tests pass, without modifying tests/. Constraints: `with open(..., encoding='utf-8')` and `json.load` (no `eval`, `pickle` or `yaml.load`), specific exceptions chained with `raise FlashcardLoadError(...) from err`, no `except:` or `except Exception`, no `print`, type hints, docstrings with `Raises:` and PEP 8. Then propose readability improvements (for example, `_validate_card(raw, index)`).
- **Prompt C (REVIEW):** review data_loader.py and utils/file_handler.py with the checklist, sections 1 (input and output), 3 (security) and 5 (exception handling), focusing on safe deserialization, path traversal, error messages, closing the file with `with`, and the case of a 500 MB JSON. Without modifying files.
- **Prompt D (FIX):** "Apply only findings #1, #2, #3, #5 and #7 […]. I reject #4 […] and #6 […]. For every finding that is a bug or an edge case, first add a test that reproduces it and show me that it fails, then fix it. Do not modify the existing tests." (the full prompt, with the description of each finding, is in the conversation).

**AI Response:**

- **RED:** it wrote only tests/test_flashcard_loader.py, with 13 test functions that give 28 cases with `parametrize`: the three mandatory ones, 15 invalid cases (empty deck, `back` 123 or null, `front` empty or blank, missing field, card that is not an object, root that is a number, string or null, `{"cards": "x"}`, object without `cards`), `strip()`, messages with the line and the index, `read_json_file` with UTF-8 (`Ñandú`) and the smoke test of the two decks in data/ (10 and 8 cards).
  - It failed for the expected reason, but as **a single collection error**: `ModuleNotFoundError: No module named 'data_loader'`. Since the import is at the top of the file, pytest stops before running the tests. The AI explained it and offered to create a minimal `data_loader.py` raising `NotImplementedError` to see each case fail separately, noting that this would already be production code.
  - It flagged its own decisions for review: the card index starts at 0 (the third card is index 2), because architecture.md did not define it; it did not test the errors of `read_json_file`, because they depended on open point 1; and it added `__cause__` checks for the invalid JSON and the missing file, because architecture.md asks to chain with `from err`.
- **GREEN:** `read_json_file` opens with `with open(path, encoding="utf-8")` and `json.load`, and catches nothing: the standard exceptions propagate and are listed under `Raises:`. That resolved open point 1 of architecture.md: `file_handler` does not import `FlashcardLoadError` and there is no circular import. `load_flashcards` catches `FileNotFoundError`, `IsADirectoryError`, `PermissionError`, `UnicodeDecodeError` and `json.JSONDecodeError` separately, and re-raises each one with `raise FlashcardLoadError(...) from err`. The 28 tests passed on the first run, without modifying tests/.
- **REFACTOR:** it split `load_flashcards` into `_read_deck_json` (translates I/O and JSON errors), `_extract_card_list` (accepts both formats and rejects the empty deck) and `_validate_card(raw, index, source)`, with one parameter more than the example so that messages keep naming the file. It also added the `REQUIRED_FIELDS` constant. To check that the behaviour did not change, before refactoring it saved the message and the `__cause__` type of 21 inputs (including the directory and the non-UTF-8 file, which the tests did not cover), and after the refactor the diff was identical. black, isort, flake8, mypy and bandit passed, and the 28 tests stayed green.
  - It reported 94% coverage, with the directory, permission-denied and non-UTF-8 lines uncovered. Since it could not touch tests/, it suggested the three missing tests (with `skipif` for root), the same ones that later became finding #7.
- **Manual review (part 1):** it validates every card (with the third card missing `back`, the error says "index 2"); there is no `print` or `except Exception`; the imports are from the standard library. Manual tests with a missing file, a directory, truncated JSON, a binary file, `../../etc/passwd` and `/etc/passwd` ended in `FlashcardLoadError` with clear messages, without showing the file's content. But odd inputs produced tracebacks.
- **REVIEW (prompt C):** 7 findings and the verdict "needs changes":
  - #1 (high): a JSON with 100,000 nesting levels raises an uncaught `RecursionError`.
  - #2 (medium): a 5000-digit number raises an uncaught `ValueError`.
  - #3 (medium): other `OSError`s (file name too long, symlink loops) are not caught.
  - #4 (low): with a FIFO the program hangs.
  - #5 (low): a 500 MB JSON would need ~6 GB of memory (measured: a ~45 MB deck peaked at 560 MB).
  - #6 (low): a file with a BOM is rejected.
  - #7 (low): there are no tests for a directory, missing permission and a binary file (94% coverage).
- **FIX (prompt D):** it added tests/test_flashcard_loader_edge_cases.py with 7 tests. The 4 for #1, #2 and #3 failed first with `RecursionError`, `ValueError` and `OSError` (Errno 36 and 40); the 3 for #7 passed, because that code already worked. Then it added to `_read_deck_json` the `except` clauses for `ValueError` (after `JSONDecodeError`), `RecursionError` and `OSError` (after the specific subclasses), and documented the memory limit in the docstrings.

**Changes Made:**

- I applied findings #1, #2 and #3 (each with a test that reproduces it before the fix), #5 only as documentation, and #7 (new tests).
- I rejected #4 and #6.
- I did not modify tests/test_flashcard_loader.py: the new tests go in a separate file.

**Reasoning:**

- #1, #2 and #3, section 5 (exception handling): the goal of the step is "never a traceback", and those three exceptions reached the user. Also section 3 (leaked stack traces): a traceback exposes internal details.
- #5, sections 3 and 4 (memory): a flashcard deck is small, so documenting the limit is enough, with no need for streaming code or a size limit.
- #7, section 1 (testing with boundary conditions): those three branches of the code had no test.
- Rejecting #4, section 3 (path validation): the path is typed by the same user who runs the program, there is no privilege boundary to protect, and a FIFO or a device is not a realistic input for a deck.
- Rejecting #6, section 1 (input and output): the expected format is UTF-8 JSON, and the current error already explains the problem ("Unexpected UTF-8 BOM"). I prefer a strict, clear format.
- Security, no findings: `json.load` is safe deserialization; the messages show only the path the user typed and the syntax error; the file is closed with `with`.

**Outcome:** 35 of 35 tests green (`python -m pytest`), flake8 and mypy without errors, bandit without findings. 100% coverage in data_loader.py and utils/file_handler.py (94% before).

**Lessons Learned:**

- The prompt A tests covered the typical errors well, but not the odd ones: extreme nesting, huge numbers and uncommon `OSError`s only showed up when testing by hand with malicious inputs. Manual review is still needed even when the tests are green.
- The order of the `except` clauses matters: `JSONDecodeError` is a subclass of `ValueError`, and `FileNotFoundError` of `OSError`. If the generic ones come first, the specific messages are never shown.
- Asking for "first the failing test, then the fix" leaves proof that the bug existed and that it was fixed.
- In the RED phase, if the module does not exist yet, the import fails while collecting the tests and pytest shows a single error instead of one failure per test. It is the expected reason, but it does not prove that each test is well written. The alternative is a minimal skeleton that raises `NotImplementedError`.
- For a REFACTOR, comparing the output of many inputs before and after the change (including cases without tests) gives more confidence than looking only at green tests.
- The AI flagged on its own the decisions it made that were not specified (for example, the 0-based index). They should be read and confirmed, and moved into architecture.md so they are not lost.
- Measure instead of assuming: testing memory use with a real file gave a concrete number (~12 times the file size) to document the limit.
- The guide asks to run prompt C in a new session; this time I ran it in the same session as prompt D.

---

### 2026-12-01 - Quiz modes with the Strategy pattern (TDD + review)

**Context:** Implement in quiz_engine.py the ABC `QuizMode` and the modes `SequentialMode`, `RandomMode` and `AdaptiveMode`, so the engine can switch modes without knowing which one it is using. First, open point 2 of architecture.md had to be resolved: with simple rounds, "most missed first" never changed the order.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED):** "We are going to work with TDD. RED phase: write only the tests, do not write production code yet." With the interface in architecture.md, create tests/test_quiz_modes.py with `test_adaptive_mode_behavior` (a missed card comes back after the first pass) plus: `QuizMode` cannot be instantiated; Sequential keeps the order from 1 to N and then returns `None`; Random with `random.Random(42)` is deterministic, delivers every card once and does not mutate the original list; Adaptive with every answer correct repeats nothing; if the user always fails, Adaptive respects `max_rounds`; the most missed card appears before one missed only once; an empty list raises `ValueError` in all three modes (with `parametrize`). Simulate the answers with `record_result` inside a loop over `next_card`.
- **Prompt B (GREEN + REFACTOR):** implement the minimum code without modifying tests/. Constraints: `QuizMode` ABC with `@abstractmethod next_card` and a `record_result` that does nothing by default; `RandomMode` shuffles a copy with the injected rng, never the global `random` module; `AdaptiveMode` without infinite loops and with a prior explanation of the algorithm and its complexity in 3 or 4 lines; no `print` or `input`; type hints, docstrings and PEP 8. Then propose and apply readability improvements.
- **Extra cycle (RED + GREEN):** I answered "si implemente los 2" ("yes, implement both") so that it would add tests for the two cases the AI had flagged as uncovered (`max_rounds <= 0` and repeated cards in the deck), and then "si" ("yes") to the GREEN phase. I also asked it to move the algorithm into architecture.md and the log.
- **Prompt C (REVIEW, in a new session):** review quiz_engine.py with the checklist, sections 1 (logic and algorithm), 4 (algorithm efficiency) and 7 (testability and dependency injection), focusing on infinite loops, the complexity of the Adaptive queue (`list.pop(0)` or `sorted` on every call), state shared between instances (lists as default arguments) and that the `rng` is injectable. Without modifying files.
- **Prompt D (FIX):** "Apply only findings #1, #4. I reject #2 because it is overcomplication (checklist: 'Common AI Code Issues', point 1): the only caller of record_result is the engine, always with the card next_card returned. I reject #3 because the complexity is already acceptable (section 4: O(N) per round, with small N and max_rounds). I reject #5 because it is style and random.Random is always truthy (section 2, no impact). For every finding that is a bug or an edge case, first add a test that reproduces it and show me that it fails, then fix it. Do not modify the existing tests. At the end run python -m pytest, flake8 quiz_engine.py and mypy quiz_engine.py, and show me the output."

**AI Response:**

- **Before writing the tests**, the AI noticed that open point 2 made the priority impossible to test and offered me two algorithms. I chose "pending until 2 hits": round 1 goes through the whole deck; a missed card stays pending until it is answered correctly twice; each later round sorts the pending cards by accumulated misses (ties in deck order); it stops when nothing is pending or at `max_rounds`, counting round 1.
- **RED:** it wrote only tests/test_quiz_modes.py, with 10 test functions that give 15 cases with `parametrize`. A `run_quiz` helper runs the `next_card` → `record_result` loop, with a cap of 200 steps so that an infinite loop fails instead of hanging; `scripted` defines the answer for each card according to how many times it has been asked. The priority test pins the exact sequence `[q1, q2, q3, q1, q2, q2, q1]`, where q2 (2 misses) comes before q1 although q1 is first in the deck. The `max_rounds` test checks with 1, 2, 3 and 5 that each card appears exactly `max_rounds` times. It failed as **a single collection error**, `ModuleNotFoundError: No module named 'quiz_engine'`, as in step 2.
- **GREEN:** it explained the algorithm before the code, with O(max_rounds · N log N) time and O(N) memory; there is no infinite loop because the round counter has a cap. It implemented the four classes and the 15 tests passed.
- **REFACTOR:** `RandomMode` now inherits from `SequentialMode` (a sequential pass over a shuffled copy) and the repeated code disappeared; Adaptive's `next_card` became two lines, with `_start_next_round()` and `_is_pending()`; `Counter` instead of `dict.get(c, 0)`; the constant `HITS_TO_CLEAR = 2`; docstrings with `Args:` and `Raises:`. The whole suite stayed green (50 tests). It did not run flake8 or mypy because it did not find them: it used the system `python3` instead of the venv.
- **Uncovered cases:** the AI pointed out on its own two cases without a test: `max_rounds <= 0` (it did only the first pass) and repeated cards in the deck (they shared the counters and appeared twice in the same retry round).
- **Extra cycle:** it added 3 test cases that failed for the expected reason (`DID NOT RAISE ValueError` and a sequence with one card too many). Then it added a `ValueError` for `max_rounds < 1` in the constructor, and in `_start_next_round()` used `dict.fromkeys(self._cards)` so as not to repeat cards in the retry rounds. 53 tests green. It updated architecture.md (section "AdaptiveMode behaviour" and open point 2 resolved) and wrote a first version of this entry.
- **Manual review (part 1):**
  - With 3 cards, always failing the second one and `max_rounds=3`: round 1 → Q1 ✓, Q2 ✗, Q3 ✓; round 2 → Q2 ✗; round 3 → Q2 ✗; then `None`. It **ends** after 5 questions, and Q2 appears **3 times** (once per round). I confirmed it by running the mode.
  - The explanation of the algorithm matches the code and architecture.md: the stable `sort` runs once per round, not on every call, and `next_card` uses `deque.popleft()` (O(1)), not `list.pop(0)`.
  - `RandomMode` does **not** call `random.shuffle` on the original list: it shuffles `self._cards`, the copy made by `QuizMode.__init__`, with the injected `rng`. The state of the global `random` does not change.
- **REVIEW (prompt C):** no infinite loops, no mutable default arguments or state shared between instances, and the `rng` is injectable. 5 findings and the verdict "needs changes" (minor):
  - #1 (low, section 1): after returning `None`, a late `record_result(q1, False)` made the next `next_card` return q1: the quiz "came back to life".
  - #2 (low, section 1): `record_result` accepts cards that are not in the deck, counts them and never asks them.
  - #3 (low, section 4): `dict.fromkeys(self._cards)` is recomputed every round.
  - #4 (medium, section 7): there are no tests of `RandomMode` without `rng` (that it does not use the global `random`) nor of `AdaptiveMode` not mutating the list.
  - #5 (nit, section 2): `rng or random.Random()` instead of `rng if rng is not None else ...`.
  - Not applicable: section 3 (no I/O or user input), the I/O and memory parts of section 4, section 6 (new code) and the concurrency red flag.
- **FIX (prompt D):** it added 3 tests at the end of tests/test_quiz_modes.py, without touching the existing ones. `test_adaptive_mode_stays_finished_after_returning_none` (#1) failed first with `assert Flashcard(front='Q1', back='A1') is None`. The two for #4 (`test_random_mode_without_rng_asks_every_card_once`, which replaces `random.shuffle` with a function that fails and compares `random.getstate()`, and `test_adaptive_mode_does_not_mutate_original_list`) passed from the start, because that code already worked. Then it added a `_finished` flag to `AdaptiveMode`: the first time `next_card` returns `None` it sets it, and from then on it always returns `None`.

**Changes Made:**

- I chose the Adaptive algorithm from the two options the AI proposed.
- I agreed to add tests for the two cases the AI found uncovered, with the rules it proposed: `ValueError` if `max_rounds < 1`, and a repeated card is asked every time in the first pass but only once per retry round.
- I applied findings #1 (with a test that reproduces it before the fix) and #4 (new tests).
- I rejected #2, #3 and #5.

**Reasoning:**

- **Strategy:** the three modes are different algorithms for the same task (picking the next card), with the same `next_card` / `record_result` interface. The engine only knows `QuizMode`, so a new mode (for example, "Spaced Repetition") can be added without touching the engine. An empty default `record_result` keeps Sequential and Random from implementing something they do not use.
- "Pending until 2 hits" gives the priority a real effect (a card can still be pending with fewer misses than another) and also makes sense for studying: one correct answer after a miss can be luck.
- Counting round 1 inside `max_rounds` makes the limit easy to explain: if the user always fails, each card appears exactly `max_rounds` times.
- `max_rounds < 1` has no reasonable meaning, so rejecting it is better than silently doing the same as `max_rounds=1`.
- `Flashcard` is immutable and compared by value, so two equal cards are the same key in the counters; asking them twice in a retry round adds nothing.
- #1, section 1 (logic and algorithm): `None` means "the quiz is over", and that has to stay true even if a late call arrives.
- #4, section 7 (testability): the branch without `rng` and Adaptive's non-mutation had no test.
- Rejecting #2, "Common AI Code Issues", point 1 (overcomplication): the only caller of `record_result` is the engine, always with the card `next_card` returned.
- Rejecting #3, section 4 (algorithm efficiency): the complexity is already acceptable, O(N) per round with small N and `max_rounds`.
- Rejecting #5, section 2 (style): a `random.Random` is always truthy, so the change has no impact.

**Outcome:** 56 of 56 tests green (`python -m pytest`), 21 of them in tests/test_quiz_modes.py. `flake8 quiz_engine.py` without warnings and `mypy quiz_engine.py`: "Success: no issues found in 1 source file". Everything run with the venv's Python (`.venv/bin/python -m ...`).

**Lessons Learned:**

- An open point in the architecture blocks TDD: without a precise rule you cannot write a test that fails or passes unambiguously. Resolving it before the tests avoided writing a test that no reasonable algorithm could pass.
- A test with the exact sequence (`[q1, q2, q3, q1, q2, q2, q1]`) documents the algorithm better than several `assert x in list`, and picking a case where the priority contradicts the deck order proves that the order comes from the misses and not from chance.
- A step cap in the test helper turns a possible infinite loop into a clear failure.
- Asking the AI to name the cases the tests do not cover found two doubtful behaviours that passed every test.
- The tests check normal use (`next_card` → `record_result` in order), but finding #1 appeared with a call out of that order. It is worth testing what happens when the interface is used "wrong".
- Not every review finding deserves a change: I rejected three with a reason from the checklist, and that is recorded too.
- The step 3 sessions used the system `python3` and concluded that flake8 and mypy "were not installed", when they were in the venv. The tools must be run with `.venv/bin/python -m` (or with the venv activated) in every prompt.
- This time prompt C was run in a session different from the one that wrote the code, as the guide asks.

---

### 2026-12-01 - Factory to pick the mode (TDD + review)

**Context:** Turn the text of the `-m` flag into the right `QuizMode` without an `if/elif` chain, and be able to add new modes (for example, "Spaced Repetition") without modifying the factory.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED):** "We are going to work with TDD. RED phase: write only the tests, do not write production code yet." Class `QuizModeFactory` in quiz_engine.py with `create(name, cards, **kwargs) -> QuizMode`, `available_modes() -> list[str]` and `register(name, mode_cls) -> None`. Add to tests/test_quiz_modes.py the mandatory test `test_quiz_mode_factory` (with `parametrize` over the three names, checking with `isinstance` and with `type(...) is`) plus: invalid name → `ValueError` with the list of valid modes; case- and space-insensitive (`' Adaptive '`); `available_modes()` returns the three; `register` allows creating a test mode; `register` with a class that does not inherit from `QuizMode` → `TypeError`; the `kwargs` reach the constructor. With a fixture that restores the registry after every test that calls `register`.
- **Prompt B (GREEN + REFACTOR):** implement `QuizModeFactory` with the minimum code, without modifying tests/. Constraints: a `_modes: dict[str, type[QuizMode]]` registry, no `if/elif` to pick the class, class or static methods, type hints and docstrings. Then propose improvements without changing the behaviour.
- **Prompt C (REVIEW):** review with the checklist, sections 8 (extensibility and appropriate use of patterns) and 2 (readability), focusing on over-engineering, "pattern soup" (the anti-pattern in patrones_de_diseno.md), global mutable state in the registry and names consistent with the rest of the project.
- **Prompt D (FIX):** "Apply only findings #1, #2. I reject #3 because replacing a registered mode can be intentional (for example, to try another version of random), and forbidding it adds a rule nobody asked for (checklist: 'Common AI Code Issues', point 1, overcomplication). I reject #4 because an abstract class registered by mistake fails anyway on the first create, with a clear message (section 8: no more code is needed for a case that does not happen in the app). For every finding that is a bug or an edge case, first add a test that reproduces it and show me that it fails, then fix it. Do not modify the existing tests. At the end run python -m pytest, flake8 quiz_engine.py and mypy quiz_engine.py, and show me the output."

**AI Response:**

- **RED:** it added 8 test functions that give 13 cases with `parametrize`. Besides the mandatory one: invalid name (`"turbo"` and `""`) with the three modes in the message; `" Adaptive "` and `"SEQUENTIAL"`; `available_modes()` compared regardless of order; `register` with `LastFirstMode`, a test mode that goes through the deck backwards; `TypeError` with `dict` and `str`; `max_rounds=1` reaches Adaptive and `rng=random.Random(42)` reaches Random. The `restore_registry` fixture uses `monkeypatch` to give each test a copy of `_modes` and put the original back at the end.
  - So that the 21 earlier tests kept running, the AI did not add `QuizModeFactory` to the `import` at the top of the file: the new tests get it as `quiz_engine.QuizModeFactory` from a fixture. So, instead of a single collection error (as in steps 2 and 3), each new test failed separately: 13 cases with `AttributeError: module 'quiz_engine' has no attribute 'QuizModeFactory'` and 21 green.
  - It flagged three of its own decisions for review: the access through a fixture, not fixing the order of `available_modes()`, and not testing whether `register` normalizes the name.
- **GREEN:** `_modes` as a `ClassVar` with the three modes; `create` normalizes with `strip().lower()` and looks up the dictionary, and the `KeyError` becomes a `ValueError` listing the valid modes (`from None`); `available_modes()` returns a copy of the keys; `register` validates with `issubclass` and raises `TypeError`. No `if/elif` picks the class. The 69 tests passed on the first run, without modifying tests/.
- **REFACTOR:** it only updated the module docstring to mention Factory. It proposed no other changes because the code was already short. It pointed out two behaviours without a test: `register` did not normalize the name and silently replaced an existing mode.
- **Manual review (part 1):**
  - It is the simplest solution: a class with a dictionary and three class methods, without metaclasses, registration decorators, singletons or `__new__` (checked with grep). It is almost the same as the `ExporterFactory` in patrones_de_diseno.md, plus `register` and the normalization. There is no "pattern soup": the factory only creates and the modes only pick cards.
  - A mode can be added without touching the factory: I registered a `Reverse` mode at run time, it appeared in `available_modes()` and `create("REVERSE", ...)` built it.
- **REVIEW (prompt C):** 4 findings and the verdict "needs changes" (minor):
  - #1 (medium, section 2): the error messages were in English (`Unknown quiz mode 'turbo'...`) and data_loader.py's in Spanish; the `-m` one reaches the user.
  - #2 (medium, section 8): `register(" Spaced ", ...)` stored the name with spaces, so `create("spaced")` could not find it.
  - #3 (low, section 8): `register("random", OtherClass)` replaces `RandomMode` without warning.
  - #4 (low, section 8): `register` accepts the abstract class `QuizMode`, which only fails in `create`.
  - Global mutable state: `_modes` is a class dictionary that `register` modifies for the whole process. For a single-threaded CLI that is acceptable and it is what allows extending without touching the factory; the tests are protected by the fixture and `available_modes()` returns a copy. It did not mark it as a finding.
  - Risk for step 6: if the CLI always passes `max_rounds` to `create`, `sequential` and `random` fail with `TypeError: unexpected keyword argument 'max_rounds'`.
- **FIX (prompt D):** it added 3 tests at the end of the file, which failed first: the two about messages in Spanish (`Regex pattern did not match`) and the one with `register(" Last_First ", ...)` (`ValueError: Unknown quiz mode 'last_first'`). Then it translated the two messages into Spanish (the project's language at the time) and added `_normalize`, used by both `create` and `register`. flake8 flagged an 89-character line and it split it in two.

**Changes Made:**

- I applied findings #1 and #2, each with a test that reproduces it before the fix.
- I rejected #3 and #4. The `register` docstring documents that an existing name is replaced.
- I noted for step 6 that the CLI must pass `max_rounds` only to the adaptive mode.

**Reasoning:**

- **Factory:** it creates the object from the user's input (the `-m` flag) and keeps that logic in one place. The CLI does not need to know the mode classes, and with a registry instead of `if/elif` a new mode is added with `register`, without modifying the factory (open/closed principle). Factory and Strategy live in separate classes, so there is no "pattern soup".
- #1, section 2 (names and conventions consistent with the project): the messages the user sees must be in the same language across the whole app.
- #2, section 8 (extensibility): `create` and `register` must apply the same rule to the name; otherwise a registered mode can become unreachable.
- Rejecting #3, "Common AI Code Issues", point 1 (overcomplication): replacing a mode can be intentional, and forbidding it adds a rule nobody asked for.
- Rejecting #4, section 8: an abstract class registered by mistake fails anyway on the first `create`, with a clear message; no more code is needed for a case that does not happen in the app.

**Outcome:** 72 of 72 tests green (`python -m pytest`), 37 of them in tests/test_quiz_modes.py. `flake8 quiz_engine.py` without warnings and `mypy quiz_engine.py`: "Success: no issues found in 1 source file". Everything run with the venv's Python.

**Lessons Learned:**

- Getting the new class from a fixture, and not from the `import` at the top, makes each test fail separately in the RED phase and keeps the earlier tests running. It is better than the single collection error of steps 2 and 3.
- A fixture with `monkeypatch` on the registry keeps one test's `register` from contaminating the others, without depending on test order.
- The AI followed the language of the prompt (English in the code) and not the language of the messages the project already had. User-facing messages should be checked against the existing modules.
- Trying by hand a case outside normal use (`register(" Spaced ", ...)`) showed a bug no test covered.
- The new tests pin the exact wording of the messages: if I change it, they must be updated too.
- This time prompt C was run in the same session that wrote the code, not in a new session as the guide asks.

---

### 2026-12-01 - Quiz engine, statistics and the Observer pattern (TDD + review)

**Context:** Have the engine run the question loop knowing nothing about the console, and have the UI and the statistics learn about each result through events. First, open point 3 of architecture.md had to be resolved: the import cycle between quiz_engine.py and stats.py, and who creates the `SessionStats` that `run()` returns.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED):** "We are going to work with TDD. RED phase: write only the tests, do not write production code yet." Interface: `QuizObserver(ABC)` with `on_question`, `on_answer` and `on_finish`; `QuizEngine(mode, answer_provider)` with `attach`, `run() -> SessionStats` and the static method `check_answer`; `SessionStats(QuizObserver)` in stats.py with `total`, `correct`, `accuracy` and `missed_terms`. Create tests/test_quiz_engine.py and tests/test_stats.py with: `check_answer` with `parametrize` (case, spaces, empty answer); a spy observer that receives `on_question` → `on_answer` per card and `on_finish` only once; stopping with `None` still calls `on_finish` and counts only what was answered; `record_result` with the right result (with a fake mode); `accuracy` with 0 questions and with 2 of 3 (`pytest.approx`); `missed_terms` without duplicates in adaptive, with the card missed and later answered correctly, and in order of appearance.
- **Prompt B (GREEN + REFACTOR):** implement `QuizObserver` and `QuizEngine` in quiz_engine.py and `SessionStats` in stats.py with the minimum code, without modifying tests/. Constraints: the engine only knows the `QuizObserver` interface; no `print` or `input`; the engine does not catch `KeyboardInterrupt` (the UI's `answer_provider` handles it by returning `None`); no circular imports (with `TYPE_CHECKING` if needed, explaining why); type hints, docstrings and PEP 8. Then propose improvements without changing the behaviour.
- **Prompt C (REVIEW):** review with the checklist, sections 1 (edge cases), 5 (consistent state after an error) and 8 (coupling and cohesion, separation of responsibilities), focusing on division by zero, inconsistent state when quitting mid-quiz, dependencies of the engine on the UI, and whether the Strategy + Factory + Observer combination is justified or is "pattern soup".
- **Prompt D (FIX):** "Apply only findings #1, #2. Of #1 apply only the documentation: in the docstrings of run() and of answer_provider, state that if answer_provider raises an exception, on_finish is not called, and that turning Ctrl+C and Ctrl+D into None is the UI's responsibility (I test it in step 6). I reject #3 because a broken observer is a bug that must surface, and hiding it leaves the state just as inconsistent (section 5: exceptions are caught at the right level, and it is not the engine). I reject #4 because attaching the same observer twice is the caller's mistake and does not happen in the app ('Common AI Code Issues', point 1, overcomplication). I reject #5 because the module structure is fixed in architecture.md; I will reassess it in the global review of step 8 (section 8). For every finding that is a bug or an edge case, first add a test that reproduces it and show me that it fails, then fix it. Do not modify the existing tests. At the end run python -m pytest, flake8 quiz_engine.py stats.py and mypy quiz_engine.py stats.py, and show me the output."

**AI Response:**

- **Before writing the tests**, the AI stopped and asked me how to resolve open point 3, because the `run()` tests depended on it: either the engine creates its own `SessionStats`, or the caller creates it and passes it with `attach`. I chose to have the engine create it: it registers it as the first observer, `run()` returns it and `on_finish` receives it, so there are always statistics even if nobody calls `attach`.
- **RED:** it wrote tests/test_quiz_engine.py (19 cases, 11 of them for `check_answer`) and tests/test_stats.py (7). It used a `SpyObserver` that records the events in a list shared with the `answer_provider`, so the order test checks `on_question` → answer → `on_answer` for each card. It used a `FakeMode` that stores every `record_result`. The adaptive test uses the real `QuizEngine` and `AdaptiveMode`: Q2 is missed in all 3 rounds and is listed only once. It added on its own three cases the prompt did not ask for: `""` is wrong but does not stop the quiz (only `None` stops it), the card where the user quits is not reported to the mode, and two observers receive the same statistics.
  - The two new files failed with one collection error each: `ImportError: cannot import name 'QuizEngine'` and `ModuleNotFoundError: No module named 'stats'`. This time a fixture could not avoid it, as in step 4, because the spy must inherit from `QuizObserver` when the file is imported. To show that the 72 earlier tests were still green, it ran pytest with `--continue-on-collection-errors`.
  - In the first run, test_stats.py failed because of `QuizEngine` and not because of `stats`; the AI changed the import so that the error was the one for the missing module. It also fixed two long lines flagged by flake8.
- **GREEN:** `QuizObserver` is an ABC with the three abstract methods. `QuizEngine.run()` goes through the cards with `on_question` → `answer_provider` → `check_answer` → `record_result` → `on_answer`, stops on `None` before checking, and calls `on_finish` once at the end. `check_answer` compares with `strip().lower()` and rejects empty answers. `SessionStats` uses a `dict` as an ordered set for `missed_terms` and returns `0.0` with no questions. The 98 tests passed on the first run.
  - **Circular import:** `stats.py` needs `QuizObserver` when it loads (it inherits from it), and since the engine creates the `SessionStats`, `quiz_engine.py` needs it at run time, not only for annotations. The AI used `TYPE_CHECKING` for the annotations (mypy sees it, Python does not run it) and an import inside `QuizEngine.__init__`, which runs when both modules have finished loading. It checked that they import correctly in both orders.
- **REFACTOR:** no changes. It considered and discarded a `_notify` with `getattr` (mypy would no longer check the calls), reusing `QuizModeFactory._normalize` in `check_answer` (it would couple the engine to the factory) and moving `QuizObserver` to another module (it changes the structure in architecture.md). It pointed out two cases without a test: calling `run()` twice, and `lower()` instead of `casefold()`.
- **Manual review (part 1):**
  - `grep -n "print\|input" quiz_engine.py stats.py` found two lines, but they are docstrings ("This module never prints or reads from the console"): there is no call to `print(` or `input(`.
  - `python -c "import quiz_engine, stats"` works, and in the reverse order too.
  - Quitting on the first question: `total` 0, `correct` 0, `accuracy` 0.0, `missed_terms` empty, events `on_question` and `on_finish`, and `record_result` is not called. The state is consistent.
- **REVIEW (prompt C):** no division by zero, no dependencies on the UI and no "pattern soup": each pattern lives in its own class and solves a different problem (which card comes next, how the mode is picked, who learns about the events). 5 findings, all tried by hand, and the verdict "needs changes" (minor):
  - #1 (medium, section 5): if `answer_provider` raises an exception (an `EOFError` or an unconverted Ctrl+C), `on_finish` is not called and the user does not see the statistics.
  - #2 (low, section 1): calling `run()` twice calls `on_finish` again.
  - #3 (low, section 5): if an observer fails in `on_answer`, the mode and the statistics have already recorded the answer but the other observers have not.
  - #4 (low, section 1): the same observer attached twice receives each event twice.
  - #5 (low, section 8): quiz_engine.py has 334 lines and four responsibilities, and needs the import inside `__init__`.
- **FIX (prompt D):** it added `test_run_twice_raises_and_does_not_finish_again`, which failed first with `DID NOT RAISE RuntimeError`. Then it added a `_has_run` flag: the second call raises `RuntimeError` ("run() can only be called once per engine."). For #1 it only changed the docstrings of `run()` and `answer_provider`.

**Changes Made:**

- I chose to have the engine create its own `SessionStats` (open point 3).
- I applied finding #2 with a test that reproduces it before the fix, and #1 only as documentation.
- I rejected #3, #4 and #5.
- I left for step 6 the test that the UI turns Ctrl+C and Ctrl+D into `None`.

**Reasoning:**

- **Observer:** it decouples the engine from the UI and the statistics. The engine only announces the events; it does not know whether someone shows them on screen or counts them. That is why it can be tested with a spy observer and a fake `answer_provider`, without capturing `stdout` or simulating the keyboard. Also, adding another output (for example, saving the history) means adding an observer, without touching the engine.
- **The engine creates the statistics:** so `run()` always returns something consistent, and the UI does not have to remember to attach a `SessionStats` before running the quiz.
- **Strategy + Factory + Observer is not "pattern soup":** each pattern lives in its own class. `QuizEngine` uses a mode as a strategy and notifies the observers, two roles in the same question loop.
- #1, section 5 (consistent state after an error): with the contract documented, step 6 knows what the UI has to guarantee. Catching the exceptions in the engine would go against the design decision.
- #2, section 1 (edge cases): `on_finish` must arrive only once per quiz, and repeating `run()` broke that.
- Rejecting #3, section 5 (exceptions caught at the right level): a broken observer is a bug that must surface, and hiding it leaves the state just as inconsistent.
- Rejecting #4, "Common AI Code Issues", point 1 (overcomplication): attaching the same observer twice is the caller's mistake and does not happen in the app.
- Rejecting #5, section 8: the module structure is fixed in architecture.md. I will reassess it in the global review of step 8.

**Outcome:** 99 of 99 tests green (`python -m pytest`), 20 in tests/test_quiz_engine.py and 7 in tests/test_stats.py. `flake8 quiz_engine.py stats.py` without warnings and `mypy quiz_engine.py stats.py`: "Success: no issues found in 2 source files". Everything run with the venv's Python.

**Lessons Learned:**

- When the AI stopped to ask about open point 3 before writing the tests, it avoided tests that pinned a decision I had not made.
- `TYPE_CHECKING` solves the cycle only for annotations. If a module needs the other's class while the program runs, it takes a deferred import or moving the interface to another module.
- One collection error per file stops the whole suite. `--continue-on-collection-errors` lets you check in the RED phase that the earlier tests are still green.
- The review grep gave false positives because of the docstrings: each match has to be read, or search for `print(` and `input(`.
- The review has to think about exceptions, not only about `None`: the contract "Ctrl+C still shows the statistics" depends on the UI converting the exception, and that was documented for step 6.
- Again prompt C was run in the same session that wrote the code, not in a new session as the guide asks.

---

### 2026-12-01 - Interface and CLI (TDD + review)

**Context:** Build the console interface and the CLI: argparse flags, colors, a clean exit with `exit` or Ctrl+C, the final summary and zero tracebacks visible to the user. This step had to honour the contract from step 5: the UI turns Ctrl+C and Ctrl+D into `None`.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED):** "We are going to work with TDD. RED phase: write only the tests, do not write production code yet." Interface: in ui.py, `ConsoleUI(QuizObserver)` with `__init__(use_color: bool | None = None)`, `prompt_answer(card) -> str | None` and `render_summary(stats, detailed) -> str`; in main.py, `build_parser()` and `main(argv) -> int`. Create tests/test_ui.py and tests/test_main.py with: `prompt_answer` with `monkeypatch` on `builtins.input` (text, `exit`/`EXIT`, `KeyboardInterrupt`, `EOFError`); ANSI colors with `use_color=True`, none with `use_color=False` nor with `NO_COLOR`, and the right answer shown on a miss; `render_summary` with `parametrize` over `detailed` (total, accuracy with 1 decimal and missed terms in both; one line without detail; correct, incorrect and several lines with detail; the "none" text when nothing was missed; `0.0%` with no questions); `main` with a missing file (1, stderr, no `Traceback`), invalid mode (2), a full game with the compact summary without `--stats`, the table with `--stats`, `-f` required and `--help` explaining `--stats`.
- **Prompt B (GREEN + REFACTOR):** implement ui.py and main.py with the minimum code, without modifying tests/. Constraints: ANSI colors with no dependencies, turned off without a TTY or with `NO_COLOR`; argparse with `-f/--file` required, `-m/--mode` with `choices=QuizModeFactory.available_modes()` and `default` sequential, and `--stats` with `action='store_true'`; the summary is always shown and `--stats` only changes `detailed`; `main()` catches `FlashcardLoadError`, prints `Error: <message>` to stderr and returns 1, without catching generic exceptions; `exit` and Ctrl+C still show the statistics; the file ends with `sys.exit(main())`.
- **Manual tests (part 1 of the review):** the guide's 8 tests, one by one, plus `NO_COLOR` in a simulated terminal.
- **Prompt C (REVIEW):** review ui.py and main.py with the checklist, sections 3 (hidden tracebacks and messages without sensitive information), 5 and 6 (appropriate and necessary dependencies), focusing on any path that ends in a traceback, dependencies added without need, and business logic leaking into the UI.
- **Prompt D (FIX):** "Apply only findings #1, #2, #3, #6 and #7. For #1 I authorize you to modify only the signature of the stdout_is_tty fixture in tests/test_ui.py, so that it depends on capsys; do not change any assert. I reject #4 and #5 because the quiz is interactive and runs in UTF-8 terminals (section 3: no sensitive data leaks; it is a case that does not happen in the intended use). I reject #8 because the current behaviour matches the design decision ('if NO_COLOR exists'). I reject #9 because showing every missed front is the design decision for 'missed terms'. I reject #10 because translating argparse and json adds complexity for a language detail ('Common AI Code Issues', point 1, overcomplication). I reject #11 because it is a single subtraction and duplicates no calculation (section 8). #12 is left for the global review of step 8. For every finding that is a bug or an edge case, first add a test that reproduces it and show me that it fails, then fix it. Do not modify the existing tests, except the fixture of #1. At the end run python -m pytest, flake8 ui.py main.py and mypy ui.py main.py, and show me the output." Later, since the authorized fix for #1 did not work, I also authorized changing the body of the fixture.

**AI Response:**

- **RED:** it wrote tests/test_ui.py (19 cases) and tests/test_main.py (10). It added on its own: `build_parser` with its defaults, the case without a TTY, a control case for `NO_COLOR` (with a TTY and without the variable, there are colors) and quitting mid-quiz from `main` with `exit`, Ctrl+C and Ctrl+D (the test left pending in step 5). So that the `NO_COLOR` test would not pass just because `capsys` is never a TTY, it wrote a `stdout_is_tty` fixture. Both files failed with one collection error each (`No module named 'ui'` and an `ImportError` for `build_parser`); the 99 earlier tests stayed green.
- **GREEN:** ui.py with green `\033[32m` and red `\033[31m`, detection with `sys.stdout.isatty()` and `NO_COLOR`, `prompt_answer` that turns `exit`, Ctrl+C and Ctrl+D into `None`, and `render_summary` with one compact line or a bordered table that adapts to the content. main.py with argparse, catching `FlashcardLoadError` and always printing the summary at the end. 127 of 128 tests passed.
  - The one that failed, `test_auto_detection_uses_color_on_a_tty`, was a mistake in the test itself: the fixture simulated the TTY on an object the test did not use. The AI confirmed it with a separate test and asked me whether it could fix the fixture, because prompt B forbade touching tests/. I said no, so it would be handled in the review.
- **REFACTOR:** no changes. It pointed out "1 questions" (wrong plural), computing `total - correct` in the UI, and that `" exit "` with spaces also quits.
- **Manual tests:** the AI has no interactive terminal, so it piped the answers through stdin, wrote a script that answers according to the question (for random mode) and used a pseudo-terminal to send real Ctrl+C and Ctrl+D and to see the colors.
  1. Adaptive with python_basics.json: without `--stats` the total, % and missed terms appear; round 3 asks `except` first (2 misses) and then `len` (1 miss).
  2. Random with `--stats`: full table with 10 questions, 8 correct, 2 incorrect, 80.0% and `Missed: DNS, TLS`.
  3. `--help`: it is clear that `--stats` swaps the compact summary for the table.
  4. Missing file: `Error: File not found: no_existe.json` on stderr, code 1.
  5. Broken JSON: `Error: Malformed JSON in /tmp/roto.json: line 2, column 1: Expecting value`, code 1.
  6. `-m inventado`: argparse error with the valid modes, code 2. Trying `-m " Adaptive "` revealed a problem: argparse checks `choices` before normalizing, so the factory's normalization was never used from the CLI.
  7. `| cat`: 0 ANSI codes; with a simulated terminal, green and red.
  8. Ctrl+C mid-quiz: summary of what was answered, code 0, no traceback. The same with Ctrl+D.
  - `NO_COLOR`: in a simulated terminal, with `NO_COLOR=1` there are no colors and without the variable there are. With an empty `NO_COLOR` they are also turned off, and the no-color.org standard says the variable must be "present and not empty".
  - None of the 8 tests showed a traceback.
- **REVIEW (prompt C):** the AI tried other paths and found three tracebacks: Ctrl+C while a large deck loads (`KeyboardInterrupt`), output cut with `| head` (`BrokenPipeError`) and a console without UTF-8 (`UnicodeEncodeError`). No new dependencies (only `argparse`, `os` and `sys`), no business logic in the UI (`check_answer` is in the engine) and no sensitive information in the messages. 12 findings and the verdict "needs changes":
  - #1 (medium): the `stdout_is_tty` fixture does not work, and the `NO_COLOR` test passed without testing anything.
  - #2 (medium, sections 3 and 5): Ctrl+C outside the answer prompt shows a traceback.
  - #3 (medium, section 6): `-m Adaptive` gives an error.
  - #4 and #5 (low, section 3): `BrokenPipeError` and `UnicodeEncodeError`.
  - #6 (low): "1 questions". #7 (low): `--help` explains neither the modes nor how to quit.
  - #8 (low): empty `NO_COLOR`. #9 (low): very long missed terms with python_basics.json. #10 (low): argparse and `json` messages in English while the app was in Spanish. #11 (low): `total - correct` in the UI. #12 (low): unused dependencies in requirements.txt.
- **FIX (prompt D):**
  - #1: the signature with `capsys` was not enough. The AI checked that pytest replaces `sys.stdout` only when the test body starts, after all the fixtures, so it reverted the change and asked me for permission to change the body. With my OK, the fixture replaces `ui.sys` with a fake object whose `stdout.isatty()` is `True`. Without touching any assert, the 20 UI tests pass, and when the `NO_COLOR` condition is removed on purpose from ui.py, the `NO_COLOR` test fails: now it tests something.
  - #2: two tests (Ctrl+C during loading and between questions). In the first run the `KeyboardInterrupt` escaped and stopped the whole pytest session, so the AI added a helper that turns it into a normal failure. Fix: `main` calls `_run(args)` inside `try/except KeyboardInterrupt`, prints `Cancelled.` to stderr and returns 130. Checked by hand with a 400,000-card deck: code 130 and no traceback.
  - #3: tests with `Adaptive`, `" RANDOM "` and a game with `-m Sequential`, which failed with `SystemExit: 2`. Fix: `type=_normalize_mode` on `-m`; argparse applies `type` before `choices`.
  - #6: the test failed because the summary said "1 questions". Fix: singular when the total is 1.
  - #7: the test failed because `--help` did not describe the modes. Fix: an `epilog` with one line per mode and the note about `exit`, Ctrl+C and Ctrl+D, with `RawDescriptionHelpFormatter` to keep the line breaks.

**Changes Made:**

- I applied findings #1, #2, #3, #6 and #7. Each of #2, #3, #6 and #7 has a test that failed before the fix.
- I authorized modifying the `stdout_is_tty` fixture (first the signature and, since that was not enough, the body), without changing any assert.
- I rejected #4, #5, #8, #9, #10 and #11. I left #12 for step 8.

**Reasoning:**

- **`--stats`:** the assignment asks to always show the total, the % accuracy and the missed terms at the end of the quiz, and it also asks for a `--stats` flag without saying what it does. If the table appeared only with `--stats`, the "Definition of done" command would not show the required statistics; if it always appeared the same way, the flag would do nothing. So the compact summary with the three figures is always shown, and `--stats` replaces it with the detailed table, which adds correct and incorrect answers. That way the requirement is met without depending on the flag, the flag has a real function, it follows CLI convention (short output by default and a flag for detail, like `-v`) and both views come from the same `SessionStats`, with no duplicated logic.
- #1, section 7 (testability): a test that passes without testing anything is worse than no test, because it gives false confidence.
- #2, sections 3 and 5 (hidden tracebacks): the goal of the step is zero visible tracebacks. Catching `KeyboardInterrupt` in `main` does not break the rule of not catching generic exceptions, because it is a specific exception, and 130 is the conventional exit code for Ctrl+C.
- #3, section 6 (consistent interfaces): the factory and the CLI must apply the same rule to the mode name.
- #6 and #7, section 2 (readability and documentation): cheap details that improve what the user sees.
- Rejecting #4 and #5, section 3: the quiz is interactive and runs in UTF-8 terminals; no sensitive data leaks and it is a case that does not happen in the intended use.
- Rejecting #8: the current behaviour matches the design decision ("if NO_COLOR exists").
- Rejecting #9: showing every missed `front` is the design decision for "missed terms".
- Rejecting #10, "Common AI Code Issues", point 1 (overcomplication): translating argparse and json adds complexity for a language detail. (When the project moved to English on 2026-12-02, this finding went away.)
- Rejecting #11, section 8: it is a single subtraction and duplicates no calculation.

**Outcome:** 135 of 135 tests green (`python -m pytest`), 20 in tests/test_ui.py and 16 in tests/test_main.py. `flake8 ui.py main.py` without warnings and `mypy ui.py main.py`: "Success: no issues found in 2 source files". Everything run with the venv's Python.

A real game with the final code (`python main.py -m adaptive -f data/python_basics.json`, with the answers piped through stdin, so the typed answers and the colors are not visible; shown with the current English messages):

```text
Which keyword defines a function?
Your answer ('exit' to quit): Correct!

Which built-in function returns the length of a list?
Your answer ('exit' to quit): Incorrect. The answer was: len

Which keyword starts a loop over the items of a sequence?
Your answer ('exit' to quit): Correct!

What is the boolean type called?
Your answer ('exit' to quit): Correct!

Which keyword handles an exception raised in a try block?
Your answer ('exit' to quit): Incorrect. The answer was: except

Which built-in function converts the string "42" to an integer?
Your answer ('exit' to quit): Correct!

Which mutable built-in type stores key-value pairs?
Your answer ('exit' to quit): Correct!

Which keyword imports a module?
Your answer ('exit' to quit): Correct!

Which built-in function returns the length of a list?
Your answer ('exit' to quit): Correct!

Which keyword handles an exception raised in a try block?
Your answer ('exit' to quit): Incorrect. The answer was: except

Which keyword handles an exception raised in a try block?
Your answer ('exit' to quit): Correct!

Which built-in function returns the length of a list?
Your answer ('exit' to quit): Correct!

Summary: 12 questions · 75.0% accuracy · Missed: Which built-in function returns the length of a list?, Which keyword handles an exception raised in a try block?
```

With `--stats` (`python main.py -m random -f data/glossary.json --stats`, test 2), the end is the table:

```text
┌───────────────────┬───────┐
│ Total questions   │ 10    │
│ Correct answers   │ 8     │
│ Incorrect answers │ 2     │
│ Accuracy          │ 80.0% │
├───────────────────┴───────┤
│ Missed: DNS, TLS          │
└───────────────────────────┘
```

**Lessons Learned:**

- The manual tests found what the tests did not: `-m Adaptive` rejected by argparse, "1 questions" and the long line of missed terms. And deliberately looking for odd paths (Ctrl+C during loading, `| head`, a console without UTF-8) found three tracebacks that none of the guide's 8 tests showed.
- A test can pass without testing anything. The `NO_COLOR` test passed because `capsys` is never a TTY; only with a control case and a deliberate mutation (removing the condition from the code) did it become clear that it was not testing the variable.
- Fixture order matters: pytest replaces `sys.stdout` for `capsys` only when the test body starts. The AI's first hypothesis on how to fix it was wrong, but it checked it with a separate test before moving on, instead of assuming the fix was good.
- A `KeyboardInterrupt` that escapes in a test does not fail only that test: it stops the whole pytest session. It has to be turned into a `pytest.fail`.
- "Does not catch `KeyboardInterrupt`" (the engine) and "zero tracebacks" (the app) do not contradict each other: the engine lets it through and the layer above handles it, each at its own level.
- Testing an interactive CLI without a keyboard takes tools: stdin for fixed answers, a script that reads the question and answers (random mode) and a pseudo-terminal for Ctrl+C and the colors.
- The rule "do not modify tests/" has legitimate exceptions when the bug is in the test. The right thing was for the AI to ask before touching it, and for the permission to be explicit and narrow (no assert changes).
- Again prompt C was run in the same session that wrote the code.

---

### 2026-12-02 - Integration, coverage and mutation testing

**Context:** Step 7: add the mandatory integration test, take coverage above 80% (with a goal above 90%), and check with mutation testing that the tests catch real bugs instead of only raising the percentage.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Prompt A (RED/verification):** create tests/test_integration.py with `test_full_session` (a 3-card deck in `tmp_path`, `load_flashcards`, `QuizModeFactory.create('sequential', ...)` and `QuizEngine` with a fake `answer_provider` that gets 2 right and 1 wrong; check `total == 3`, `correct == 2`, `accuracy == pytest.approx(66.67, abs=0.01)` and that `missed_terms` is exactly the missed term), `test_full_session_adaptive` (the missed term comes back and is then answered correctly; check the total number of questions and that it is in `missed_terms`) and `test_session_exit_midway` (the user quits after the first answer). Real modules, no mocks, except the `answer_provider`. "If any of them fails, do not fix the production code yet: show me the error and your diagnosis."
- **Prompt B (coverage):** "Run python -m pytest --cov=. --cov-report=term-missing --cov-report=html and show me the table. For each uncovered line, tell me whether: (a) a test for a real edge case is missing, which you must add; (b) it is dead code, which you must propose to delete; or (c) it is code that cannot reasonably be tested, which you must justify. Add only the tests for case (a). Do not add tests without meaningful asserts just to raise the percentage." Then: run it also with `--cov-branch` and classify what appears, and apply the exclusion in `.coveragerc`.
- **Prompt C (mutation):** break the code on purpose, check that some test fails, and revert: (1) remove the `.lower()` from `check_answer`; (2) make `AdaptiveMode` not requeue the missed cards (does `test_adaptive_mode_behavior` fail?); (3) make `SessionStats.accuracy` always return 100 (does `test_full_session` fail?); (4) make `load_flashcards` not validate `back` (does `test_load_missing_required_field` fail?). "If a test does not fail, it is a weak test: rewrite it."
- **Prompt D:** parametrize `test_load_missing_required_field` for `front` and `back`.

**AI Response:**

- **Integration (prompt A):** it wrote the 3 tests with a real JSON deck (API, CPU, RAM) and an `answer_provider` with fixed answers that also records which cards were asked and fails the test if the engine asks too many. The 3 passed on the first try: the production code already existed, so there was no red phase and nothing to diagnose.
  - `test_full_session_adaptive` expects **5 questions, not 4**: `AdaptiveMode` clears a pending card after 2 hits following the miss (`HITS_TO_CLEAR = 2`) and does 3 rounds by default, so CPU comes back in rounds 2 and 3. The test checks the order `API, CPU, RAM, CPU, CPU`, `total == 5`, `correct == 4` and that CPU is still in `missed_terms` although it was later answered correctly.
  - `test_session_exit_midway`: the card on which the user quits is shown but not counted (`total == 1`, `missed_terms == []`).
- **Coverage (prompt B):** 138 tests, 99%. A single uncovered line, [main.py:111](../main.py) (`sys.exit(main())` inside `if __name__ == "__main__":`), classified as **(c)**: the tests already call `main()` and check its exit code; covering it would require running the script with `runpy` or a subprocess, a fragile test that only confirms that Python runs `sys.exit`. It added no tests. With `--cov-branch` (62 branches) only the partial branch of that same `if` appeared, always `False` because the tests import `main.py`.
  - **The AI's mistake in the exclusion:** it proposed `exclude_lines`, putting `pragma: no cover` back. When applied, [quiz_engine.py:23](../quiz_engine.py), the `if TYPE_CHECKING:`, showed up uncovered, because `exclude_lines` replaces coverage 7.16's whole default list, which also excludes that pattern. It caught it in the next run and fixed it with `exclude_also`, which adds to the defaults.
- **Mutation (prompt C):** it wrote a script that applies each mutation, runs the suite and restores the file in a `finally`; at the end it compared the MD5 sums of the three touched files with the ones from the start. All 4 mutations were caught:

  | # | Mutation | Named test | Failing tests |
  | --- | --- | --- | --- |
  | 1 | `check_answer` without `.lower()` | (any) | 13 |
  | 2 | `AdaptiveMode` without retry rounds | `test_adaptive_mode_behavior` fails | 8 |
  | 3 | `accuracy` always `100.0` | `test_full_session` fails | 9 |
  | 4 | no validation of `back` | `test_load_missing_required_field` fails | 5 |

  - It tested mutation 4 in two ways. The literal one (removing `"back"` from `REQUIRED_FIELDS`) makes the test fail because of a `KeyError` while building the card, not because it detects the missing validation. So it added a "silent" mutant that also builds the card with `raw.get("back", "")`: the deck loads without error and the test fails with `DID NOT RAISE`, which is what confirms that the test catches the missing validation.
  - It pointed out a weakness outside the 4 mutations: `test_load_missing_required_field` only tested a missing `back`, so no longer validating `front` did not make it fail.
- **Prompt D:** it parametrized the test with `missing` in `["front", "back"]`: it starts from a valid card, deletes a single field and expects `FlashcardLoadError` with a `match=` on the message, so it also checks that the message names the field. It verified it with one silent mutant per field: each one makes only its own case fail.

**Changes Made:**

- New tests/test_integration.py with the 3 integration tests.
- `.coveragerc`: `exclude_also = if __name__ == .__main__.:` under `[report]`, with a comment explaining why `exclude_also` and not `exclude_lines`.
- `test_load_missing_required_field` parametrized for `front` and `back`, with a check on the message.
- No change to the production code.

**Reasoning:**

- I did not accept tests just to cover line 111: a test that only confirms that Python runs `sys.exit` raises the percentage without protecting anything. Excluding it explicitly in `.coveragerc` documents why it is not covered.
- `exclude_also` instead of `exclude_lines`: replacing the default list hid other legitimate exclusions (`if TYPE_CHECKING:`); adding to it changes only what was asked.
- 100% coverage does not show that the tests catch bugs; mutation does. That is why coverage was taken as a floor and mutation as the real check.
- In mutation 4 it was not enough for the test to fail: I had to see *why* it failed. A failure caused by a `KeyError` would have happened just the same with a test that did not check the validation.

**Outcome:** 139 of 139 tests green. 100% line coverage (293) and branch coverage (60), with `python -m pytest --cov=. --cov-branch`. The 4 requested mutations, and those that stop validating `front` or `back` separately, make at least one test fail. The production files were left identical to the original (checked with MD5 and `cmp`). Everything run with `.venv/bin/python`, because `python` is not on the PATH.

**Lessons Learned:**

- An integration test written after the code does not go through the red phase: green on the first try does not prove the test is useful. Mutation testing covered that gap.
- Read the mode's specification before writing the expected number: "it is asked again and answered correctly" suggested 4 questions, but with `HITS_TO_CLEAR = 2` and 3 rounds there are 5.
- Line and branch coverage gave the same result here, but it is worth running both: branch coverage finds `if`s that are never skipped.
- Changing a default setting can have effects that do not show in the diff: `exclude_lines` removed an exclusion we did not even know about. Running coverage again after the change showed it right away.
- In mutation testing what matters is why the test fails, not only that it fails. A "silent" mutant that breaks nothing else is the honest test.
- A test that only checks the exception type is weak; adding `match=` on the message ties it to the case it claims to test.

---

### 2026-12-02 - Global review and quality (step 8)

**Context:** Step 8: review how the modules fit together, something module-by-module reviews do not show, and get every automated tool to zero (Definition of done #3). Also check whether adding a `SpacedRepetitionMode` requires touching anything beyond a new file and a call to `register`.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

- **Tools (8.1):** run `flake8 .`, `mypy .`, `bandit -r . -x ./.venv,./tests`, `black --check . && isort --check-only .` and `python -m pytest --cov=. --cov-report=term-missing`. Then: "apply the three proposed fixes".
- **Global prompt C (8.2):** "Global review. Review the whole project (main.py, data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py and models.py) using checklist_revision_codigo.md, section by section (1 to 8), plus the Red Flags and the Questions to Ask During Review. Special focus on […] section 6 (integration, consistency of interfaces and dependencies) and section 8 (modularity, coupling, cohesion and extensibility). Also check whether adding a SpacedRepetitionMode would require touching anything beyond a new file and a call to register. […] Do not modify anything. Answer with: the table of findings (#, section, file:line, severity, proposed fix), the items that do not apply with their reason, and the verdict." I pasted the prompt without replacing the placeholder `<paste the output of flake8, mypy and bandit>`; the AI noticed and used the output of the previous run.
- **Global prompt D (8.3):** "Apply all the findings. If a fix changes the behaviour, first add a test. At the end run all the tools of 8.1 again and show me the full output."

**AI Response:**

- **Tools (8.1):** flake8, mypy and pytest (139 tests, 100%) at zero; three failed. The AI changed nothing and proposed a fix for each:
  - bandit B311 on the `shuffle` in `RandomMode`: a false positive, because the order of the cards is not a security matter and the tests need a seeded generator. It proposed `# nosec B311` with a comment on that line, instead of disabling B311 for the whole project.
  - black: 3 files with formatting-only differences.
  - isort: 4 course scripts in `.claude/commands/`, without an extension, which isort detects as Python because of the shebang. It proposed an `[isort]` section in `setup.cfg` with `profile = black` (so isort and black do not contradict each other) and `extend_skip = .claude`.
  - With my OK it applied all three and every tool reached zero.
- **Global prompt C:** it read the 7 modules and the checklist, and instead of assuming, it tested three hypotheses with temporary files outside the project:
  - A deck with `\x1b]0;FAKE TITLE\x07\x1b[2J` in a card loaded without error and the sequences reached the terminal unchanged.
  - A card whose answer is `exit` could not be answered: the quiz ended with 0 questions.
  - A `SpacedRepetitionMode` in a new file with `register`: without importing it from `main.py`, `-m spaced` gives `invalid choice`; when imported, it appears in `choices` but not in the list of modes in `--help`.
  - **Answer about `SpacedRepetitionMode`:** a file and `register` are not enough. It also takes an import in `main.py` and editing the `EPILOG`. The engine, the statistics, the UI and the loader are not touched, so Strategy holds up. An algorithm like SM-2 would also need a quality grade (not just `correct: bool`), saving progress between sessions and an end-of-session signal for the mode; it did not propose it as a finding because it is not required.
  - **Verdict:** "approved with minor changes". 7 findings:

    | # | Section | File | Severity | Finding |
    | --- | --- | --- | --- | --- |
    | 1 | 8 and 6 | `main.py` | Medium | `EPILOG` repeats by hand the modes and "up to 3 rounds"; a new mode forces an edit of `main.py`. |
    | 2 | 6 | `requirements.txt` | Medium | 7 unused dependencies (sphinx, sphinx-rtd-theme, pre-commit, safety, requests, click, pydantic). It was #12 of step 6. |
    | 3 | 3 | `data_loader.py` | Medium | Cards accept control characters: a shared deck can clear the screen or change the terminal title. |
    | 4 | 8 | `quiz_engine.py`, `stats.py` | Low | Import cycle solved with an import inside `__init__` and `TYPE_CHECKING`, because `QuizObserver` lives in `quiz_engine.py`. |
    | 5 | 6 and 2 | `main.py`, `quiz_engine.py` | Low | `main._normalize_mode` copies the private rule `QuizModeFactory._normalize`. |
    | 6 | 1 | `ui.py` | Low | A card whose answer is "exit" cannot be answered. |
    | 7 | 2 | `quiz_engine.py` | Low | Two error messages in English; the rest were in Spanish. |

  - Items that do not apply, with their reason: SQL and SQL injection (no database), ReDoS (no regex in production), sensitive data and credentials (none), temporary files (the program creates no files), unsafe deserialization (`json` is used), path traversal (the path is typed in `-f` by the same local user), network, concurrency, backwards compatibility and configuration options (no requirement asks for them).
- **Global prompt D:**
  - **Red phase:** it wrote 16 tests before touching the code. 15 failed for the expected reason; the 16th (that `\n` and `\t` are still accepted) already passed and was kept to check that #3 does not reject too much.
  - **#1:** a `description` attribute on each mode, `QuizModeFactory.descriptions()`, `AdaptiveMode.DEFAULT_MAX_ROUNDS` and a `--help` built by walking the registry with `textwrap`.
  - **#2:** `requirements.txt` with only the 7 tools actually used and a comment stating that the program needs only the standard library.
  - **#3:** `_validate_card` rejects characters of Unicode category `Cc` except `\n` and `\t`, after the `strip()`, with a `FlashcardLoadError` that names the index and the field.
  - **#4:** a new `observers.py` with `QuizObserver`. `quiz_engine.py` re-exports it (`from quiz_engine import QuizObserver` still works) and imports `SessionStats` at the top of the file.
  - **#5:** a public `QuizModeFactory.normalize_name`, used as the `type=` of `-m`.
  - **#6:** it chose the option it had recommended: document the limitation in the `prompt_answer` docstring and in `architecture.md`. The other option moved into the UI the answer-matching rule, which lives in the engine.
  - **#7:** the two messages translated into Spanish, the project's language at the time.
  - It updated `docs/architecture.md`: module table, dependency diagram, new signatures and a note on open point 3.
  - It repeated the manual tests: the deck with escape sequences now gives an error naming card index 0, the `"front"` field and the forbidden control characters (code 1), and the test mode `spaced` appears in the `--help` list without editing `main.py` beyond the import.
  - **It corrected what it had said in the review about #4:** it had claimed that the `TYPE_CHECKING` would disappear, but one remains in `observers.py`, because `on_finish` needs the `SessionStats` type and `SessionStats` inherits from `QuizObserver`. What did disappear is the cycle at run time: that import is used only for types and never runs.

**Changes Made:**

- I applied the three tool fixes of 8.1 (`# nosec B311`, `black .` and `[isort]` in `setup.cfg`).
- I applied the 7 findings of the global review. The ones that change behaviour (#1, #3, #5 and #7) have tests that failed before the fix.
- I rejected no finding. For #6 I accepted documenting the limitation instead of changing the code.

**Reasoning:**

- **Why I rejected none:** all 7 were cheap to fix and none contradicted a design decision. Unlike step 6, none was a case that does not happen in the intended use: #3 is exactly the intended use, because decks are files people share (in step 9 I make my own).
- **#6, document rather than fix:** making the UI treat "exit" as an answer when the card's answer is "exit" would force `ui.py` to repeat the rule of `QuizEngine.check_answer` (section 8, cohesion). The limitation is rare and the user can still quit with Ctrl+C or Ctrl+D.
- **B311 with `# nosec` on the line and not in the configuration:** the exception is justified where it is applied, and bandit keeps checking B311 in the rest of the project.
- **isort with `profile = black`:** without that option, the two tools can contradict each other later and make the 8.1 check impossible to pass.
- **#4, re-exporting `QuizObserver` from `quiz_engine.py`:** it keeps the API used by the tests and `architecture.md` (section 6, backwards compatibility).

**Outcome:** every tool of 8.1 ends at 0: flake8 without warnings, `mypy .` "Success: no issues found in 18 source files", bandit "No issues identified" (with the justified `# nosec B311`), black and isort without changes, and 155 of 155 tests green with 100% coverage. `--help` is now built from the mode registry (shown with the current English descriptions):

```text
modes:
  sequential  asks every card once, in deck order
  random      asks every card once, in random order
  adaptive    repeats the missed cards, most missed first (up to 3 rounds)
```

**Lessons Learned:**

- The most valuable part of the global review came from looking at the modules together: #1 (adding a mode forced an edit of `main.py`) and #5 (the same rule written in two modules) are not visible when each file is reviewed separately.
- The `SpacedRepetitionMode` question worked as a concrete extensibility test. Answering it with a real test mode, and not by reasoning, showed two things that had to be touched and that the Factory pattern alone did not solve.
- Asking the AI to verify its hypotheses before reporting them avoids speculative findings. #3 and #6 were reproduced before going into the table.
- The AI can be wrong about the details of a fix it proposes (the `TYPE_CHECKING` of #4). What mattered was that it said so when applying it, instead of leaving the claim uncorrected.
- Pasting a template prompt without filling in the placeholders is easy. This time the AI noticed, but the prompt has to be checked before sending it.
- Automated tools are also configured: a justified `nosec` and a `profile` shared by isort and black are part of "getting to zero", not tricks.
- The guide asked to run the global prompt C in a new session; I ran it in the same one that wrote the code. A session without previous context might have seen different things.

---

### 2026-12-02 - Documentation and my own deck (step 9)

**Context:** Step 9: add my own deck and rewrite the starter's `README.md` (which described the course environment, not the program) so that someone who did not follow the process can install, use, test and extend the Flashcard Quizzer.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "Create data/server_acronyms.json in object format, with 15 server infrastructure acronyms (for example SLA, LB, K8s, CI/CD, IaC…) that do not repeat those in glossary.json. Check that it loads with load_flashcards."
2. "Rewrite README.md with: description; requirements (Python 3.10+); installation with venv and pip install -r requirements.txt; usage examples for every mode and flag; a 'Statistics' section that shows the default output and the output with --stats, with a short justification; the accepted JSON formats, with an example; how to run the tests and coverage; how to run flake8, mypy and bandit; an ASCII diagram of the architecture showing where Strategy, Factory and Observer are; and a 'How to add a new mode' section with QuizModeFactory.register. Base it on the real code in the repo: do not invent flags, commands or files that do not exist."

**AI Response:**

- **Deck:** `data/server_acronyms.json` in `{"cards": [...]}` format with 15 cards: SLA, LB, K8s, CI/CD, IaC, VM, HA, RAID, NAS, SAN, DHCP, NTP, NAT, RTO and IOPS. It loaded it with `load_flashcards` (15 cards) and checked that there are no repeated `front`s and that none matches `glossary.json`.
- **README:** it wrote it in Spanish, like the program's messages at the time, from the code and not from the guide:
  - Options taken from the `argparse` setup in `main.py` (`-f/--file`, `-m/--mode`, `--stats`, `-h`), the exit codes (0, 1, 2 and 130), how to quit (`exit`, Ctrl+C, Ctrl+D), when colors are turned off (`NO_COLOR` or output that is not a terminal) and the rules of the adaptive mode.
  - A "Statistics" section with the two outputs copied from a real run and the justification: one line by default so as not to bury the session, and the table with `--stats` for whoever wants the detail of correct and incorrect answers.
  - JSON formats with the real validation rules (required fields, `strip`, control characters) and a table of the included decks.
  - Tests and coverage, flake8, mypy, bandit, black and isort with the same commands as step 8.
  - An ASCII diagram with FACTORY, STRATEGY and OBSERVER boxes, the repository tree and a link to `docs/architecture.md`.
  - "How to add a new mode" with a `reverse_mode.py` example (`ReverseMode` + `QuizModeFactory.register("reverse", ReverseMode)`).
- **Verification:** it ran every command in the README in a clean copy of the repository, with a new venv and `pip install -r requirements.txt` (Python 3.10.12): every usage example, `--help`, the error cases with their exit codes, colors with and without a terminal, 155 tests with 100% coverage (also with `--cov-branch`), `htmlcov/index.html` and the five tools at zero.
- **The verification found two mistakes in the new-mode recipe**, which the AI fixed in the README:
  - The `import reverse_mode` in the place it had indicated did not pass `isort --check-only`. Now the recipe says to run `python -m isort .`.
  - `test_factory_available_modes_lists_the_three_built_ins` failed: since the tests import `main.py`, the new mode gets registered. It added a step 3: add the mode to `BUILT_IN_MODES`, in alphabetical order.
  - With the corrected recipe, `-m reverse` works, appears in `--help` and every tool stays at zero (coverage drops to 99% only because the example has no tests of its own; the README says how to test it).
- **Differences with the guide:** the guide's example table in `paso_a_paso.md` used a different label for the missed terms and different column widths; the README uses the real output.
- **What it removed from the starter README:** the course environment instructions (`/voc/work`), the submission section and the link to `../../LICENSE.txt`, which does not exist in the repository.

**Changes Made:**

- I accepted the deck as proposed.
- I accepted the README with the two recipe fixes that came out of the verification.
- The test changes (`reverse_mode.py`, the import and `BUILT_IN_MODES`) stayed only in the temporary copy; the repository has no `reverse` mode.

**Reasoning:**

- **Verify in a clean copy and not in my environment:** that tests what someone who clones the repository will get, without packages or files I happen to have installed.
- **Real outputs instead of the guide's:** the request was not to invent anything; copying the guide's table would have documented text the program does not print.
- **Test the recipe by actually applying it:** reading it, it looked right, and it still had two missing steps. The same thing happened with `SpacedRepetitionMode` in step 8.
- **Remove the license link:** it would have been broken on GitHub, and I have no license for the project.

**Outcome:** `data/server_acronyms.json` loads with 15 cards and `python main.py -f data/server_acronyms.json` works in all three modes. The README describes only options, commands and files that exist, and every command it shows was run in a clean copy with the result documented. The step 8 tools are still at zero and the 155 tests green with 100% coverage.

**Lessons Learned:**

- Documentation gets tested too: a README that "looked good" had a recipe that left the project with a red test and isort failing.
- Asking explicitly "do not invent flags, commands or files" was useful, but asking is not enough: it has to be checked by running the commands.
- A test that pins the list of modes (`BUILT_IN_MODES`) is both a safeguard and a cost: it has to be touched when a mode is added. That is fine, but the recipe has to say so.
- The course guides may have examples that do not match what I built; the source of truth is the code.

---

### 2026-12-02 - Final review with code_review_checklist.md

**Context:** With the app finished, go through the whole `ai_guidance/code_review_checklist.md` (pre-review questions, sections 1 to 8, red flags and common AI code issues) over the whole project, to see whether anything was left that the per-step reviews had not caught.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "Can we go through the file code_review_checklist.md and check every aspect it lists in the application we just built?"
2. "Apply point 1 and record it in the log."

**AI Response:**

- **Review:** it reread the 8 production modules and, instead of answering only by reading, tested in a temporary folder what no earlier review had tested:
  - a card with `\n` in `back`;
  - answer comparison with a double space, `ß` versus `SS` and an accent in NFD form;
  - `| head` and `PYTHONIOENCODING=ascii`;
  - 100,000 cards in adaptive mode, failing everything (loads in 0.44 s, 300,000 questions in 0.92 s, and it ends);
  - `-f ""` and `-f /dev/null`;
  - a grep for `eval`, `pickle`, `subprocess`, credentials and `print`/`input` in the engine.
- **Result:** almost the whole checklist ✅, with no red flags. It found:
  - **New (low):** the loader accepts `\n` inside `back` (the control-character rule from step 8 allows it), but the answer is read with `input()`, which reads a single line. That card can never be answered correctly: it confirmed it with a game, which always counts it as missed.
  - **Comparison details:** `Load  Balancer` with a double space and an accent in NFD form do not match the answer. It is not a bug: the agreed rule only ignores case and leading and trailing spaces.
  - **Already known:** `UnicodeEncodeError` with an `ascii` console and exit code 120 with `| head` (no traceback), which are findings #4 and #5 rejected in step 6; `max_rounds` not configurable from the CLI, which the assignment does not ask for.
  - It proposed two fixes for the `\n`: reject it in `back` from the loader (recommended, minimal change) or normalize all whitespace when comparing (which also solves the double space, but changes the comparison rule).
- **Fix (point 1):**
  - **RED:** it added `test_newline_inside_back_is_rejected` to tests/test_flashcard_loader.py: a deck whose card at index 1 has a two-line `back` must raise `FlashcardLoadError` naming index 1, the `"back"` field and the line break. It failed with `DID NOT RAISE FlashcardLoadError`.
  - **GREEN:** `_validate_card` rejects a `\n` in `back` after the `strip()`, with a message that names the card index and says that answers are typed on a single line, and it updated the docstring.
  - `test_newline_and_tab_inside_a_card_are_allowed` still passes unchanged: `front` may contain `\n` (the question is shown on several lines) and `back` may contain `\t`.
  - It added the rule to the list of validations in the README and in `docs/architecture.md`.

**Changes Made:**

- I applied only point 1, with the recommended option (reject in the loader).
- I left the comparison rule as it is (double space and NFD) and kept the rejections from step 6.

**Reasoning:**

- **Reject on load rather than normalize on compare:** the problem is in the deck, not in the answer. Reporting it on load, with the index and the field, tells the deck's author what to fix; normalizing on compare would change a rule that was already agreed and tested.
- **Only in `back`:** in `front` a line break does no harm, because it is only displayed.
- **Checklist section 1 (edge cases):** a card that cannot be answered correctly is a correctness bug even if no test fails; the step 8 rule looked at terminal security, not at whether the answer can be typed.

**Outcome:** 156 of 156 tests green and 100% coverage (322 statements and 66 branches). flake8, mypy ("no issues found in 18 source files"), bandit ("No issues identified"), black and isort at zero. A deck with `\n` in `back` now gives `Error: …: in the card at index 0, "back" contains a line break, but answers are typed on a single line` with exit code 1, and the three decks in `data/` still load (10, 8 and 15 cards).

**Lessons Learned:**

- A rule designed for one risk (terminal security in step 8) can let a different problem through. It is worth asking what a rule allows, not only what it blocks.
- A final review with the whole checklist is worth it even when every step was already reviewed: this case comes from how the loader and the UI fit together, not from a single module.
- Testing the checklist items with concrete inputs, instead of ticking them while reading, is what found the problem.

---

### 2026-12-02 - Moving the whole project to English

**Context:** The project mixed languages: code, docstrings and comments in English, but the app's messages, the README, `docs/architecture.md`, this log and the final report in Spanish, plus argparse's own help and errors in English inside a Spanish interface. I decided the whole project must be in English.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "I am worried about the language inconsistency."
2. "I need everything to be in English, what do you propose?"
3. "Go ahead, start with phase 1 and translate the whole log."
4. "Go ahead, continue with phase 2."
5. "Go ahead, continue with phase 4."

**AI Response:**

- **Diagnosis:** it separated a defensible convention (code in English, product in the user's language, course templates in English) from a real inconsistency the user sees: argparse's `usage:`, `options:` and error messages in English inside a Spanish app, and the `json` module's English detail ("Expecting value") at the end of a Spanish error message.
- **Plan, in phases, one commit each:** (1) user-facing messages, with TDD; (2) README and `docs/architecture.md`; (3) this log; (4) the final report. New commit messages in English. **It advised against rewriting the old commit messages**: that needs a `push --force` on `main` and would break the hashes quoted in this log.
- **Phase 1 (TDD):**
  - **RED:** it switched the tests to the English strings first (messages, summary, table labels, `--help` text, test names such as `..._is_in_spanish` → `..._is_in_english`, and Spanish test data such as `"hola"` or `"ave"`). 27 tests failed for the expected reason.
  - **GREEN:** it translated every user-facing string in `ui.py`, `main.py`, `quiz_engine.py` and `data_loader.py`. For example, the summary is now `Summary: 2 questions · 50.0% accuracy · Missed: CDN`, the table rows are `Total questions`, `Correct answers`, `Incorrect answers` and `Accuracy`, and Ctrl+C outside the prompt prints `Cancelled.`.
  - It checked `--help`, a game, `--stats` and the error cases by hand. argparse's own text and the app's text are now in the same language, which also resolves finding #10 of step 6 without any extra code.
- **Phase 2:** it translated `README.md` and `docs/architecture.md`. Instead of translating the sample outputs, it captured them again by running the app (a game, the compact summary, the `--stats` table, `Missed: none`), so they match the real output; the usage line now says `FILE`, argparse's default metavar. It also applied the "Adding a new mode" recipe in a clean copy of the repository, with the new English `description`: 156 tests green, isort, flake8, black and mypy clean, and `reverse` listed in `--help`.
- **Phase 4:** before translating the final report, it reminded me that the guide wants the report in my own words and offered to only review my translation; I asked it to translate it. It kept the content and the self-assessment scores, recounted the metrics (production code is now 934 lines, one less after black joined a string in phase 1), removed the remark about the language mismatch from the readability score because it no longer applies, and left the quoted "1 preguntas" bug in Spanish, marked as such. The body is 1,434 words.
- **Phase 3:** it translated every entry of this log, marking the quoted prompts as "(translated from Spanish)", and added a note at the top of the entries explaining the translation.

**Changes Made:**

- I accepted the plan, including not rewriting the old commits.
- I asked for the whole log to be translated, not only the new entries.

**Reasoning:**

- **English everywhere:** the course, its templates and the code were already in English; a single language removes the inconsistency instead of documenting it.
- **TDD for the messages:** many tests pin the exact wording, so changing the tests first proves that each translated message is the one the tests expect.
- **Prompts marked as translated:** they were written in Spanish; presenting them as if they had been written in English would misrepresent the record.
- **Old commits untouched:** commits in Spanish before a given date are not a quality problem, while rewriting a published history is a real risk.

**Outcome:** after phase 1, 156 of 156 tests green with 100% line and branch coverage, and flake8, mypy, bandit, black and isort at zero (commit `bd29fe2`). No Spanish text is left in the code or the tests, except the `Ñandú` test data used on purpose to test UTF-8. After phase 2, the README and `docs/architecture.md` are in English and every output they show was copied from a real run. After phase 4 the final report is in English too, and the whole project uses a single language.

**Lessons Learned:**

- Mixing languages is easy to miss from the inside: every module looked consistent on its own, and the problem only showed when looking at the whole project, as with the integration findings of step 8.
- Third-party text (argparse, `json`) decides part of the interface's language; choosing the same language as the libraries removes a whole category of inconsistency for free.
- Translating an honest record means saying what was translated.

---

### 2026-12-02 - Second pass with code_review_checklist.md: summary table, memory and bidi controls

**Context:** After moving the project to English, run the whole `ai_guidance/code_review_checklist.md` again over the finished app, and fix what it found.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "Go through the file code_review_checklist.md and, based on what it says, check my application."
2. "Yes, fix points 1 and 2 with their tests. And what about the others?"
3. "Yes, do 5 and 6, and document 7."
4. "Yes, write the entry in the ai_edit_log."

**AI Response:**

- **Review:** it read the 9 production modules and ran every tool (pytest with coverage, flake8, mypy, black, isort, bandit): all clean, 156 tests and 100% coverage. Then, following the checklist's "Step 3: Testing", it ran the app with edge-case decks in a scratch folder: a `front` with a line break, CJK text, a Unicode right-to-left override, `| head`, `-f /dev/zero` with a memory limit and `-f ""`. It found 7 points, none of them a red flag:
  1. **Bug:** a `front` with `\n` (allowed by the loader) broke the `--stats` box table, and the compact summary was no longer one line.
  2. **Bug:** CJK and emoji pushed the table's right border out of place, because the widths were measured with `len()` (characters, not terminal columns).
  3. The table footer never wraps, so a long list of missed terms makes a very wide table (cosmetic).
  4. `BrokenPipeError` on stderr with `| head` (already known: finding #5 rejected in step 6).
  5. `-f /dev/zero` ended in a `MemoryError` traceback instead of an `Error: …` message; a FIFO or `/dev/stdin` waits forever.
  6. Unicode bidirectional controls (such as U+202E, category `Cf`) passed the filter, which only rejects category `Cc`: a shared deck could show text in a different order than it is stored.
  7. Answers are compared with `lower()`, not `casefold()` ("STRASSE" does not match "Straße"), and inner spaces must match exactly.
- It recommended fixing 1, 2, 5 and 6, leaving 3 and 4, and leaving 7 to me (fix or document), and changed nothing until I answered.
- **Points 1 and 2 (`ui.py`):** `render_summary` turns each run of whitespace in a missed term into one space (`_one_line`), and `_render_table` measures and pads with `_display_width`/`_pad`, which count wide and fullwidth characters as two columns and combining marks as none. 13 new tests in `tests/test_ui.py` check that every line of the box has the same width (CJK, fullwidth, emoji, combining accent, multi-line front) and that the compact summary stays on one line.
- **Point 5 (`data_loader.py`):** `_read_deck_json` turns `MemoryError` into `FlashcardLoadError("File too large to load: …")`, chained with `from err`. The FIFO case is only documented in the docstring. The test replaces the reader with one that raises `MemoryError`, so it does not fill the RAM.
- **Point 6 (`data_loader.py`):** a new `BIDI_CONTROL_CHARS` set (U+061C, U+200E, U+200F, U+202A–U+202E, U+2066–U+2069) is rejected with the existing "forbidden control characters" message. Other `Cf` characters stay allowed: a test loads an emoji built with the zero-width joiner (U+200D).
- **Point 7 (`quiz_engine.py`):** the docstring of `check_answer` explains both limits, and `test_check_answer` gained the two cases (`"Straße"`/`"STRASSE"` and a double space), so a change to the rule shows up as a failing test.
- It updated the README and `docs/architecture.md` (new rejection rules and the comparison rule) and the `Raises` list of `read_json_file`.

**Changes Made:**

- I accepted points 1, 2, 5 and 6 as proposed, chose to document point 7 instead of changing the rule, and left points 3 and 4 as they are.
- **Fixed during the work:** the AI's first version of point 6 wrote the bidirectional characters *literally* into `data_loader.py` and the tests, instead of as `\u…` escapes. bandit flagged it as B613 "trojansource", the very problem the fix was about. It rewrote them as escapes and checked with a grep that no invisible character is left in any `.py` file.
- **Environment:** the AI missed the existing `.venv` (its first file search skipped it) and installed the tools from `requirements.txt` with `pip install --user` instead. The same `.venv` explains why `bandit -r .` hung for over two minutes: it was scanning the virtual environment. The checks were then run on the project files only.

**Reasoning:**

- **Points 1 and 2:** they are real display bugs reachable with a valid deck; the summary is the last thing the user sees.
- **Point 5:** a traceback breaks the rule that every load failure is a `FlashcardLoadError`; a FIFO is not worth detecting in a local CLI.
- **Point 6:** it completes the step 8 rule (a shared deck must not be able to trick the terminal) and is a security item of the checklist. Only the bidi controls are rejected, because rejecting every `Cf` character would also reject valid emoji.
- **Point 7 documented, not changed:** the comparison rule was agreed and tested in earlier steps (and reviewed again in the first checklist pass); documenting it and pinning it with tests makes the behaviour explicit without changing it.
- **Points 3 and 4 left:** cosmetic, or already rejected in step 6 for an interactive app.

**Outcome:** 177 of 177 tests green (21 new), 100% line and branch coverage (338 statements, 70 branches). flake8, mypy ("no issues found in 18 source files"), black, isort and bandit at zero. The `--stats` table now stays aligned with multi-line and CJK fronts, `-f /dev/zero` gives `Error: File too large to load: /dev/zero` with exit code 1, and a deck with U+202E is rejected naming the card and the field.

**Lessons Learned:**

- Running the app with unusual inputs found what reading and the tools did not: every tool was green before the review, and both table bugs only showed in real output.
- A fix can bring back the problem it is fixing: writing invisible characters literally in the source is exactly the Trojan Source risk. Running bandit after the change, not only before, caught it.
- A filter based on Unicode categories needs to ask which category each threat belongs to: the bidi controls are `Cf`, not `Cc`.
- Documenting a deliberate limit and pinning it with a test is a valid outcome of a review, as long as the decision is explicit.

---

### 2026-12-02 - Third pass with code_review_checklist.md: untypeable answers and emoji width

**Context:** Run `ai_guidance/code_review_checklist.md` a third time over the finished app, after the fixes of the second pass, and fix what it found.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "Following what code_review_checklist contains, do a review."
2. "Can you give me the answer in Spanish, please?"
3. "Yes, fix 1 with option (a), and 2."
4. "Yes, write the entry in the ai_edit_log."

**AI Response:**

- **Review:** it read the 9 production modules and ran every tool (pytest with coverage, flake8, mypy, black, isort, bandit): all clean, 177 tests and 100% coverage. Following "Step 3: Testing", it ran the app with edge-case decks in a scratch folder (BOM, `| head`, a console without UTF-8, invisible characters, emoji built with the zero-width joiner). Before reporting, it read this log so as not to reopen points already decided (BOM, `BrokenPipeError`, `UnicodeEncodeError`, the footer that does not wrap, `lower()` vs `casefold()`, the `"exit"` card): it re-checked them, saw that they still behave as recorded, and listed them apart. It found 2 new points, none of them a red flag:
  1. **Bug (medium, section 1, input/output):** a `back` with a no-break space, a zero-width space, a soft hyphen, a word joiner, U+FEFF or U+2028 looks the same on screen as plain text, but what the user types never matches it. The user sees "Incorrect. The answer was: New York" after typing exactly "New York". This happens easily when a deck is copied from a web page or Word, and it is the same risk the bidi filter covers ("show one answer and expect another"). Two options: (a) reject those characters in `back` in the loader, without touching the matching rule; (b) normalise both sides in `check_answer` (NFKC, drop `Cf`), which changes a rule already agreed and pinned with tests. It recommended (a).
  2. **Bug (low, cosmetic, section 1, edge cases):** `_display_width` only skipped characters with a non-zero `unicodedata.combining()`. The zero-width joiner (U+200D, `Cf`) and VS16 (U+FE0F) both return 0 there, so `👨‍👩‍👧` measured 8 columns while the terminal draws 2, and the right border of the `--stats` table moved. The loader itself accepts `👩‍💻`, so a valid deck could trigger it.
- Verdict "acceptable"; it changed nothing until I answered.
- **Point 1 (`data_loader.py`), test first:** 8 rejection cases (no-break space, narrow no-break space, zero-width space, soft hyphen, word joiner, U+FEFF, U+2028, U+2029) and 4 "allowed" cases (no-break space and zero-width space in `front`, a ZWJ emoji in `back`, a tab and a space in `back`) in `tests/test_flashcard_loader.py`. The 8 rejection cases failed; the 4 allowed ones already passed and stay as guards. Fix: a new `_has_untypeable_char` checks only `back` and rejects `Cf` characters other than `ZERO_WIDTH_JOINER`, `Zl` and `Zp`, and every `Zs` space other than U+0020. The message names the card and the field: `"back" contains an invisible character or a special space that cannot be typed as the answer`.
- **Point 2 (`ui.py`), test first:** 4 width cases in `tests/test_ui.py` (technologist emoji → 2, family emoji → 2, zero-width space → no extra column, enclosing mark → none), all failing first. Fix: `_display_width` gives 0 columns to `Mn`, `Me` and `Cf` characters and to the character right after a zero-width joiner.
- It added the new rule to the rejection lists of the README and `docs/architecture.md`.

**Changes Made:**

- I accepted point 1 with option (a) and point 2 as proposed.
- **Fixed during the work:** one of the AI's scripted replacements in `data_loader.py` did not match the source text, so the helper and the docstring were added but the check itself was not. The 8 new loader tests stayed red after "the fix", which showed it at once; the AI added the missing check with an exact edit and re-ran everything.
- The AI wrote every invisible character in code and tests as `\u…` escapes (the lesson of the second pass) and checked with a grep that none is written literally.

**Reasoning:**

- **Point 1, option (a):** it is a real bug reachable with a valid deck, and the user cannot tell why their answer is wrong. Rejecting at load time gives a clear message to whoever wrote the deck and keeps `check_answer` as simple as agreed and documented in the second pass. Only `back` is checked because `front` is only shown. The zero-width joiner stays allowed because emoji keyboards insert it.
- **Point 2:** a cheap fix to a display bug the loader itself allows. An exact width would need the `wcwidth` dependency, which is not worth it for the summary table.
- **Not reopened:** the points already decided in earlier passes, because their behaviour has not changed and the reasons recorded then still apply.

**Outcome:** 193 of 193 tests green (16 new), 100% line and branch coverage (357 statements, 82 branches). flake8, mypy ("no issues found in 18 source files"), black, isort and bandit at zero. The three decks in `data/` still load. A deck whose `back` is `"New York"` gives `Error: … in the card at index 0, "back" contains an invisible character or a special space that cannot be typed as the answer` with exit code 1, and the `--stats` table with `👨‍👩‍👧` in a missed term stays aligned. Known limits, left as they are: the ideographic space U+3000, which Japanese keyboards can type, is now rejected in `back`, and widths are still approximate (`❤️` with VS16 counts 1 column, while some terminals draw 2).

**Lessons Learned:**

- Reading the log before reviewing avoids reopening decisions already made: the review spent its time on new cases instead of re-arguing old ones.
- A security rule can hide a usability bug of the same kind: the bidi filter was about "what you see is not what is stored", and invisible spaces are the same problem for the answer.
- Tests written first also check the fix itself: a replacement that silently did not apply was caught because the tests stayed red.
- Unicode needs to be checked category by category: `combining()` returns 0 for characters that still take no columns, such as the zero-width joiner and VS16.

---

### 2026-12-02 - Fourth pass with code_review_checklist.md: table width and NFD accents

**Context:** Run `ai_guidance/code_review_checklist.md` a fourth time over the finished app and fix what it found.

**AI Tool Used:** Claude Code

**Prompt/Request (translated from Spanish):**

1. "Following what code_review_checklist contains, do a review."
2. "Yes, fix problems 1 and 2."
3. Answers to the AI's question about earlier decisions: "Fix it" for the table footer, "Normalize on load" for the NFD accents.
4. "But a teacher will surely read the code: should it be there or not?" and then "Yes, do it."

**AI Response:**

- **Review:** it read the 9 production modules and ran every tool: 193 tests, 100% coverage, flake8, mypy, black, isort and bandit all clean. It ran the app and tried edge cases in a scratch folder (BOM, NFD accent, a long list of missed terms, duplicate JSON keys, `{"cards": true}`, the mode registry). It reported 2 problems and 5 minor details, with the verdict "acceptable":
  1. The `--stats` table keeps every missed term on one footer line: with only 2 missed questions from `data/python_basics.json` it was already 100 columns wide, and with 30 it reached 480, so the box breaks in an 80-column terminal.
  2. A `back` stored in NFD form ("e" + U+0301) looks like "é" but never matches the "é" (NFC) that keyboards type.
- **Mistake of the AI:** unlike the third pass, it did not read this log before reviewing. When I asked it to fix both points it read the log first, saw that both had already been decided (point 1 was finding #3 of the second pass, left as cosmetic; point 2 was left in the final review so as not to change the comparison rule) and asked me before changing anything, offering to keep each decision.
- **Point 1 (`ui.py`), tests first:** 7 new tests in `tests/test_ui.py` (a list of 30 long terms, a 200-character term, a short footer that must stay on one line, and 4 cases of the new `_wrap`). 6 failed first; the short-footer one already passed and stays as a guard. Fix: a `TABLE_MAX_WIDTH = 78` constant (the same width as `--help`). The footer can widen the table up to that width; past it, `_wrap` splits it at spaces, measuring terminal columns with `_display_width`. A word wider than a line is cut by `_fit`, which never splits a wide character and keeps an accent with its letter.
- **Point 2 (`data_loader.py`), tests first:** 3 new tests in `tests/test_flashcard_loader.py` (NFD in `front`, NFD in `back`, and `check_answer` accepting "é" for a `back` loaded in NFD), all failing first. Fix: `_validate_card` applies `unicodedata.normalize("NFC", …)` to both values after `strip()`. `check_answer` and its documented rule do not change.
- It updated the README and `docs/architecture.md`.

**Changes Made:**

- I reversed both earlier decisions, with the options the AI recommended.
- **Invisible characters in earlier tests:** the same scan showed that 17 lines of earlier tests (`tests/test_flashcard_loader.py` lines 315-322 and 348-351, `tests/test_ui.py` lines 269-292) still had invisible characters written literally (no-break spaces, zero-width spaces, joiners, combining marks), although the third-pass entry says they were written as escapes. bandit did not flag them because B613 only looks for bidi controls. I asked whether it should stay, since a teacher will read the code; the AI recommended fixing it and I agreed. It rewrote every one as a `\u…` escape with a script that checked, file by file, that Python parses the new file into exactly the same syntax tree (AST) as the old one, so every test still checks the same strings. A new scan by Unicode category finds none left in any `.py` file.
- **Fixed during the work:** the tool the AI uses to write files turned the `́` escapes of the new tests into the real combining accent, the same Trojan Source risk as in the second pass. A scan of every `.py` file by Unicode category showed it, and the AI rewrote its 3 lines as escapes.

**Reasoning:**

- **Point 1 reversed:** in the second pass it looked cosmetic and rare, but two missed questions with ordinary fronts are enough to break the table. The fix only touches `ui.py`, and the table stays as it was when the footer is short.
- **Point 2 on load, not on compare:** it follows the reasoning of the final review ("the problem is in the deck, not in the answer"). Normalizing once when the deck is loaded keeps `check_answer` as agreed, pinned by its tests. NFC, not NFKC, so fullwidth letters such as "ＡＰＩ" are not changed.

**Outcome:** 203 of 203 tests green (10 new), 100% line and branch coverage (382 statements, 94 branches). flake8, mypy, black, isort and bandit at zero, and the three decks in `data/` still load (10, 8 and 15 cards). With 2 missed terms the `--stats` table is now 78 columns wide and the footer takes two lines. Left as they were: the 5 minor details of the review (BOM, duplicate JSON keys, the repeated `strip()` in `_validate_card`, `register("")`, an empty answer counting as a miss).

**Lessons Learned:**

- Reading the log before reviewing is part of the review, not an extra step: skipping it made the AI report two points that had already been decided as if they were new.
- An earlier decision may be worth reversing when new evidence appears (here, how little it takes to break the table), as long as the reversal is explicit and recorded.
- Checking source files after every change, and not only trusting the text that was asked for, matters with invisible characters: a tool on the way can change what is written.
- A log entry is a claim that can be checked: the third-pass entry said "no invisible character is written literally", and a scan showed it was not true. Verifying claims with a tool, not by reading, is what found it.

---

### [Date] - [Brief Description]

**Context:** 

**AI Tool Used:** 

**Prompt/Request:** 

**AI Response:** 

**Changes Made:** 

**Reasoning:** 

**Outcome:** 

**Lessons Learned:** 

---

## Tips for Effective AI Collaboration

### 1. Be Specific in Your Requests
- ❌ "Write a function"
- ✅ "Write a function that validates email addresses using regex, returns a boolean, and includes proper error handling"

### 2. Provide Context
- Include relevant code snippets
- Explain the larger goal
- Mention any constraints or requirements

### 3. Review and Understand
- Never copy AI code without understanding it
- Ask for explanations of complex logic
- Test the code before accepting it

### 4. Iterate and Refine
- Use follow-up questions to improve the code
- Ask for alternative implementations
- Request code reviews and suggestions

### 5. Document Your Process
- Keep detailed notes in this log
- Explain your decision-making process
- Track what works and what doesn't

## Common AI Collaboration Patterns

### Code Generation
- Initial implementation of classes/functions
- Boilerplate code creation
- Test case generation

### Code Review
- Ask AI to review your code for issues
- Request suggestions for improvements
- Get feedback on code structure

### Problem Solving
- Debugging help
- Algorithm suggestions
- Architecture advice

### Learning and Explanation
- Ask for explanations of complex concepts
- Request examples of design patterns
- Get guidance on best practices

## Reflection Questions

As you work through the project, consider these questions:

1. **What types of tasks did AI help with most effectively?**
2. **Where did you need to make the most modifications to AI suggestions?**
3. **What patterns did you notice in AI strengths and weaknesses?**
4. **How did your prompting technique improve over time?**
5. **What would you do differently in future AI collaborations?**

## Summary Statistics

At the end of your project, fill out these statistics:

- **Total AI interactions:** 49 prompts, recorded in the 15 entries above (2026-12-01 and 2026-12-02). Short follow-ups such as "commit and push" are not counted.
- **Lines of AI-generated code used:** about 3,150: all the Python in the repository (1,093 production and 2,065 test lines) except the starter's `__init__.py` files and 3 lines of its `main.py`. Claude Code wrote it from my prompts; I reviewed it and decided what to keep.
- **Lines of AI-generated code modified:** at least 213 lines of AI-written Python changed or removed in a later commit (`git log --numstat`): 103 in the move to English, 65 in the global review of step 8, 32 in the checklist passes and 13 in other steps. Fixes made inside a step before its commit, such as those of each prompt D, are not counted, so the real number is higher.
- **Most helpful AI interaction:** prompt A of step 3. Before writing tests, the AI showed that my adaptive rule could never change the order of the cards, and the rule I chose instead ("pending until 2 correct answers") is now pinned by a test.
- **Most challenging AI interaction:** the architecture plan of step 1. Asked not to write code yet, the AI wrote every module with names of its own; I had it reverted and made `docs/architecture.md` the source of truth for every later step.
- **Biggest lesson learned:** ask for evidence, not claims. A test I never saw fail, a "verified" README recipe and a log entry saying no invisible character was left were all wrong until a tool or a run checked them.

---

**Note:** This log is a required component of your final project report. Be thorough and honest in your documentation to demonstrate your learning process and AI collaboration skills.