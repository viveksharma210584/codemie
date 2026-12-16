# Implementation Plan - EPMCDMETST-79951

## 1. Inputs & Traceability
- Jira key: EPMCDMETST-79951
- Summary: CLI app to determine whether a given year is a leap year (with validation and retries)
- Source of truth: Jira description, acceptance criteria (AC-01..AC-07), clarifications table, and assumptions.

Acceptance criteria referenced in this plan:
- AC-01: Valid leap year prints exactly "Leap year" and ends.
- AC-02: Valid non-leap year prints exactly "Not a leap year" and ends.
- AC-03: Trims leading/trailing spaces and evaluates correctly.
- AC-04: Invalid input prints exactly "Error: please enter a valid year." and prompts again with no retry limit.
- AC-05: Whole number outside 1..9999 is invalid (same error + retry).
- AC-06: Ctrl+C exits without printing additional output.
- AC-07: pytest unit tests for is_leap with examples 2000/1900/2024/2023.

## 2. Scope Summary
In scope:
- Windows 10/11 CLI Python app runnable via: python app.py
- Input loop that retries until valid year or Ctrl+C
- Validation: trim spaces; accept whole numbers 1..9999 only; reject empty, letters, decimals, 0, negatives
- Leap year logic: divisible by 4, except centuries unless divisible by 400
- Exact output strings:
  - Success: "Leap year" or "Not a leap year" then exit
  - Error: "Error: please enter a valid year." then prompt again
- Required structure/files: app.py, leap.py, tests/test_leap.py, requirements.txt, README.md

Out of scope (per Jira):
- GUI, database, packaging/distribution, date libraries

## 3. Decisions (from Clarifications) and Assumptions
Decisions confirmed by Jira clarifications:
- Platform/runtime: Windows 10/11, Python 3.12+, run with python app.py (Q-002)
- Input rules and retry behavior: trim, whole numbers 1..9999 only, invalid inputs cause exact error message and reprompt with no retry limit (Q-003, Q-004)
- Ctrl+C exits quietly (Q-004)
- File structure requirements (Q-005)

Assumptions (from Jira):
- A1: Persona/replacement text for an unspecified placeholder was not provided; treat as generic Windows command-line Python user.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| WBS-01 | Create leap.py with parse_year(text) that trims, validates whole number, range 1..9999, and returns int or raises a defined exception/value | None | S | AC-03, AC-04, AC-05 |
| WBS-02 | Implement is_leap(year) using rule: divisible by 4, except centuries unless divisible by 400 | None | S | AC-01, AC-02, AC-07 |
| WBS-03 | Implement app.py I/O loop: prompt, read input, call parse_year + is_leap, print exact success strings then exit; on invalid input print exact error and continue; handle KeyboardInterrupt (Ctrl+C) to exit silently | WBS-01, WBS-02 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| WBS-04 | Add pytest unit tests in tests/test_leap.py covering is_leap examples: 2000 true, 1900 false, 2024 true, 2023 false; add parsing tests for trimming/invalid/range as needed for confidence | WBS-01, WBS-02 | M | AC-03, AC-04, AC-05, AC-07 |
| WBS-05 | Add requirements.txt with pytest entry and README.md documenting run instructions (python app.py) and how to run tests (pytest) and input rules/output strings | WBS-03, WBS-04 | S | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07 |
| WBS-06 | Run local checks: pytest passes; verify manual CLI behavior for sample inputs and Ctrl+C; ensure exact output strings | WBS-03, WBS-04, WBS-05 | S | AC-01..AC-07 |

## 5. Build Order
1. WBS-02: is_leap(year)
2. WBS-01: parse_year(text)
3. WBS-04: unit tests for is_leap (and parse_year validations as needed)
4. WBS-03: app.py loop with exact outputs and Ctrl+C handling
5. WBS-05: requirements.txt and README.md
6. WBS-06: final verification (pytest + manual CLI samples)

## 6. Quality & Definition of Done
Testing per AC:
- AC-01/AC-02: manual run with 2000/2024 and 1900/2023; optionally add integration-style test via subprocess if stable in repo, but unit tests required at minimum.
- AC-03: parse_year unit test that " 2024 " parses to 2024; manual app run with spaces.
- AC-04/AC-05: parse_year unit tests for "", "abc", "2024.0", "0", "-1", "10000" raising/returning invalid; manual app run confirms exact error string and reprompt.
- AC-06: manual Ctrl+C during prompt yields no additional output (no error line, no traceback).
- AC-07: pytest tests for is_leap with required examples.

Definition of done:
- Repository contains files with required names and functions.
- All acceptance criteria met, including exact output strings.
- pytest passes in CI/local.
- Code is readable, small, and uses no date libraries.

## 7. Risks & Mitigations
- Risk: Exact output strings mismatch (case, punctuation, whitespace, newline).
  - Mitigation: Centralize messages as constants and assert exact equality in tests where applicable.
- Risk: Ctrl+C prints traceback on KeyboardInterrupt.
  - Mitigation: Catch KeyboardInterrupt in app.py and exit cleanly without prints.
- Risk: Parsing edge cases (leading/trailing spaces, plus sign, internal spaces, very large integers).
  - Mitigation: Strip whitespace, reject non-digit patterns, enforce range after int conversion.

## 8. Handoff to Design/Development
What to build:
- A small Python CLI program:
  - leap.py: parse_year(text) and is_leap(year)
  - app.py: input loop that uses these functions and prints exact required messages
  - tests/test_leap.py: pytest unit tests covering is_leap examples and key parsing rules
  - requirements.txt: pytest
  - README.md: usage and test instructions

Key decisions to follow:
- Accept only whole numbers 1..9999 after trimming spaces.
- On invalid input, print exactly: Error: please enter a valid year. and reprompt forever.
- On success, print exactly: Leap year OR Not a leap year then exit.
- Ctrl+C exits quietly (no additional output).

Open questions (do not block implementation, but track):
- Q-001 remains unanswered in Jira (placeholder replacement text/persona). No functional impact given current story; proceed with generic CLI user.

Recommended implementation order:
- Implement and test is_leap first, then parse_year, then app.py loop, then docs and final verification.
