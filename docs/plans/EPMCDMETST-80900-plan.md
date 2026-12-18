# Implementation Plan - EPMCDMETST-80900

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80900
- Summary: Python console app: find maximum whole number from comma-separated input
- Source of truth: Jira description, acceptance criteria AC-01..AC-07, clarifications Q-001..Q-005, assumptions A1..A4.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app under apps/max_finder that prompts for comma-separated whole numbers.
- Parse/validate input per assumptions.
- On valid input print exactly: Max: <n>
- On invalid input (empty/whitespace-only, non-integer token, empty token) print exactly:
  Error: please enter whole numbers separated by commas.
  and re-prompt.
- Pytest tests for valid/invalid inputs.
- README in apps/max_finder with Windows 10/11 + Python 3.12+ instructions to run app and tests.

Out of scope:
- GUI/web UI.
- Floats/scientific notation.
- Alternate input sources (files/CLI args) beyond console prompt.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications):
- Q-005: If multiple values share the max, print the value only in format Max: <n>.

Assumptions (from Jira):
- A1/Q-001: Entrypoint is apps/max_finder/main.py and run via: python apps/max_finder/main.py
- A2/Q-002: Whole numbers are non-negative integers (0 and above); negatives are invalid.
- A3/Q-003: Whitespace around tokens is ignored via trimming before validation.
- A4/Q-004: Empty line, whitespace-only input, and any empty token caused by commas are invalid and re-prompt.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| T1 | Repo discovery: confirm existing test layout, pytest config, and where apps live; ensure docs/plans path exists | None | S | AC-06, AC-07 (indirect) |
| T2 | Define app behavior and interfaces: design pure function parse_and_max(input_str) and a console loop main() that re-prompts on errors; specify exact output strings | T1 | S | AC-01, AC-02, AC-03, AC-04, AC-05 |
| T3 | Implementation tasks: create apps/max_finder package/module structure and main.py entrypoint; implement parsing rules (trim, reject empty tokens, reject negatives/non-digits); compute max; print outputs exactly | T2 | M | AC-01, AC-02, AC-03, AC-04, AC-05 |
| T4 | Tests: add pytest unit tests for parser/max logic (valid single/multi, whitespace) and invalid cases (empty, whitespace-only, non-integer token, empty token) | T2 | M | AC-06 (and validates AC-01..AC-05) |
| T5 | Console loop tests: add tests that simulate re-prompting by mocking input() and capturing stdout to ensure repeated prompts and correct error message formatting | T3, T4 | M | AC-03, AC-04, AC-05, AC-06 |
| T6 | README: document Windows run command (python apps/max_finder/main.py), expected input/output examples, and how to run pytest | T3, T4 | S | AC-07 |
| T7 | CI/quality pass: run pytest locally/CI, lint (if configured), ensure deterministic behavior and exact output strings | T4, T5, T6 | S | AC-06, AC-07 |

## 5. Build Order
1. T1 Repo discovery
2. T2 Define behavior/interfaces (pure function + console loop)
3. T3 Implement app code
4. T4 Write unit tests for parsing/max
5. T5 Add console loop (re-prompt) tests
6. T6 Add README
7. T7 Run full test suite and ensure CI green

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- App located under apps/max_finder with entrypoint apps/max_finder/main.py (A1).
- Output strings match exactly:
  - Success: Max: <n>
  - Error: Error: please enter whole numbers separated by commas.
- Validation rules implemented per A2-A4.
- Tests (pytest) added and passing:
  - AC-01: valid input returns/prints correct max for single and multiple values.
  - AC-02: whitespace-trimmed inputs accepted (e.g., 1, 2,   3).
  - AC-03: empty/whitespace-only triggers error and re-prompt.
  - AC-04: non-integer token triggers error and re-prompt.
  - AC-05: empty token cases (, 1,,2 1, ,1 1,) trigger error and re-prompt.
  - AC-06: tests cover all above cases and pass under Python 3.12+.
- README present at apps/max_finder/README.md with run and test instructions for Windows 10/11.
- PR review completed and CI pipeline green.

## 7. Risks & Mitigations
- Risk: Exact console I/O formatting differs (extra spaces/newlines) causing failing checks.
  - Mitigation: Centralize output strings as constants; add stdout assertions in tests.
- Risk: Definition of "whole number" ambiguous (negatives).
  - Mitigation: Follow explicit assumption A2; document in README.
- Risk: Repo test discovery paths differ (tests folder conventions).
  - Mitigation: In T1 align tests with existing pytest configuration; place tests where pytest discovers them.
- Risk: Infinite loop during tests when re-prompting.
  - Mitigation: In tests, mock input() with a finite sequence ending in valid input; assert number of prompts.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- A small console app in apps/max_finder that repeatedly asks for comma-separated whole numbers.
- Parsing rules:
  - Split on commas.
  - Trim whitespace for each token.
  - Reject any empty token.
  - Accept only non-negative integers (digits only); reject negatives and any non-digit characters.
- Behavior:
  - On valid input: print Max: <n>
  - On invalid input: print Error: please enter whole numbers separated by commas. and prompt again.

Key decisions to honor:
- Entrypoint and run command: python apps/max_finder/main.py (A1).
- Whole numbers are non-negative integers only (A2).
- Whitespace trimming is supported (A3).
- Empty tokens are invalid (A4).

Open Questions:
- None beyond Jira-listed assumptions; implement exactly per A1-A4 and AC-01..AC-07.

Recommended order:
- Implement a pure parsing/max function first (easy to test), then build the interactive loop around it, then add README and finalize tests/CI.
