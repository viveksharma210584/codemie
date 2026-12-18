# Implementation Plan - EPMCDMETST-80999

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80999
- Summary: Python console app to sum comma-separated whole numbers
- Source of truth: Jira description, acceptance criteria AC-01 to AC-08, clarifications Q-001 to Q-005, assumptions A1 to A4.

Acceptance criteria index:
- AC-01: Happy path sum (1,2,3) prints Sum: 6 and exits
- AC-02: Whitespace handling ("  3, 8  ") prints Sum: 11 and exits
- AC-03: Empty input re-prompt with exact error and prompt again
- AC-04: Non-integer value (1,2.5,3) re-prompt with exact error and prompt again
- AC-05: Empty item (1,,2 / 1,2, / ,1) re-prompt with exact error and prompt again
- AC-06: Signed integers accepted (-3,+5,10) prints Sum: 12 and exits
- AC-07: pytest passes; covers summing, trimming, invalid-input re-prompt
- AC-08: README includes run + test instructions

## 2. Scope Summary (in scope / out of scope)
In scope:
- Console app at apps/sum_numbers/app.py runnable via: python apps/sum_numbers/app.py
- Prompt exactly: Enter numbers:  (note trailing space)
- Parse comma-separated whole numbers; trim whitespace around full input and each item
- Valid input prints: Sum: <n> (integer) and exits
- Invalid/empty input prints: Error: please enter whole numbers separated by commas. and loops
- Pytest tests under apps/sum_numbers
- README under apps/sum_numbers

Out of scope:
- GUI/web UI
- Non-integer numbers (decimals, scientific notation)
- Advanced messaging for Ctrl+C/EOF (default behavior acceptable)

## 3. Decisions (from Clarifications) and Assumptions
Decisions (from clarifications table):
- Q-001: Output strings are exact: success "Sum: <n>"; error "Error: please enter whole numbers separated by commas."
- Q-002: Prompt text is exact: "Enter numbers: " (includes trailing space)
- Q-004: Whitespace is trimmed around full input and each item
- Q-005: Loop on invalid/empty input

Assumptions (from Jira Assumptions):
- A1: Signed whole numbers (e.g., -3, +3) are accepted if int() parses after trimming
- A2: Empty items after splitting by commas are invalid (e.g., 1,,2 ; 1,2, ; ,1)
- A3: After printing a valid Sum, program exits
- A4: Ctrl+C / EOF ends program with default behavior (no custom messaging)

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| T-01 | Create folder structure apps/sum_numbers and ensure app entrypoint path apps/sum_numbers/app.py is used | None | S | AC-01, AC-08 |
| T-02 | Define parsing/validation logic (split by comma, trim, reject empty items, int() parse, sum) as testable function(s) | T-01 | S | AC-01, AC-02, AC-04, AC-05, AC-06 |
| T-03 | Implement console loop: prompt exactly "Enter numbers: ", handle empty/invalid with exact error and re-prompt, print Sum and exit | T-02 | S | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| T-04 | Add pytest tests for parsing/validation (valid cases, whitespace, signed ints, invalid decimals, invalid empty items) | T-02 | M | AC-01, AC-02, AC-04, AC-05, AC-06, AC-07 |
| T-05 | Add pytest tests for interactive loop behavior (re-prompt on invalid/empty, then succeed) using monkeypatch/capsys | T-03 | M | AC-03, AC-04, AC-05, AC-07 |
| T-06 | Add apps/sum_numbers/README.md with run + test instructions and expected I/O examples | T-01 | S | AC-08 |
| T-07 | CI/quality checks: run pytest locally/CI, ensure all strings and prompt match exactly, lint only if repo already uses it (no new tooling) | T-04, T-05, T-06 | S | AC-07 |

## 5. Build Order
1. T-01: Create folder structure and entrypoint file placeholder
2. T-02: Implement pure parsing/validation function(s)
3. T-03: Wire console loop around parser
4. T-04: Unit tests for parser
5. T-05: Integration-style tests for loop I/O
6. T-06: README
7. T-07: Final verification (pytest green, exact strings)

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- Code location and run command match Jira: python apps/sum_numbers/app.py
- Prompt and output strings match exactly (including punctuation and trailing space in prompt)
- Behavior matches AC-01 to AC-06
- Tests:
  - AC-01: test sum for 1,2,3 produces Sum: 6
  - AC-02: test whitespace-trimmed input produces Sum: 11
  - AC-03: test empty input prints error and prompts again before success
  - AC-04: test decimal value prints error and re-prompts
  - AC-05: test empty item cases print error and re-prompts
  - AC-06: test signed ints sum correctly
  - AC-07: pytest passes with tests located under apps/sum_numbers
  - AC-08: README present with run/test instructions
- Repo checks (if present) are green; no changes outside apps/sum_numbers and documentation as required by story.

## 7. Risks & Mitigations
- Risk: Exact prompt/output formatting mismatch (trailing space, newline differences).
  - Mitigation: Keep strings as constants; assert exact captured output in tests.
- Risk: Interactive loop tests can be flaky if input mocking is incorrect.
  - Mitigation: Use monkeypatch to replace builtins.input with a deterministic iterator; use capsys to capture stdout.
- Risk: Ambiguity around what counts as a whole number.
  - Mitigation: Follow Jira assumptions A1/A2 and AC-06; rely on int() parsing after trimming; reject decimals/scientific notation.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- apps/sum_numbers/app.py implementing:
  - A parse function that takes raw input string and returns either (ok, total) or (error)
  - A main loop that prompts with "Enter numbers: ", validates, prints exact error and re-prompts until valid, then prints "Sum: <n>" and exits
- apps/sum_numbers/tests/ with pytest tests for parser and loop behavior
- apps/sum_numbers/README.md with how to run and how to test

Key decisions to follow:
- Prompt is exactly "Enter numbers: "
- Success output is exactly "Sum: <n>"
- Error output is exactly "Error: please enter whole numbers separated by commas."
- Trimming applies to entire input and each comma-separated token
- Signed ints accepted; empty tokens invalid; decimals invalid

Open questions:
- None. Jira provides clarifications and assumptions; implement as specified.

Recommended order:
- Implement pure parsing first (easier to test), then console loop, then tests, then README.
