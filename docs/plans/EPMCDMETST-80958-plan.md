# Implementation Plan - EPMCDMETST-80958

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80958
- Summary: Console app to find minimum from comma-separated whole numbers
- Source of truth: Jira description (scope, acceptance criteria AC-01..AC-10, clarifications Q-001..Q-005, assumptions A1)

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app in apps/min_finder runnable with: python apps/min_finder/app.py
- Prompt exactly: Enter numbers: 
- Parse comma-separated whole numbers with trimming of whitespace around whole input and each value
- Allow negatives and zero
- On valid input: print exactly Min: <n> and exit code 0
- On invalid input (empty line, non-integer token, any empty value from commas): print exactly Error: please enter whole numbers separated by commas. and re-prompt
- Ctrl+C (KeyboardInterrupt) or EOF exits quietly with code 0
- Add pytest tests and a README in apps/min_finder

Out of scope:
- GUI/web UI
- Separators other than comma
- Decimals/scientific notation
- Persistence/logging beyond specified output

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications):
- Prompt text must be exactly "Enter numbers: " (Q-001)
- Trimming rules and validity rules: whitespace trimming is allowed; negatives/zero allowed; decimals/letters/empty input/empty values invalid; single number valid (Q-002)
- Output and retry behavior: exact success and error strings; retry on invalid; Ctrl+C/EOF silent exit with code 0 (Q-003)
- Location/execution: apps/min_finder; pytest tests and README in same folder; Python 3.12+ on Windows (Q-004)

Assumptions:
- A1/Q-005: Any empty value produced by consecutive commas or leading/trailing commas (e.g., 3,,5 or 1,2, or ,1,2) is invalid and triggers the standard error then re-prompt.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Create apps/min_finder skeleton (app.py, package/test layout as needed) and ensure runnable path python apps/min_finder/app.py | - | S | AC-10 (structure readiness) |
| T-02 | Implement parsing/validation function (trim input; split by comma; reject empty overall, reject empty tokens, reject non-integer tokens; accept negatives/zero; return list[int]) | T-01 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07 |
| T-03 | Implement console loop: prompt exactly; on valid input print exact Min: <n> and exit 0; on invalid print exact Error... and continue; handle KeyboardInterrupt/EOF to exit quietly 0 | T-02 | M | AC-01..AC-09 |
| T-04 | Add pytest unit tests for parser (valid inputs incl whitespace, negatives/zero; invalid inputs: empty, decimals, letters, empty tokens, leading/trailing commas) | T-02 | M | AC-01..AC-07, AC-10 |
| T-05 | Add pytest integration tests for CLI loop behavior (retry prompts on invalid then success; Ctrl+C/EOF exit quiet) using monkeypatch/capsys | T-03 | M | AC-04, AC-05, AC-06, AC-07, AC-08, AC-09, AC-10 |
| T-06 | Add README in apps/min_finder describing run instructions, examples, and how to run tests (pytest) | T-01 | S | AC-10 |
| T-07 | Quality pass: ensure exact strings, newline behavior, Windows compatibility, and tests green in CI/local | T-04, T-05, T-06 | S | AC-01..AC-10 |

## 5. Build Order
1. T-01 Skeleton
2. T-02 Parser/validator
3. T-03 Console loop + exit handling
4. T-04 Parser unit tests
5. T-05 CLI integration tests
6. T-06 README
7. T-07 Final quality pass

## 6. Quality & Definition of Done (tests per AC, review, CI green)
- Automated tests (pytest) must cover:
  - AC-01: input "3, 8 ,1" -> output exactly "Min: 1\n"
  - AC-02: input "7" -> output exactly "Min: 7\n"
  - AC-03: input "0, -2, 5" -> output exactly "Min: -2\n"
  - AC-04: empty line -> prints error line then re-prompts
  - AC-05: non-integer token (letters/decimal) -> prints error line then re-prompts
  - AC-06: "3,,5" -> prints error line then re-prompts
  - AC-07: leading/trailing comma cases -> prints error line then re-prompts
  - AC-08: KeyboardInterrupt while waiting -> no extra output, exit code 0
  - AC-09: EOF while waiting -> no extra output, exit code 0
  - AC-10: tests present and README present
- String matching must be exact (prompt and messages).
- No additional output on success/failure beyond specified lines.
- CI/local test run: pytest passes.
- Code review checklist: exact I/O strings, robust parsing, no platform-specific assumptions (Windows 10/11, Python 3.12+).

## 7. Risks & Mitigations
- Risk: Prompt/message mismatch (extra spaces/newlines) causing strict tests to fail.
  - Mitigation: Centralize constants for prompt and messages; assert exact captured stdout in tests.
- Risk: Handling EOF on Windows differs (Ctrl+Z + Enter).
  - Mitigation: Catch EOFError around input(); integration tests simulate EOFError via monkeypatch.
- Risk: Retry loop could print prompt multiple times or swallow errors.
  - Mitigation: Write integration tests that feed sequences: invalid then valid; assert ordering.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- A small console program apps/min_finder/app.py that repeatedly prompts "Enter numbers: ", validates comma-separated whole integers with whitespace trimming, prints either the exact error message and re-prompts or prints "Min: <n>" and exits 0.
- Include unit and integration tests using pytest under apps/min_finder (or a repo-standard tests location) that validate parsing, retry behavior, and exit handling.
- Include apps/min_finder/README.md with run and test instructions.

Key decisions to follow:
- Prompt and messages must match exactly as specified in Jira.
- Empty values from commas (including leading/trailing commas) are invalid (A1/Q-005).
- Ctrl+C and EOF exit quietly with code 0.

Open questions:
- None; requirements and clarifications fully specify behavior.

Recommended order:
- Implement parser first (T-02), then loop (T-03), then tests (T-04/T-05), then README (T-06).
