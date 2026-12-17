# Implementation Plan - EPMCDMETST-80527

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80527
- Summary: Console app: prompt for number and print its square with validation
- Source of truth: Jira description, acceptance criteria (AC-01..AC-08), clarifications Q-001..Q-005, assumptions A1..A2.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python 3.12+ console app runnable via `python app.py` on Windows 10/11.
- Prompt for input; trim leading/trailing spaces; accept integers and decimals (dot separator) including negatives.
- Valid input: compute square; print exactly `Square: <result>`; then exit.
- Invalid input (empty after trim or non-numeric): print exactly `Error: please enter a number.` and re-prompt.
- Ctrl+C exits quietly (no stack trace; no required output).
- Repo files: `app.py`, `square.py` (`parse_number(text)`, `square(n)`, `format_result(n)`), `tests/test_square.py` (pytest), `requirements.txt` (pytest), `README.md`.

Out of scope:
- GUI, database, packaging/distribution, other math operations.
- Any guarantees beyond Python 3.12+ and Windows 10/11.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications):
- D1: Platform/runtime: Windows 10/11, Python 3.12+, run via `python app.py`.
- D2: Input rules: trim spaces; accept whole numbers and decimals; negatives allowed; dot decimal separator; empty or non-numeric is invalid.
- D3: Control flow: after printing `Square: <result>`, the app ends.
- D4: Output strings must match exactly:
  - Success: `Square: <result>`
  - Error: `Error: please enter a number.` then re-prompt
  - Ctrl+C exits quietly (no stack trace).
- D5: Formatting: whole-number results must not include trailing `.0`.

Assumptions (from Jira):
- A1: Scientific notation (e.g., `1e3`) is not required/supported unless naturally accepted by chosen parsing; only dot-decimal forms are required.
- A2: Prompt text is unspecified and not validated; only output lines are strictly asserted.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T01 | Repo review: identify existing structure, test/CI conventions, Python tooling | - | S | AC-08 |
| T02 | Design `square.py` API: `parse_number`, `square`, `format_result`; define parsing/format rules aligned to AC and assumptions | T01 | S | AC-01, AC-02, AC-03, AC-06 |
| T03 | Implement `square.py` with robust trimming and numeric validation; ensure formatting removes trailing `.0` for whole-number results | T02 | M | AC-01, AC-02, AC-03, AC-06 |
| T04 | Implement `app.py`: input loop, call `parse_number`/`square`/`format_result`, exact output strings, exit after success, handle Ctrl+C quietly | T03 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07 |
| T05 | Add `requirements.txt` with pytest (pinning per repo standards) | T01 | S | AC-08 |
| T06 | Create pytest suite `tests/test_square.py`: unit tests for parsing/formatting and behavior-driven tests for AC examples; include invalid inputs and whitespace | T03 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-08 |
| T07 | Add CLI-level tests for `app.py` (if feasible): simulate stdin/stdout; validate exact output; include Ctrl+C handling strategy | T04, T06 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08 |
| T08 | Write `README.md`: how to run `python app.py`, install deps, run tests, and expected outputs/examples | T04, T05, T06 | S | AC-08 |
| T09 | CI/quality check: run `pytest`; ensure no extra output; ensure exact strings; ensure Python 3.12 compatibility | T04, T06, T07 | S | AC-08 |

## 5. Build Order
1. T01: Repo review (tests/CI conventions).
2. T02: Define square module contract (parse/format).
3. T03: Implement `square.py`.
4. T04: Implement `app.py` loop and Ctrl+C handling.
5. T05: Add requirements.
6. T06: Unit tests for `square.py` and AC examples.
7. T07: CLI-level tests for `app.py` as supported by repo tooling.
8. T08: README.
9. T09: Final local/CI verification.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- All acceptance criteria AC-01..AC-08 satisfied with exact output matching.
- Tests:
  - AC-01: test integer input with optional surrounding spaces produces `Square: 16`.
  - AC-02: test decimal input `1.5` produces `Square: 2.25`.
  - AC-03: test negative input `-3` produces `Square: 9`.
  - AC-04: test empty/whitespace-only input prints error and re-prompts (loop behavior).
  - AC-05: test non-numeric input prints error and re-prompts.
  - AC-06: test `2.0` prints `Square: 4` (no `.0`).
  - AC-07: test Ctrl+C exits without stack trace (and without required extra output).
  - AC-08: ensure required files exist; `pip install -r requirements.txt` then `pytest` passes.
- Code style: keep I/O in `app.py`; pure functions in `square.py` for testability.
- CI green (if CI present) and no new lint/test failures.
- Review: plan for exact string matching; no additional printing beyond requirements.

## 7. Risks & Mitigations
- R1: Floating point formatting quirks (e.g., 0.1 squared) may yield long representations.
  - Mitigation: Use Decimal parsing and arithmetic (or explicit quantization) if repo guidance permits; otherwise constrain tests to specified examples and implement `format_result` to strip trailing `.0` and avoid scientific notation for common cases.
- R2: Ctrl+C behavior differs depending on test harness.
  - Mitigation: Catch `KeyboardInterrupt` at top-level in `app.py` and exit without printing; in tests, simulate `KeyboardInterrupt` by patching `input()`.
- R3: Unclear support for scientific notation and edge numeric forms.
  - Mitigation: Align with A1 and only guarantee dot-decimal forms; document in README.
- R4: Exact output requirements can be broken by extra whitespace/newlines.
  - Mitigation: Centralize output formatting and assert exact strings in tests.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- `square.py`:
  - `parse_number(text)`: trim; validate numeric per D2; return a numeric type.
  - `square(n)`: return n*n.
  - `format_result(n)`: stringify result; ensure whole-number results have no trailing `.0`.
- `app.py`:
  - Prompt loop using `input()`.
  - On invalid input: print exact error line and continue.
  - On valid: compute, print exact `Square: <result>`, exit.
  - Catch `KeyboardInterrupt` and exit quietly.
- Tests and docs per AC-08.

Key decisions to honor:
- Exact output strings per D4.
- Exit after first valid calculation per D3.
- No trailing `.0` per D5.

Open questions (do not block; proceed with assumptions):
- OQ1: Whether to explicitly support scientific notation; proceed per A1 (not required).
- OQ2: Preferred numeric type (float vs Decimal). Choose based on repo standards; ensure AC examples pass and formatting rule holds.

Recommended order:
- Implement `square.py` first for unit-testability (T02-T03), then wire into `app.py` (T04), then tests/README (T06-T08).
