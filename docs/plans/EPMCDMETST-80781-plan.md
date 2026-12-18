# Implementation Plan - EPMCDMETST-80781

## 1. Inputs & Traceability
- Jira key: EPMCDMETST-80781
- Jira summary: Console vowel counter app (Python) with tests and README
- Source of truth: Jira description, acceptance criteria (AC-01..AC-07), clarifications (Q-001..Q-005)

## 2. Scope Summary
In scope:
- Python console app in apps/vowel_counter runnable via: python apps/vowel_counter/app.py (Windows 10/11, Python 3.12+)
- Prompt is exactly: Enter a word:  (includes trailing space) (AC-01)
- Trim whitespace; if empty after trimming, print exact error and reprompt (AC-02)
- Count vowels a/e/i/o/u case-insensitively; y is not a vowel (AC-03)
- On valid input, print exactly: Vowels: <n> then exit code 0 (AC-04)
- Ctrl+C or EOF exits quietly with code 0 (AC-05)
- Pytest tests verifying behavior and exact strings (AC-06)
- README in apps/vowel_counter describing how to run app and tests (AC-07)

Out of scope:
- GUI
- Database
- Packaging/distribution

## 3. Decisions (from Clarifications) and Assumptions
Decisions (clarifications):
- Q-001: Vowels are a, e, i, o, u; case-insensitive; y is not a vowel.
- Q-002: Prompt text is exactly "Enter a word: " (with trailing space).
- Q-003: Input is trimmed; empty after trimming is invalid and triggers error + reprompt.
- Q-004: Valid input prints "Vowels: <n>" then exits 0; invalid prints "Error: please enter a word." then reprompts.
- Q-005: Ctrl+C (KeyboardInterrupt) or EOF exits quietly with exit code 0.

Assumptions:
- A1: None.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Review existing repo layout and confirm apps/vowel_counter path conventions (no code changes in this PR) | - | S | AC-01..AC-07 (prep) |
| T-02 | Define console I/O contract: prompt string, output strings, looping, and exit conditions (valid/invalid/EOF/Ctrl+C) | T-01 | S | AC-01, AC-02, AC-04, AC-05 |
| T-03 | Design vowel counting logic: trim, casefold/lower, count only a/e/i/o/u, exclude y; decide function signature for testability | T-02 | S | AC-03, AC-06 |
| T-04 | Plan test approach with pytest: capturing stdout/stderr, simulating multiple inputs, EOF, KeyboardInterrupt; exact string assertions | T-02, T-03 | M | AC-01, AC-02, AC-03, AC-05, AC-06 |
| T-05 | Plan file/folder deliverables: app.py, optional helper module, tests layout under apps/vowel_counter/tests, README content | T-01, T-04 | S | AC-06, AC-07 |
| T-06 | Define CI/DoD checklist: pytest runs green; formatting/linting (if repo standard), Windows compatibility notes | T-05 | S | AC-06, AC-07 |

## 5. Build Order
1. T-01: Repo/layout review.
2. T-02: Console I/O contract.
3. T-03: Vowel counting logic design.
4. T-04: Test strategy design (stdout capture, input mocking, EOF/Ctrl+C).
5. T-05: Deliverables layout plan (app/tests/README).
6. T-06: Definition of Done and CI checklist.

## 6. Quality & Definition of Done
For each AC, planned verification:
- AC-01: Test asserts prompt string exactly "Enter a word: " (including trailing space). Use monkeypatch to provide input and capture stdout.
- AC-02: Test with inputs ["   ", "word"] asserts first prints "Error: please enter a word." then reprompts, then prints "Vowels: <n>".
- AC-03: Unit tests for counting (case-insensitive) and excluding y (e.g., "Yy" -> 0). Also verify trimming ("  aEi  " -> 3).
- AC-04: Integration-style test asserts program stops prompting after valid input (no extra prompt/output). Verify exit code 0.
- AC-05: Tests simulate EOFError and KeyboardInterrupt at input call; assert no output and exit code 0.
- AC-06: Pytest suite exists under apps/vowel_counter and is runnable from repo root via pytest.
- AC-07: README exists in apps/vowel_counter with run instructions and test instructions.

DoD checklist:
- All tests pass locally and in CI (if present).
- Exact strings match Jira requirements (prompt, error, success).
- No extra output on EOF/Ctrl+C.
- Code runs on Python 3.12+ on Windows 10/11.

## 7. Risks & Mitigations
- Risk: Exact prompt/output mismatch (spacing, punctuation, newline behavior).
  - Mitigation: Use constants for strings; tests assert exact output.
- Risk: Handling EOF/KeyboardInterrupt differs across environments.
  - Mitigation: Wrap input loop with try/except (EOFError, KeyboardInterrupt) and exit(0); tests simulate both.
- Risk: Pytest capturing interactive prompts can be tricky.
  - Mitigation: Structure app with a pure function for counting and a small I/O wrapper; tests target both.

## 8. Handoff to Design/Development
What to build:
- apps/vowel_counter/app.py
  - Loop: prompt with "Enter a word: ", read input, trim whitespace.
  - If trimmed empty: print "Error: please enter a word." and continue.
  - Else: count vowels (a/e/i/o/u, case-insensitive; exclude y), print "Vowels: <n>", then exit 0.
  - On EOFError or KeyboardInterrupt: exit quietly with code 0.
- apps/vowel_counter/README.md
  - How to run: python apps/vowel_counter/app.py
  - How to test: pytest (and any repo-specific command if needed).
- Pytest tests (suggested): apps/vowel_counter/tests/test_app.py
  - Cover: prompt string, reprompt on empty after trimming, vowel counting rules, exact outputs, EOF/Ctrl+C behavior.

Key decisions to follow:
- Exact strings per ACs/clarifications.
- Trim whitespace before validation and counting.
- Exit behavior: success exits immediately; EOF/Ctrl+C exits quietly.

Open Questions:
- None (Jira clarifications fully specify behavior).

Recommended implementation order:
1. Implement pure vowel counting function and unit tests.
2. Implement CLI loop and integration tests with monkeypatch/capsys.
3. Add README.
