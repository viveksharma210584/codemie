# Implementation Plan - EPMCDMETST-80894

## 1. Inputs & Traceability
- Jira: EPMCDMETST-80894
- Summary: Console app to determine even/odd with validation loop, tests, and README
- Source of truth: Jira description, acceptance criteria AC-01..AC-08, clarifications Q-001..Q-005, assumptions A1..A4.

## 2. Scope Summary
In scope
- Python console app under apps/even_odd runnable with: python apps/even_odd/app.py (Windows 10/11, Python 3.12+).
- Prompt for input, validate as a whole number, loop until valid.
- Output exactly "Even" or "Odd" for valid inputs.
- Output exactly "Error: please enter a whole number." for empty/invalid input and re-prompt.
- Pytest tests for decision logic and console interaction.
- README in apps/even_odd with run and test instructions.

Out of scope
- GUI/web UI.
- Non-integer numeric formats (decimals, scientific notation).
- Internationalization/localization.

## 3. Decisions (from Clarifications) and Assumptions
Decisions / Clarifications
- Q-003: On invalid input (empty or not whole number), print the error message exactly and re-prompt in a loop.

Assumptions (from Jira)
- A1 (Q-001): Whole-number parsing accepts integers with optional leading/trailing whitespace and optional leading +/-. Reject decimals (3.0), scientific notation (1e3), and non-numeric text.
- A2 (Q-002): 0 is treated as Even.
- A3 (Q-004): For valid input, print exactly "Even" or "Odd" on its own line (case-sensitive, no extra text).
- A4 (Q-005): Tests include both logic-level tests and console I/O loop tests via stdin/stdout simulation.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|---|---|---|---|---|
| T-01 | Create folder layout apps/even_odd and identify module boundaries (app.py entrypoint, helper functions, tests folder) | - | S | AC-06, AC-07, AC-08 |
| T-02 | Define input parsing and validation behavior per assumptions (strip whitespace, allow optional +/-, reject decimals/scientific) | T-01 | S | AC-03, AC-04, AC-05 |
| T-03 | Implement pure logic helper(s) (e.g., parse_whole_number, even_or_odd) with exact output strings | T-02 | S | AC-01, AC-02, AC-03, AC-04 |
| T-04 | Implement console loop in apps/even_odd/app.py: prompt, validate, error message, re-prompt, stop after valid and print result | T-03 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| T-05 | Add unit tests for parsing and even/odd logic (including whitespace, +/-, negatives, 0, invalid formats like 3.0, 1e3, abc, empty) | T-03 | M | AC-01, AC-02, AC-03, AC-04 |
| T-06 | Add console interaction tests (simulate stdin sequence invalid then valid; assert exact outputs and that it stops prompting after valid) | T-04 | M | AC-03, AC-04, AC-05, AC-06 |
| T-07 | Add README in apps/even_odd with run command and pytest instructions; document supported inputs and exact outputs | T-01 | S | AC-08 |
| T-08 | Ensure pytest discoverability from repo root (naming, paths) and CI/local run guidance; verify all tests pass | T-05, T-06 | S | AC-07 |

## 5. Build Order
1. T-01 Create folder layout and module boundaries.
2. T-02 Define and codify parsing/validation rules.
3. T-03 Implement pure helpers for parse and classification.
4. T-04 Implement console loop entrypoint.
5. T-05 Unit tests for helpers.
6. T-06 Console interaction tests.
7. T-07 README.
8. T-08 Final test run and cleanup to ensure pytest passes from repo root.

## 6. Quality & Definition of Done
Per-AC tests (minimum)
- AC-01: Test even input (e.g., "2") prints exactly "Even".
- AC-02: Test odd input (e.g., "3") prints exactly "Odd".
- AC-03: Test empty input triggers exact error message and re-prompt.
- AC-04: Test invalid inputs like "3.0" and "abc" trigger exact error message and re-prompt.
- AC-05: Test sequence invalid, invalid, valid results in errors for invalids, then correct final output and loop ends.
- AC-06: Integration test ensures running app.py starts reading input (via simulated stdin) and produces expected output.
- AC-07: All tests pass via `pytest` from repo root.
- AC-08: README exists at apps/even_odd/README.md with run and test instructions.

General DoD
- Output strings match exactly, including punctuation and casing.
- Code is compatible with Python 3.12+ and runs on Windows 10/11.
- No extra files outside apps/even_odd except the plan (this plan PR only).

## 7. Risks & Mitigations
- Risk: Input validation differs from expectations (e.g., whether to accept +/-, whitespace).
  - Mitigation: Follow explicit Jira assumptions A1 and cover edge cases in tests.
- Risk: Console tests flaky due to input()/print() usage.
  - Mitigation: Structure code so core loop can be driven by injectable input/output (or capture via pytest capsys/monkeypatch) and test deterministic sequences.
- Risk: Pytest discovery/path issues when tests are placed under apps/even_odd.
  - Mitigation: Use conventional test naming (test_*.py) and verify from repo root; document in README.

## 8. Handoff to Design/Development
What to build
- apps/even_odd/app.py: console entrypoint that loops until it reads a valid whole number, then prints exactly "Even" or "Odd".
- Helper logic: parsing/validation for whole numbers (A1) and parity classification.
- Tests: pytest unit tests for helpers and integration tests for the console loop (A4).
- Documentation: apps/even_odd/README.md with instructions.

Key decisions
- Whole number definition: optional whitespace and optional leading +/-, reject decimals and scientific notation.
- Error message and outputs must match exactly as specified.

Open questions
- None beyond Jira-stated assumptions; implement exactly per AC and assumptions.

Recommended order
- Implement helper parsing and parity logic first, then the console loop, then add unit tests and console interaction tests, then finalize README and run pytest from repo root.
