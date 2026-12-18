# Implementation Plan - EPMCDMETST-80812

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80812
- Summary: Console app to count non-whitespace characters in a sentence
- Source of truth: Jira description, Acceptance Criteria AC-01..AC-06, Clarifications Q-001..Q-005

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app at apps/char_counter/app.py runnable with: python apps/char_counter/app.py (Windows 10/11, Python 3.12+)
- Prompt exactly: Enter a sentence:  (note trailing space)
- Validation: trim leading/trailing whitespace; if empty after trimming then print error and re-prompt
- Counting: count all characters except whitespace (spaces and tabs)
- Success output exactly: Characters: <n> then exit code 0
- Error output exactly: Error: please enter a sentence. then re-prompt
- Ctrl+C (KeyboardInterrupt) or EOF: exit quietly with code 0
- Tests using pytest under apps/char_counter
- README under apps/char_counter

Out of scope:
- GUI
- Database
- Packaging/distribution
- Any files outside apps/char_counter (except this plan document)

## 3. Decisions (from Clarifications) and Assumptions
Decisions (from Jira Clarifications):
- Q-001: Exclude all whitespace characters for counting: spaces and tabs.
- Q-002: Use trimming for validation; whitespace-only input is invalid.
- Q-003: Exact strings required:
  - Prompt: Enter a sentence:  (trailing space)
  - Success: Characters: <n>
  - Error: Error: please enter a sentence.
  - Exit after success with code 0.
- Q-004: Ctrl+C and EOF exit quietly with code 0.
- Q-005: All implementation artifacts (code, tests, README) live under apps/char_counter; no extra scope.

Assumptions:
- A1: None (per Jira).

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| WBS-01 | Create folder structure under apps/char_counter (if missing) and add README with run instructions and expected behavior | - | S | AC-06 |
| WBS-02 | Implement console loop in apps/char_counter/app.py: prompt, trim-validation, counting excluding spaces/tabs, exact output strings, exit 0 | - | S | AC-01, AC-02, AC-03, AC-04 |
| WBS-03 | Implement graceful termination on KeyboardInterrupt and EOF (no output, exit 0) | WBS-02 | S | AC-05 |
| WBS-04 | Add pytest test harness under apps/char_counter to validate prompt/error/success flows and exit codes using subprocess (Windows compatible) | WBS-02, WBS-03 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| WBS-05 | Add unit tests for counting logic (if separated into function) to cover spaces/tabs and mixed input; keep files within apps/char_counter | WBS-02 | S | AC-03, AC-06 |
| WBS-06 | Ensure CI/local test instructions documented; run pytest targeting apps/char_counter; confirm outputs are exact and ASCII | WBS-01..WBS-05 | S | AC-06 |

## 5. Build Order
1. WBS-01 README and folder setup
2. WBS-02 core app prompt/validation/counting
3. WBS-03 KeyboardInterrupt/EOF behavior
4. WBS-05 (optional but recommended) extract counting into pure function and unit test it
5. WBS-04 subprocess/integration tests for interactive behavior and exit codes
6. WBS-06 finalize docs and verify pytest passes

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- Meets all AC-01..AC-06 with exact prompt/output strings.
- All new/changed app artifacts are located under apps/char_counter.
- Tests (pytest) cover:
  - AC-01: prompt emitted exactly (integration test captures stdout)
  - AC-02: whitespace-only or empty input prints error and re-prompts
  - AC-03: counting excludes spaces and tabs
  - AC-04: after printing Characters: <n>, process exits and exit code is 0
  - AC-05: Ctrl+C/EOF exits quietly with code 0 (test EOF via closed stdin; Ctrl+C via sending SIGINT where supported; if SIGINT is flaky on Windows in CI, document and use direct invocation of logic with simulated KeyboardInterrupt)
  - AC-06: README exists and tests exist under apps/char_counter
- Code review completed.
- CI green (or at minimum: python -m pytest passes locally in Windows environment).

## 7. Risks & Mitigations
- Risk: Windows console and subprocess interaction can be flaky (prompt buffering, newline differences).
  - Mitigation: Use subprocess with text mode, explicit stdin input including newlines, and normalize newlines in assertions. Prefer stdout exact matching for required lines.
- Risk: Handling SIGINT in tests is unreliable on Windows.
  - Mitigation: Ensure runtime behavior handles KeyboardInterrupt; for tests, prefer direct function-level tests (if logic is factored) and/or mark SIGINT test with platform guard; still test EOF reliably by closing stdin.
- Risk: "Whitespace" definition ambiguity.
  - Mitigation: Implement exactly as specified: exclude spaces and tabs; validation uses strip() for trimming.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- apps/char_counter/app.py
  - Loop: print prompt Enter a sentence:  and read input.
  - If EOF: exit 0, no output.
  - If KeyboardInterrupt: exit 0, no output.
  - Validate: s_trim = s.strip(); if s_trim == "" then print Error: please enter a sentence. and continue.
  - Count: count characters in original input excluding whitespace (spaces and tabs). (Validation uses trimmed string; counting should ignore spaces/tabs anywhere.)
  - Print Characters: <n> and exit 0.
- apps/char_counter/README.md describing usage and behavior.
- apps/char_counter tests (pytest) verifying ACs.

Key decisions:
- Exact prompt and output strings are fixed by ACs.
- Validation uses trimming; counting excludes spaces and tabs.
- Ctrl+C/EOF must exit quietly with code 0.

Open questions:
- None (requirements fully specified in Jira).

Recommended order:
- Implement core loop and counting, then add EOF/KeyboardInterrupt handling, then add integration tests and README.
