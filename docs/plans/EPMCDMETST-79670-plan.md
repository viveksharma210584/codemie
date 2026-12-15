# Implementation Plan - EPMCDMETST-79670

## 1. Inputs & Traceability
- Jira: EPMCDMETST-79670
- Summary: Console app to count vowels in user-provided word with pytest tests and README
- Source of truth: Jira description, acceptance criteria (AC-01..AC-07), clarifications table (Q-001..Q-005), assumptions (A1..A2).

## 2. Scope Summary
In scope
- Python 3.12+ console app runnable on Windows 10/11 via `python app.py`.
- Prompt user for input; re-prompt on blank input (empty or whitespace-only after trimming) and print exactly `Error: please enter a word.` (AC-01).
- For valid input, count vowels (a,e,i,o,u) case-insensitively; y is not a vowel (AC-02, AC-03).
- Allow any text characters; treat digits/symbols/spaces as non-vowels (AC-04).
- Print exactly `Vowels: <n>` then exit (AC-02, AC-05).
- Add pytest unit tests for `is_blank` and `count_vowels` including required scenarios (AC-06).
- Add README with setup/run/test steps (AC-07).

Out of scope
- GUI, database.
- Packaging/distribution beyond provided files.
- Accented vowels or locale-specific rules.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (from Jira clarifications)
- D1: Vowel set is a,e,i,o,u only; y is not a vowel (Q-001).
- D2: Counting is case-insensitive (Q-002).
- D3: Any input text allowed; blank check uses trimmed input; non-letter chars are non-vowels (Q-003).
- D4: After printing a valid result, program exits; blank input loops; Ctrl+C exits quietly (Q-004).
- D5: Required file structure: app.py, vowels.py, tests/test_vowels.py, requirements.txt (pytest), README.md (Q-005).

Assumptions (from Jira)
- A1: Prompt text is not specified; any prompt is acceptable as long as error and result output lines match exactly.
- A2: Ctrl+C behavior: no custom message is required; standard termination is acceptable.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| T1 | Create `vowels.py` with `is_blank(text)` using `text.strip() == ""` and `count_vowels(text)` counting a,e,i,o,u case-insensitively across the full original text | - | S | AC-02, AC-03, AC-04 |
| T2 | Create `app.py` console loop: prompt, validate with `is_blank`; on blank print exactly `Error: please enter a word.` and continue; on valid compute and print exactly `Vowels: <n>` then `return`/exit; allow Ctrl+C to terminate without extra output | T1 | S | AC-01, AC-02, AC-05 |
| T3 | Add `tests/test_vowels.py` with pytest unit tests for `is_blank` and `count_vowels` including: empty, whitespace-only, mixed-case (ApPlE), digits/symbols/spaces (b!g d0g), and a few additional edge cases (no vowels, only vowels, mixed whitespace) | T1 | M | AC-03, AC-04, AC-06 |
| T4 | Add `requirements.txt` containing pytest version range compatible with Python 3.12+; ensure `pytest` can run in repo | - | S | AC-06 |
| T5 | Add `README.md` with Windows-friendly commands: create venv (optional), `pip install -r requirements.txt`, run `python app.py`, run `pytest`; include brief behavior notes (blank input error line, output format) | T2, T3, T4 | S | AC-07 |
| T6 | Definition-of-done checks: run `python app.py` manually for blank then valid input; run `pytest` and ensure all pass; verify output strings match exactly; ensure no extra plan-unrelated changes | T2, T3, T4, T5 | S | AC-01..AC-07 |

## 5. Build Order
1. T1 - Implement pure functions in `vowels.py` first for testability.
2. T3 - Write pytest coverage for `vowels.py`.
3. T2 - Implement console loop in `app.py` using the tested functions.
4. T4 - Add/verify `requirements.txt` for pytest.
5. T5 - Document usage in README.
6. T6 - Final verification: outputs, tests, and repository cleanliness.

## 6. Quality & Definition of Done
Per acceptance criteria
- AC-01: Manual run: press Enter on empty input and enter spaces-only; confirm it prints exactly `Error: please enter a word.` each time and re-prompts.
- AC-02: Manual run with a known string (e.g., `Apple`) and confirm exact output `Vowels: 2` and correct count.
- AC-03: Unit test `count_vowels("ApPlE") == 2`.
- AC-04: Unit test `count_vowels("b!g d0g") == 1`.
- AC-05: Manual observation that after printing `Vowels: <n>` the process terminates without another prompt.
- AC-06: `pytest` passes locally/CI; tests cover `is_blank` and `count_vowels` required scenarios.
- AC-07: README steps are sufficient to install deps, run app, and run tests.

General DoD
- Output strings match Jira exactly (case, punctuation, spacing).
- No GUI or database dependencies introduced.
- CI (if configured) is green.

## 7. Risks & Mitigations
- R1: Output mismatch (extra whitespace/newlines or different wording) causing AC failure.
  - Mitigation: hardcode exact strings and validate manually.
- R2: Incorrect blank detection for whitespace-only inputs.
  - Mitigation: implement `is_blank` using `strip()` and unit test multiple whitespace patterns.
- R3: Case handling bug in vowel counting.
  - Mitigation: lowercase the text before counting and unit test mixed case.
- R4: Platform differences on Windows for running pytest/venv.
  - Mitigation: README includes simple, Windows-friendly commands; keep dependencies minimal.

## 8. Handoff to Design/Development
What to build
- `vowels.py`
  - `is_blank(text: str) -> bool`: returns True if `text.strip()` is empty.
  - `count_vowels(text: str) -> int`: counts occurrences of a,e,i,o,u in the entire text, case-insensitive; y is not counted; all other chars ignored.
- `app.py`
  - Repeatedly prompt for input.
  - If blank: print exactly `Error: please enter a word.` and continue.
  - If valid: compute count via `count_vowels` and print exactly `Vowels: <n>`, then exit.
  - Ctrl+C: allow default termination without extra handling beyond ensuring no additional prompts.
- `tests/test_vowels.py`
  - Pytest unit tests covering AC-required scenarios and a small set of additional edge cases.
- `requirements.txt`
  - Include pytest.
- `README.md`
  - Document install, run, and test commands.

Key decisions to follow
- Vowels: a,e,i,o,u only; case-insensitive; y excluded.
- Input validation: trim for blank check only; otherwise accept any characters.
- Output lines must match exactly.

Open questions
- None (all clarifications provided in Jira).

Recommended implementation order
- Implement and test `vowels.py` first, then wire into `app.py`, then finalize README.
