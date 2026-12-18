# Implementation Plan - EPMCDMETST-80783

## 1. Inputs & Traceability
- Jira key: EPMCDMETST-80783
- Jira summary: Console word reverser app with retry-on-empty input, tests, and README
- Authoritative requirements source: Jira description, acceptance criteria (AC-01..AC-08), Clarifications Q-001..Q-005, and Assumptions A1..A2.

Acceptance criteria referenced in this plan:
- AC-01 Prompt is exactly `Enter a sentence: `
- AC-02 Whitespace split + single-space join + reverse output; exit code 0
- AC-03 Trims outer whitespace
- AC-04 Empty/whitespace-only prints error and re-prompts
- AC-05 EOF exits quietly with code 0
- AC-06 Ctrl+C exits quietly with code 0
- AC-07 Pytest tests exist covering behaviors
- AC-08 README exists with purpose, Python 3.12+, and run instructions

## 2. Scope Summary
In scope:
- Python console app at `apps/word_reverser/app.py` runnable with `python apps/word_reverser/app.py`.
- Input loop with exact prompt, retry on invalid (trimmed empty) input.
- Word reversal: split on any whitespace, reverse, join with single spaces.
- Exact output strings and quiet exits on EOF / Ctrl+C with exit code 0.
- Tests using pytest and a README, all located within `apps/word_reverser`.

Out of scope (per Jira):
- GUI, database, packaging/distribution work, punctuation handling.
- Additional CLI arguments or non-stdin interaction (Assumption A1).

## 3. Decisions (from Clarifications) and Assumptions
Decisions from Jira Clarifications:
- Prompt text is exactly `Enter a sentence: ` including trailing space (Q-001).
- Words are split on any whitespace and output is normalized to single spaces (Q-002).
- Input is trimmed; empty after trimming is invalid; print exact error then prompt again (Q-003).
- EOF or Ctrl+C exits quietly with code 0 (Q-004).
- Environment constraints: Windows 10/11, Python 3.12+, run command, all files inside `apps/word_reverser` (Q-005).

Assumptions from Jira:
- A1: No additional CLI arguments are required or supported.
- A2: Exit code 0 is acceptable for both successful reversal and quiet termination via EOF/Ctrl+C.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|----------|
| T-01 | Create folder structure under `apps/word_reverser` (app.py, tests, README) and ensure all work stays within that folder | None | S | AC-08 (repo structure), NFR folder constraint |
| T-02 | Implement core reversal function (pure function): trim, split on whitespace, reverse, join with single spaces | T-01 | S | AC-02, AC-03 |
| T-03 | Implement interactive CLI loop in `app.py`: exact prompt; on invalid input print exact error and re-prompt; on valid input print exact `Reversed: ...` and exit 0 | T-02 | M | AC-01, AC-02, AC-03, AC-04 |
| T-04 | Handle EOFError and KeyboardInterrupt in prompt loop to exit quietly with code 0 and no extra output | T-03 | S | AC-05, AC-06 |
| T-05 | Add pytest tests for core function: whitespace normalization and trimming; add tests for CLI behavior: prompt text, retry-on-empty, and successful output | T-02, T-03, T-04 | M | AC-01, AC-02, AC-03, AC-04, AC-07 |
| T-06 | Add pytest tests for EOF and Ctrl+C behavior to ensure quiet exit code 0 | T-04 | M | AC-05, AC-06, AC-07 |
| T-07 | Write `apps/word_reverser/README.md` with purpose, Python 3.12+ requirement, and run instructions; document behavior for empty input and quit conditions | T-01, T-03, T-04 | S | AC-08 |
| T-08 | Local verification checklist: run pytest; run app manually; confirm exact strings; ensure no files changed outside `apps/word_reverser` | T-05, T-06, T-07 | S | AC-01..AC-08 |

## 5. Build Order
1. T-01 Create folder structure.
2. T-02 Implement pure reversal logic (enables most unit tests).
3. T-03 Implement CLI loop (prompt, retry, success path).
4. T-04 Implement EOF/Ctrl+C quiet exit handling.
5. T-05 Add core and CLI tests (prompt/output/retry).
6. T-06 Add EOF/Ctrl+C tests.
7. T-07 Write README.
8. T-08 Final verification and cleanup.

## 6. Quality & Definition of Done
Definition of Done:
- All acceptance criteria AC-01..AC-08 are met.
- Tests:
  - AC-01: Test captures stdout and verifies prompt string is exactly `Enter a sentence: `.
  - AC-02: Test input `hello  big\tworld` results in exact output `Reversed: world big hello` and process exits with code 0.
  - AC-03: Test input `  one two  ` results in `Reversed: two one`.
  - AC-04: Test empty/whitespace-only input prints exact error and re-prompts until valid input provided.
  - AC-05: Test EOF causes quiet exit (no output beyond prompt) and exit code 0.
  - AC-06: Test Ctrl+C (KeyboardInterrupt) causes quiet exit with exit code 0.
  - AC-07: `pytest` passes and covers the behaviors above.
  - AC-08: README present with required content.
- Code quality:
  - Keep I/O in `app.py` main loop; keep reversal logic in a small pure function for testability.
  - No extra output beyond specified strings.
- CI/automation:
  - `pytest` runs cleanly from repo root.

## 7. Risks & Mitigations
- Risk: Exact prompt/output string mismatches (spacing, punctuation) cause failures.
  - Mitigation: Centralize strings as constants and assert exact matches in tests.
- Risk: EOF/Ctrl+C behavior may accidentally print stack traces or non-empty output.
  - Mitigation: Explicitly catch EOFError and KeyboardInterrupt; tests assert quiet behavior.
- Risk: Whitespace handling differs between platforms.
  - Mitigation: Use Python `str.split()` (splits on any whitespace) and `" ".join(...)` to normalize; include tab/multiple space cases in tests.
- Risk: Tests that simulate interactive input can be flaky.
  - Mitigation: Prefer testing pure function heavily; for CLI, use monkeypatch on `builtins.input` and capture stdout deterministically.

## 8. Handoff to Design/Development
What to build:
- A Python console script at `apps/word_reverser/app.py` that:
  - Prompts with exactly `Enter a sentence: `.
  - Reads input, trims it; if empty after trimming, prints exactly `Error: please enter a sentence.` and re-prompts.
  - For valid input, splits on any whitespace, reverses words, joins with single spaces, prints exactly `Reversed: <text>` and exits with code 0.
  - Exits quietly with code 0 on EOF or Ctrl+C.
- Tests under `apps/word_reverser` using pytest, covering prompt, reverse behavior, whitespace normalization, retry-on-empty, and quiet exits.
- README at `apps/word_reverser/README.md` with purpose, Python 3.12+ requirement, and run command.

Key decisions to follow (do not change):
- Exact strings and whitespace normalization as specified in Jira (Q-001..Q-003).
- Quiet termination on EOF/Ctrl+C with exit code 0 (Q-004).
- All files remain inside `apps/word_reverser`.

Open Questions:
- None. Jira provides prompt/output strings, whitespace rules, and termination behavior.

Recommended implementation order:
- Implement pure reversal function first, then CLI loop and termination handling, then tests, then README.
