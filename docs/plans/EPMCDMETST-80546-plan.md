# Implementation Plan - EPMCDMETST-80546

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80546
- Summary: Console app: uppercase a sentence with validation, tests, and README
- Source of truth: Jira description, acceptance criteria AC-01..AC-07, clarifications Q-001..Q-005, assumption A1.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app runnable on Windows 10/11 with Python 3.12+ via `python app.py`.
- Read a sentence from stdin, trim leading/trailing spaces.
- If trimmed input is blank: print `Error: please enter a sentence.` and re-prompt.
- If trimmed input is non-blank: print `Upper: <TEXT>` where `<TEXT>` is trimmed input uppercased, then exit.
- Ctrl+C exits quietly (no extra output).
- Module structure: `upper.py` with `to_upper(text)` and `is_blank(text)`.
- Pytest tests in `tests/test_upper.py`.
- `requirements.txt` listing `pytest`.
- `README.md` with run and test instructions.

Out of scope:
- GUI, database, packaging/distribution, other text transformations.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (clarifications):
- D1 (Q-001): Target platform is Windows 10/11 and Python 3.12+. Run with `python app.py`.
- D2 (Q-002): Trim leading/trailing spaces; whitespace-only after trim is invalid; keep inner spaces/symbols/digits.
- D3 (Q-003): Output must match exactly:
  - Success: `Upper: <TEXT>`
  - Error: `Error: please enter a sentence.`
  App ends after success; Ctrl+C exits quietly.
- D4 (Q-005): App exits after printing success line.

Assumptions:
- A1: No specific prompt string is required and tests will not assert prompt text.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|----------|
| T1 | Create `upper.py` with `is_blank(text)` (trim + blank check) and `to_upper(text)` (trim + uppercase) | - | S | AC-02, AC-03, AC-04, AC-06 |
| T2 | Create `app.py` console loop: read input, validate, print exact messages, re-prompt on blank, exit on success, handle KeyboardInterrupt (Ctrl+C) quietly | T1 | M | AC-01, AC-02, AC-03, AC-04, AC-05 |
| T3 | Add pytest suite `tests/test_upper.py` to validate `is_blank` and `to_upper` behavior, including whitespace-only and preservation of non-letter chars | T1 | M | AC-06 |
| T4 | Add `requirements.txt` with `pytest` pin policy as per repo conventions (if none, unpinned `pytest`) | - | S | AC-07 |
| T5 | Add `README.md` with prerequisites (Python 3.12+), how to run (`python app.py`) and test (`pip install -r requirements.txt`, `pytest`) | T2, T3, T4 | S | AC-07 |
| T6 | Lightweight manual verification on Windows behavior assumptions: run app, verify output strings, re-prompt, Ctrl+C no output (document if unverified) | T2 | S | AC-01..AC-05 |

## 5. Build Order
1. T1: Implement `upper.py` helpers first (pure functions).
2. T3: Write unit tests for helpers (fast feedback).
3. T2: Implement `app.py` integrating helpers and I/O loop.
4. T4: Add `requirements.txt`.
5. T5: Add `README.md`.
6. T6: Manual verification pass.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of done:
- All acceptance criteria AC-01..AC-07 are met.
- Unit tests:
  - AC-06: `tests/test_upper.py` covers:
    - `is_blank("")`, `is_blank("   ")`, `is_blank("\t\n")` are True.
    - `is_blank("  a ")` is False.
    - `to_upper("Hello world")` -> `HELLO WORLD`.
    - `to_upper("  Hello world  ")` -> `HELLO WORLD`.
    - `to_upper("a 1! b")` -> `A 1! B`.
- Behavioral checks (may be manual or via integration-style tests if feasible without asserting prompt text):
  - AC-01..AC-04: running `python app.py` prints exact required lines.
  - AC-03: blank input prints error and continues to wait for another line.
  - AC-05: Ctrl+C exits without additional output (KeyboardInterrupt handled).
- Linting/formatting: follow existing repo conventions (if none, keep code simple and readable).
- CI pipeline (if present) is green.

## 7. Risks & Mitigations
- R1: Prompt text ambiguity could cause flaky tests if asserted.
  - Mitigation: Do not assert prompt string; only assert printed output lines.
- R2: Handling Ctrl+C without output can be tricky if exceptions are not caught.
  - Mitigation: Catch `KeyboardInterrupt` in `app.py` and exit cleanly without printing.
- R3: Windows console newline differences.
  - Mitigation: Print using standard `print(...)` and compare lines in tests using captured stdout normalized by pytest.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- `upper.py`:
  - `is_blank(text)`: return True if `text` is None or `text.strip()` is empty.
  - `to_upper(text)`: return `text.strip().upper()` (caller ensures non-blank).
- `app.py`:
  - Loop: read input, if blank print exact error line and continue, else print exact success line and exit.
  - Wrap loop to handle Ctrl+C (KeyboardInterrupt) by exiting immediately with no output.
- `tests/test_upper.py`: unit tests for `is_blank` and `to_upper` per AC-06.
- `requirements.txt`: include `pytest`.
- `README.md`: instructions to install and run.

Key decisions:
- Trim leading/trailing whitespace before validation and uppercasing.
- Output strings must match exactly as specified in Jira.
- No required prompt string (A1).

Open questions:
- None (prompt string not specified; assumed not tested).

Recommended order:
- Implement helpers -> unit tests -> app loop -> docs/deps -> quick manual run.
