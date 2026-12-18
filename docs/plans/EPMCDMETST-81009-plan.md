# Implementation Plan - EPMCDMETST-81009

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-81009
- Summary: Console app to calculate average from comma-separated numbers
- Source of truth: Jira description, Acceptance Criteria AC-01..AC-10, Clarifications Q-001..Q-005, Assumptions A1..A2.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app at apps/average_calc/app.py, run with: python apps/average_calc/app.py (Windows 10/11, Python 3.12+).
- Prompt exactly: "Enter numbers: " then read one line.
- Parse comma-separated numbers; trim whitespace around whole input and around each value.
- Valid numbers: integers, decimals with dot only, negatives, zero; single number allowed.
- Invalid inputs: empty input, empty values (e.g., "3,,5"), any non-number token.
- Behavior:
  - Valid: print exactly "Average: <n>" with 2 decimals and exit 0.
  - Invalid: print exactly "Error: please enter numbers separated by commas." and reprompt.
  - Ctrl+C or EOF: exit quietly with code 0.
- Add pytest tests and a README, all under apps/average_calc.

Out of scope:
- GUI, database, packaging/distribution.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications):
- Q-001: Prompt text is exactly "Enter numbers: " (includes trailing space).
- Q-002: Comma-separated; trim surrounding whitespace for full line and each item; allow ints/floats with dot; allow negatives/zero; disallow letters, empty input, empty items.
- Q-003: Success output exactly "Average: <n>" (2 decimals) then exit 0; error output exactly "Error: please enter numbers separated by commas." then loop.
- Q-004: Ctrl+C and EOF exit quietly with code 0 (no extra output).
- Q-005: All files stay inside apps/average_calc; run as python apps/average_calc/app.py; Windows 10/11, Python 3.12+.

Assumptions (from Jira):
- A1: No CLI arguments; interactive stdin only.
- A2: Use standard Python fixed-point formatting for rounding to 2 decimals (e.g., format(avg, ".2f")).

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Create folder structure under apps/average_calc (app.py, README, tests package) and ensure no files outside this folder | - | S | AC-10 |
| T-02 | Implement input loop and exit handling (KeyboardInterrupt, EOFError) to exit quietly with code 0 | T-01 | S | AC-08, AC-09 |
| T-03 | Implement parsing/validation function for comma-separated input: trim whitespace, reject empty input/items, convert tokens to float | T-01 | M | AC-02, AC-05, AC-06, AC-07 |
| T-04 | Implement average computation and formatting to exactly 2 decimals; print exact success string and exit | T-03 | S | AC-01, AC-03, AC-04 |
| T-05 | Add pytest tests for valid inputs (happy path, whitespace, negatives/decimals, single number) using subprocess or monkeypatch/stdin capture | T-02, T-04 | M | AC-01, AC-02, AC-03, AC-04 |
| T-06 | Add pytest tests for invalid inputs and reprompt behavior (empty line, non-numeric, empty value) ensuring error string and second prompt; also tests for Ctrl+C/EOF quiet exit | T-02, T-03 | M | AC-05, AC-06, AC-07, AC-08, AC-09 |
| T-07 | Write README in apps/average_calc describing purpose, requirements, how to run, and how to run tests (pytest) | T-01 | S | AC-10 |
| T-08 | CI/local quality checks: run pytest; ensure exact prompt/output strings; ensure Windows-friendly behavior (no POSIX-only assumptions) | T-05, T-06 | S | AC-01..AC-10 |

## 5. Build Order
1. T-01: Scaffold folder structure and files within apps/average_calc.
2. T-03: Implement parsing/validation helper(s).
3. T-02: Implement main loop and exit handling.
4. T-04: Wire parsing + average computation + output formatting.
5. T-05: Add tests for valid scenarios.
6. T-06: Add tests for invalid/reprompt + Ctrl+C/EOF.
7. T-07: Add README.
8. T-08: Run full test suite and verify string exactness.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- Code and tests exist only under apps/average_calc.
- Exact IO contract:
  - Prompt exactly "Enter numbers: " per attempt.
  - Success prints exactly "Average: <n>" with 2 decimals and exits 0.
  - Invalid prints exactly "Error: please enter numbers separated by commas." then reprompts.
  - Ctrl+C/EOF exits quietly with code 0.
- Tests (pytest) covering:
  - AC-01: input "1,2,3" -> "Average: 2.00".
  - AC-02: whitespace variations -> same average.
  - AC-03: negatives/decimals -> "Average: 0.50".
  - AC-04: single number -> "Average: 4.00".
  - AC-05/06/07: invalid input prints error and prompts again (validate error line + multiple prompts).
  - AC-08/09: KeyboardInterrupt and EOF produce no output and exit code 0.
- Linting is not required by Jira; focus on correctness and test coverage.
- All checks green in CI (or local equivalent) and PR review completed.

## 7. Risks & Mitigations
- Risk: Exact prompt/output mismatches (extra whitespace/newlines) cause test failures.
  - Mitigation: Centralize strings as constants; assert exact output in tests.
- Risk: Float rounding edge cases (binary floating point) yield unexpected .2f results.
  - Mitigation: Use Python formatting (A2) consistently; choose test values that are stable (e.g., -1, 2.5, 0).
- Risk: Testing interactive reprompt behavior can be brittle.
  - Mitigation: Prefer monkeypatching builtins.input with side_effect list; ensure loop stops on first valid input.
- Risk: Windows stdin EOF differs (Ctrl+Z).
  - Mitigation: Treat EOFError uniformly; in tests, simulate EOFError exception.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- apps/average_calc/app.py: interactive loop using input("Enter numbers: ") that parses comma-separated numbers; on valid input prints Average: <n> (2 decimals) and exits 0; on invalid prints error and repeats; on KeyboardInterrupt/EOFError exits with code 0 without output.
- apps/average_calc/README: run and test instructions.
- apps/average_calc tests: pytest tests validating exact prompt, outputs, looping, and exit behavior.

Key decisions to honor:
- Exact strings from Q-001 and Q-003.
- Validation rules from Q-002.
- Quiet exit on Ctrl+C/EOF from Q-004.

Open Questions:
- None stated in Jira beyond clarified items.

Recommended order:
- Implement pure parsing/validation first, then the interactive loop, then tests for exact IO, then README.
