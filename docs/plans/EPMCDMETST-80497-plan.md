# Implementation Plan - EPMCDMETST-80497

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80497
- Summary: Python console app: palindrome checker with retry on empty input, tests, README
- Source of truth: Jira story description, acceptance criteria (AC-01..AC-07), clarifications (Q-001..Q-005), and assumptions (A1).

## 2. Scope Summary (in scope / out of scope)
In scope
- Python 3.12+ console app, Windows 10/11 compatible, runnable with: python app.py.
- Prompt user for input.
- If input is empty or whitespace-only after trimming, print exactly: Error: please enter a word. then prompt again.
- For non-empty input: determine palindrome case-insensitively and ignoring spaces within the text.
- Print exactly Palindrome or Not a palindrome, then exit.
- Provide palindrome.py with helpers: is_palindrome(text) and is_blank(text).
- Provide pytest tests: tests/test_palindrome.py.
- Provide requirements.txt including pytest.
- Provide README.md with run and test instructions.

Out of scope
- GUI, database, packaging.
- Punctuation handling (anything other than spaces is treated as-is).

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications)
- C1 (Q-001): Palindrome check is case-insensitive; ignore spaces.
- C2 (Q-002): Trim input; empty or whitespace-only is invalid.
- C3 (Q-003): Any non-empty text is valid; ignore spaces for palindrome checking.
- C4 (Q-004): After printing result, app ends; Ctrl+C exits quietly.
- C5 (Q-005): Output strings must match exactly: Palindrome, Not a palindrome, Error: please enter a word.

Assumptions
- A1: Only spaces are ignored for palindrome comparison; punctuation and other characters are compared as-is (no normalization beyond lowercasing and space removal).
- A2: "Ignore spaces" applies to ASCII space characters within the string; other whitespace characters are not specially normalized beyond the initial blank detection (strip()) unless implemented incidentally.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T1 | Create palindrome.py with is_blank(text) per strip()-based rules | - | S | AC-05 |
| T2 | Implement is_palindrome(text): remove spaces, lowercase, compare to reverse; document behavior in docstrings | T1 | S | AC-04, AC-02, AC-03 |
| T3 | Implement app.py CLI loop: prompt; on blank print exact error and retry; on non-blank print exact result and exit; handle KeyboardInterrupt to exit quietly | T1, T2 | M | AC-01, AC-02, AC-03 |
| T4 | Add pytest tests for is_blank and is_palindrome (true/false cases including case-insensitive and spaces ignored) | T1, T2 | M | AC-06, AC-04, AC-05 |
| T5 | Add minimal CLI behavior tests (optional if feasible without brittleness): simulate blank then valid input using monkeypatch/capsys to assert exact outputs and termination | T3 | M | AC-01, AC-02, AC-03, AC-06 |
| T6 | Add requirements.txt with pytest pin or minimum version compatible with Python 3.12 | - | S | AC-06 |
| T7 | Write README.md: prerequisites, run instructions (python app.py), test instructions (pytest), and behavior rules (case-insensitive, spaces ignored, punctuation not handled) | T3, T4, T6 | S | AC-07 |
| T8 | CI/local validation: run pytest; ensure outputs are exact; ensure Ctrl+C has no stack trace (manual smoke) | T3, T4, T5, T7 | S | AC-06, NFR (Ctrl+C) |

## 5. Build Order
1. T1: is_blank helper.
2. T2: is_palindrome core logic.
3. T3: app.py integration (input loop, exact outputs, KeyboardInterrupt handling).
4. T4: unit tests for core helpers.
5. T5: CLI-level tests (only if stable; otherwise rely on unit tests plus manual smoke).
6. T6: requirements.txt.
7. T7: README.
8. T8: final verification.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done
- All acceptance criteria AC-01..AC-07 are implemented as specified in Jira.
- All automated tests pass with pytest on Python 3.12+.
- Output strings match exactly, including capitalization and punctuation.
- Ctrl+C in app.py exits without printing extra messages or a stack trace.
- README includes steps to run and test.
- Code is readable, with small pure functions (is_blank, is_palindrome) and minimal logic in app.py.

Tests per AC
- AC-01: CLI test or manual smoke + code review ensures blank prints exact error and reprompts.
- AC-02: Unit tests for is_palindrome true case (e.g., Race car); optional CLI test for output and exit.
- AC-03: Unit tests for is_palindrome false case; optional CLI test for output and exit.
- AC-04: Unit tests covering spaces ignored and case-insensitive comparison.
- AC-05: Unit tests for is_blank with "" and whitespace-only returning True, and non-whitespace returning False.
- AC-06: pytest suite exists and passes; includes coverage for the listed cases.
- AC-07: README present with correct commands.

## 7. Risks & Mitigations
- Risk: Exact output mismatch (capitalization, punctuation) causes AC failure.
  - Mitigation: Centralize output strings as constants; add tests asserting exact output.
- Risk: CLI tests can be flaky if prompt text is asserted.
  - Mitigation: Do not assert prompt wording; only assert required printed lines (error/result).
- Risk: Space-handling ambiguity for tabs/newlines within input.
  - Mitigation: Follow Jira: strip for blank detection; ignore literal spaces for palindrome comparison; document in README and docstrings.
- Risk: KeyboardInterrupt shows stack trace if not handled.
  - Mitigation: Wrap input loop in try/except KeyboardInterrupt: return cleanly.

## 8. Handoff to Design/Development
What to build
- palindrome.py
  - is_blank(text): returns True if text is None or text.strip() == ""; else False.
  - is_palindrome(text): expects non-blank; removes spaces (" "); lowercases; compares to reverse.
- app.py
  - Repeatedly prompt for input.
  - If is_blank: print exactly "Error: please enter a word." and continue.
  - Else: compute palindrome and print exactly "Palindrome" or "Not a palindrome" then exit.
  - Handle Ctrl+C (KeyboardInterrupt) by exiting without extra output.
- tests/test_palindrome.py
  - Unit tests for is_blank and is_palindrome, including Race car and a non-palindrome.
  - If implementing CLI test, use monkeypatch for input and capsys for output; avoid asserting prompt text.
- requirements.txt: include pytest.
- README.md: how to run and test; spell out rules (case-insensitive, spaces ignored; punctuation not handled).

Key decisions to follow
- Case-insensitive; ignore spaces only.
- Exact output strings are mandatory.
- Exit after printing result.

Open Questions
- None. Jira clarifications provide all needed behavior.

Recommended order
- Implement pure functions first (palindrome.py), then wire app.py, then tests, then docs.
