# AI-Assisted Development Project Report

**Student Name:** Ariel Sobocki  
**Project Title:** Flashcard Quizzer  
**Date:** 2026-12-02

## Executive Summary

I built Flashcard Quizzer, a Python 3.10 CLI that loads decks from JSON and quizzes in three modes: sequential, random and adaptive, which repeats the missed cards.

I worked with Claude Code in TDD cycles, and I decided which findings from each review were applied. Every step is recorded in `docs/ai_edit_log.md`.

## Project Overview

### Problem Statement

Reviewing technical vocabulary with flashcards is repetitive; the app automates the review and flags what needs to be studied again.

### Solution Approach

I fixed the signatures in `docs/architecture.md` before writing any code, so the tests had a stable interface. I only use the standard library.

### Final Features

- [x] Decks loaded as a list or as `{"cards": [...]}`, with validation and clear messages
- [x] Sequential, random and adaptive modes
- [x] A summary that is always shown, and a detailed table with `--stats`
- [x] Colors, and quitting with `exit`, Ctrl+C or Ctrl+D without tracebacks
- [x] My own `server_acronyms.json` deck and a README verified command by command

## AI Collaboration Experience

### AI Tools Used

- [x] Claude (Claude Code)

### Collaboration Workflow

1. Each step followed four prompts: **A (RED)** tests only, which had to fail for the right reason; **B (GREEN)** the minimal code, without touching `tests/`; **C (REVIEW)** a review with the checklist and a table of findings, without changing anything; **D (FIX)** only the findings I approved, each bug first written as a failing test.
2. Between B and C I read the code and tried it by hand.
3. In prompt D I rejected findings in writing, citing the checklist (for example, for overcomplication).
4. The guide asked to run prompt C in a new session, so the AI would not approve its own code. I only did that in step 3; in the others I ran it in the same session. I noted it in the log each time but did not fix it, and it is the first thing I would change.

### Most Valuable AI Interactions

#### Example 1: The adaptive mode algorithm

**Context:** My original rule was "missed cards come back, most missed first".
**AI Prompt:** Prompt A of step 3, which asked to test that priority.
**AI Response:** Before writing tests, the AI showed that with my rule all the pending cards in a round have the same number of misses, so the priority never changes the order. It proposed two algorithms.
**Your Changes:** I chose "pending until 2 correct answers": getting a card right once after missing it may be luck.
**Outcome:** A test pins the exact sequence `[q1, q2, q3, q1, q2, q2, q1]`, where the most missed card comes first even though it is later in the deck.

#### Example 2: The mutation test

**Context:** In step 7 I had 100% coverage, but that does not prove the tests catch errors.
**AI Prompt:** Break the code in four places and check that some test fails.
**AI Response:** All four were caught. In one, the AI noticed the test was failing because of a `KeyError` and not because of the validation, and built a "silent" mutant to check the real reason.
**Your Changes:** I parametrized `test_load_missing_required_field` for `front` and `back`, with `match=` on the message, because removing the `front` validation did not make it fail.
**Outcome:** I learned that why a test fails matters, not only that it fails.

#### Example 3: The global review

**Context:** In step 8 I asked whether a new mode needed anything beyond a file and `register`.
**AI Response:** The AI tried it: it also needed an import in `main.py` and a manual edit of the `--help` text.
**Outcome:** `--help` is now built from the mode registry, and the README has the complete recipe.

### Challenges with AI Collaboration

- **Doing more than asked:** in step 1, with "don't write the code yet", the AI wrote every module with names of its own. I reverted them, because with the code already written TDD lost its point.
- **Unverified claims:** it proposed `exclude_lines`, which wiped out coverage's default exclusions, and claimed a `TYPE_CHECKING` block was gone when it was still there. It corrected itself when it ran the tools again.
- **Documentation:** the README "looked fine", but the recipe for adding a mode left a test red and isort failing. We only saw it when applying it in a clean copy.

As a strength, it found unusual cases when I asked for them (a JSON nested 100,000 levels deep, Ctrl+C during loading) and flagged the decisions it made without a specification.

## Software Engineering Practices

### Code Quality Measures

- [x] Code formatting (black, isort with `profile = black`)
- [x] Linting (flake8, mypy with `disallow_untyped_defs`, bandit)
- [x] Type hints
- [x] Documentation/comments
- [x] Error handling: specific exceptions, chained with `from err`

### Testing Strategy

Unit tests per module, three integration tests with the real modules, and manual mutation testing: 203 tests and 100% line and branch coverage. I did not add tests that only raised the percentage; the only uncovered line was excluded and justified in `.coveragerc`.

### Design Patterns Used

- **Strategy (`QuizMode`):** the three modes solve the same task (choosing the next card) with different algorithms. The engine only knows `next_card` and `record_result`, so a new mode does not touch it.
- **Factory (`QuizModeFactory`):** turns the `-m` text into a mode without an `if/elif` chain. I used a registry with `register` to follow the open/closed principle; I discarded metaclasses or decorators as overengineering.
- **Observer (`QuizObserver`):** the engine announces events and does not know who shows or counts them. This let me test the engine with a spy observer, without capturing the console. `SessionStats` and `ConsoleUI` are observers.

### Code Structure and Organization

Eight modules with one responsibility each. Only `ui.py` and `main.py` use the console. In step 8 I moved `QuizObserver` to `observers.py`, which removed an import inside a constructor.

## Technical Challenges and Solutions

### Challenge 1: The ambiguous `--stats` requirement

**Problem:** The specification asks to always show the total, the percentage and the missed terms, and also asks for a `--stats` flag without saying what it does. If the table appeared only with the flag, the command in the "Definition of done" would not show what is required; if it always appeared, the flag would do nothing.
**Solution:** The compact summary is always shown, and `--stats` replaces it with the table that adds correct and incorrect answers. It follows the CLI convention (short output and a flag for detail), and both views come from the same `SessionStats`.
**AI Involvement:** None in the decision: I fixed it in the decision table before asking for code, so the AI would not choose an interpretation for me.
**Lessons Learned:** With an ambiguous requirement, it pays to write down the interpretation and its reasoning before the first prompt.

### Challenge 2: A test that proved nothing

**Problem:** The `NO_COLOR` test passed because `capsys` is never a terminal, not because the code respected the variable.
**Solution:** We fixed the fixture, and when I removed the condition from the code on purpose, the test failed.
**AI Involvement:** The AI caught it in the review and asked for permission before touching `tests/`.
**Lessons Learned:** A green test proves nothing if I never saw it fail.

## Code Quality Analysis

### Metrics

- Lines of code: 1,093 production and 2,071 test
- Test coverage: 100% (382 statements and 94 branches)
- Number of functions/classes: 65 definitions, 11 of them classes
- Linting score: flake8, mypy, bandit, black and isort with no warnings

### Self-Assessment

- **Code Readability:** 5. Clear names and docstrings everywhere, and the code, messages and docs are now in a single language.
- **Code Maintainability:** 5. A new mode is a file, `register` and an import, and the README explains it step by step.
- **Test Quality:** 4. Full coverage validated with mutation testing, but the mutation testing was manual and covered few cases.
- **Documentation:** 4. A verified README and a detailed log.

## Learning Outcomes

### Technical Skills Developed

TDD, design patterns applied to a concrete problem, branch coverage and mutation testing.

### AI Collaboration Skills

"Don't do X" is not enough: you have to say which files it may touch. Asking it to name the untested cases and to verify each hypothesis produced the best findings.

### Software Engineering Insights

The integration problems only showed up in the global review.

## Reflection

### What Worked Well

The RED → GREEN → REVIEW → FIX cycle and rejecting findings with a reason. I am proud that every fixed bug has a test that failed first.

### What Could Be Improved

Always running the review in a new session, and testing by hand earlier, because `-m Adaptive` being rejected or the "1 preguntas" plural bug (from when the messages were in Spanish) showed up while playing, not in the tests.

### Future Enhancements

Spaced repetition with progress saved between sessions, and automated mutation testing.

## Conclusion

I started out thinking the AI would write and I would review. I ended up seeing that my job was to fix the decisions, ask for evidence instead of claims, and say no with good reasons. I will keep using TDD and the review checklist.

## Appendices

### Appendix A: AI Interaction Log

See `docs/ai_edit_log.md`; the key entries are the architecture plan, Strategy, interface and CLI, and integration.

### Appendix B: Code Statistics

`python -m pytest --cov=. --cov-branch`: 203 passed, 100%.
