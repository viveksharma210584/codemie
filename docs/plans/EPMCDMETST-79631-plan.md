# Implementation Plan - EPMCDMETST-79631

## 1. Inputs & Traceability
- Jira: EPMCDMETST-79631
- Summary: Python console app to reverse user-entered text with validation, tests, and README
- Source of truth: Jira description, acceptance criteria (AC-01..AC-06), clarifications Q-001..Q-005, assumptions A1..A2.

## 2. Scope Summary
In scope
- Console app runnable via `python app.py` on Windows 10/11 with Python 3.12+.
- Prompt for user input; validation trims leading/trailing whitespace.
- On blank input (empty or whitespace-only): print exactly `Error: please enter a word.` and prompt again, no retry limit.
- On valid input: reverse character-by-character (preserve internal spaces/symbols), print exactly `Reversed: <text>`, then exit.
- Ctrl+C during prompt exits quietly (no stack trace).
- Code structure: `app.py` (I/O loop), `reverser.py` (`is_blank`, `reverse_text`).
- Unit tests using pytest in `tests/test_reverser.py`.
- `requirements.txt` includes pytest.
- `README.md` explains install/run/test.

Out of scope
- GUI, database, packaging/distribution, file-based input.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications)
- Windows 10/11 + Python 3.12+; run with `python app.py`. (Q-001)
- Any text accepted; trim only for validation; internal spaces kept and reversed as characters. (Q-002)
- Exit after printing a valid reversed result. (Q-003)
- Error/output strings must match exactly; Ctrl+C exits quietly; unlimited retries. (Q-004)
- Required repo layout/files: app.py, reverser.py, tests/test_reverser.py, requirements.txt, README.md. (Q-005)

Assumptions (from Jira)
- A1: Prompt text is not specified; any reasonable prompt is acceptable as long as the required error/output strings match exactly.
- A2: `reverse_text(text)` reverses the original input string (not trimmed), while `is_blank(text)` determines blankness after trimming.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Create `reverser.py` with `is_blank(text)` (trim-based) and `reverse_text(text)` (character reverse, preserve internal spaces/symbols) | - | S | AC-03, AC-05 |
| T-02 | Create `app.py` console flow: prompt in a loop, validate via `is_blank`, error message + re-prompt, on valid input print `Reversed: <text>` and exit | T-01 | S | AC-01, AC-02, AC-03 |
| T-03 | Handle Ctrl+C quietly in `app.py` (catch KeyboardInterrupt; exit without stack trace) | T-02 | S | AC-04 |
| T-04 | Add pytest unit tests for `is_blank` and `reverse_text` in `tests/test_reverser.py` (empty/whitespace, non-blank, letters, symbols, internal spaces) | T-01 | S | AC-05, AC-03 |
| T-05 | Add `requirements.txt` with pytest version compatible with Python 3.12+ | - | S | AC-06 |
| T-06 | Add `README.md` with prerequisites, setup, run instructions (`python app.py`), and test instructions (`pip install -r requirements.txt`, `pytest`) | T-02, T-04, T-05 | S | AC-06 |
| T-07 | Optional smoke test (manual) on Windows terminal: blank input retry, valid input exit, Ctrl+C behavior | T-02, T-03 | S | AC-01, AC-02, AC-04 |

## 5. Build Order
1. T-01 core logic module (`reverser.py`).
2. T-04 unit tests for core logic (fast feedback).
3. T-02 app I/O loop (uses core logic).
4. T-03 Ctrl+C quiet exit behavior.
5. T-05 dependencies (`requirements.txt`).
6. T-06 documentation (`README.md`).
7. T-07 manual smoke checks.

## 6. Quality & Definition of Done
- AC-01: Manual check that a non-blank input prints exactly `Reversed: <reversed>` and exits immediately after printing.
- AC-02: Manual check that blank/whitespace-only input prints exactly `Error: please enter a word.` and re-prompts until valid input.
- AC-03: Unit tests cover representative inputs with internal spaces and symbols (e.g., `a b!` -> `!b a`); ensure reverse is character-based.
- AC-04: Manual check Ctrl+C at prompt exits without stack trace output.
- AC-05: `pytest` passes; tests include is_blank true/false cases and reverse_text outputs.
- AC-06: `requirements.txt` present; README enables a fresh developer to install deps, run app, and run tests.
- CI (if configured): all checks green; no lint/test regressions.
- Code review: verify exact output strings and no extra output; confirm Windows/Python 3.12+ compatibility.

## 7. Risks & Mitigations
- Risk: Output mismatch due to extra whitespace/newlines or differing capitalization.
  Mitigation: Hardcode exact required strings; avoid additional logging; add review checklist for exact strings.
- Risk: Misinterpreting what gets reversed (trimmed vs original).
  Mitigation: Follow assumption A2; unit tests include leading/trailing spaces case to confirm behavior.
- Risk: Ctrl+C prints stack trace by default.
  Mitigation: Catch `KeyboardInterrupt` in the input loop and exit cleanly.
- Risk: Environment issues on Windows (encoding, console behavior).
  Mitigation: Use basic `input()` and `print()` only; keep dependencies minimal (pytest only).

## 8. Handoff to Design/Development
What to build
- `reverser.py`:
  - `is_blank(text)`: returns True if `text` is None or `text.strip()` is empty.
  - `reverse_text(text)`: returns `text[::-1]` (character-based reversal). Do not trim before reversing.
- `app.py`:
  - Loop: prompt for input, if blank print `Error: please enter a word.` and continue.
  - If valid: compute reversed via `reverse_text` and print `Reversed: <text>` then exit.
  - Wrap prompt loop to handle Ctrl+C (KeyboardInterrupt) and exit quietly.
- Tests:
  - `tests/test_reverser.py` for `is_blank` and `reverse_text` per AC-05.
- Docs:
  - `requirements.txt` includes pytest.
  - `README.md` includes run/test steps.

Key decisions to follow
- Windows 10/11, Python 3.12+.
- Validation trims only for blank detection; reversal uses original input.
- Exact user-visible strings must match Jira.

Open questions
- None. (Prompt text is intentionally unspecified per A1; choose a simple prompt like `Enter text: `.)

Recommended implementation order
- Implement `reverser.py` and tests first, then the console app loop, then documentation and manual smoke checks.
