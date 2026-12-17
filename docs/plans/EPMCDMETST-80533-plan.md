# Implementation Plan - EPMCDMETST-80533

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80533
- Summary: CLI app to square a user-entered number with validation and formatted output
- Source of truth: Jira description, acceptance criteria AC-01..AC-07, clarifications Q-001..Q-005, assumptions A1..A3.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Windows 10/11 command line execution via `python app.py` on Python 3.12+.
- Read user input in a loop, trim spaces.
- Parse whole numbers and decimals using dot as decimal separator; allow negatives.
- If input is valid: output exactly `Square: <result>` and terminate.
- If input is empty or non-numeric: output exactly `Error: please enter a number.` and prompt again.
- Ctrl+C exits quietly (no extra output).
- Provide files: app.py, square.py (parse_number(text), square(n), format_result(n)), tests/test_square.py (pytest), requirements.txt (pytest), README.md.

Out of scope:
- GUI, database, packaging/distribution, other math operations.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (clarifications captured in Jira):
- D1: Platform is Windows 10/11, Python 3.12+, launched via `python app.py`. (Q-002)
- D2: Input validation: trim spaces; accept integers/decimals with '.'; accept negatives; reject empty and non-numeric. (Q-003)
- D3: Output format: exactly `Square: <result>`; whole number results must not include trailing `.0`; on invalid input print exactly `Error: please enter a number.` and reprompt; Ctrl+C exits quietly. (Q-004)
- D4: Required repository files include app.py, square.py, tests/test_square.py, requirements.txt, README.md; out of scope items excluded. (Q-005)

Assumptions (from Jira):
- A1: No additional prompt text is required/validated besides the specified success/error output lines.
- A2: Number parsing uses `.` as the only decimal separator; commas are non-numeric.
- A3: Scientific notation (e.g., 1e3) is not required unless naturally supported by the chosen parser; tests will follow specified examples and rules.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| T1 | Repo scaffolding: add requirements.txt (pytest), add README.md with run/test instructions | None | S | AC-07 |
| T2 | Implement square.py: parse_number(text) with trimming and strict numeric rules; square(n) pure function; format_result(n) removing trailing .0 for whole-number results | None | M | AC-05, AC-07 |
| T3 | Implement app.py CLI loop: read input, call parse_number/square/format_result; print exact success/error lines; exit on success; handle KeyboardInterrupt to exit quietly | T2 | M | AC-01, AC-02, AC-03, AC-04, AC-06 |
| T4 | Unit tests for square.py functions (parse_number valid/invalid, square correctness, format_result formatting) | T2 | M | AC-05, AC-07 |
| T5 | CLI behavior tests (pytest) using subprocess: valid integer/decimal/negative; invalid then valid; Ctrl+C quiet exit | T1,T3 | L | AC-01, AC-02, AC-03, AC-04, AC-06, AC-07 |
| T6 | CI/local quality pass: run `pip install -r requirements.txt` and `pytest`; ensure outputs match exactly and no extra prompts | T4,T5 | S | AC-07 |

## 5. Build Order
1. T1 Repo scaffolding (requirements.txt, README.md)
2. T2 square.py core functions
3. T4 Unit tests for square.py
4. T3 app.py CLI wiring + Ctrl+C handling
5. T5 End-to-end CLI tests via subprocess
6. T6 Final verification: pytest green and output exactness

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- All acceptance criteria AC-01..AC-07 satisfied.
- Tests:
  - AC-01/02/03: subprocess tests validate exact stdout `Square: ...` and process terminates after one valid entry.
  - AC-04: subprocess test provides invalid input then valid input; verifies exact error line then exact success line.
  - AC-05: unit tests for format_result verify whole results render without `.0`.
  - AC-06: subprocess test sends SIGINT (Ctrl+C) and asserts no additional output and non-error termination behavior.
  - AC-07: `pip install -r requirements.txt` then `pytest` passes.
- Static checks: keep functions pure where possible; no unused files; deterministic tests.
- Review: verify exact strings (including punctuation) and no extra prompt text (A1).

## 7. Risks & Mitigations
- R1: Ambiguity in numeric parsing (e.g., scientific notation, leading +, multiple dots).
  - Mitigation: implement strict parsing per D2/A2; add tests for explicitly invalid examples (empty, spaces, letters, commas) and document any supported extras.
- R2: Floating point formatting issues (e.g., 0.1 squared) yielding representation artifacts.
  - Mitigation: format_result should use a stable representation for typical inputs; keep tests to specified examples and whole-number detection via integer check.
- R3: Subprocess tests flaky on Windows due to newline handling or buffering.
  - Mitigation: use text mode, explicit input with trailing newline, and capture_output; avoid reliance on prompts.
- R4: Ctrl+C simulation differs across platforms.
  - Mitigation: in tests, prefer sending SIGINT where available; on Windows, use subprocess send_signal(signal.CTRL_C_EVENT) with appropriate creation flags, or mark test conditional and keep unit coverage for KeyboardInterrupt handling.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- square.py with:
  - parse_number(text): strip whitespace; validate numeric with optional leading '-' and optional fractional part using '.'; reject empty/non-numeric.
  - square(n): return n*n.
  - format_result(n): convert numeric result to string; if whole number, no trailing .0.
- app.py:
  - Loop reading stdin; on valid parse: compute square, print exactly `Square: <result>`, exit.
  - On invalid: print exactly `Error: please enter a number.` and continue.
  - Handle KeyboardInterrupt to exit without printing.
- tests/test_square.py:
  - Unit tests for parse_number/square/format_result.
  - CLI tests for interactive loop behavior and Ctrl+C.
- requirements.txt: include pytest.
- README.md: how to run `python app.py` and how to run tests.

Key decisions to follow:
- Exact output strings must match Jira (including punctuation/case).
- No additional prompt text beyond specified output lines (A1).
- Decimal separator is '.' only; commas invalid (A2).

Open Questions (do not block plan; document for implementer):
- OQ1: Should inputs like `+3`, `3.`, `.5`, or scientific notation `1e3` be treated as valid or invalid? (A3 suggests not required; decide and test accordingly.)
- OQ2: Desired behavior for very large numbers/precision (float vs Decimal) is unspecified; implement simplest approach consistent with examples.
- OQ3: Ctrl+C test strategy on Windows may require conditional logic; confirm acceptable approach in CI environment.

Recommended order:
- Implement square.py and unit tests first (T2, T4), then wire app.py (T3), then add subprocess CLI tests (T5), then finalize docs and verification (T1, T6).
