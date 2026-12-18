# Implementation Plan - EPMCDMETST-80839

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80839
- Summary: Console app to convert input sentence to title case with validation loop
- Source of truth: Jira description, acceptance criteria (AC-01..AC-06), clarifications Q-001..Q-005, assumptions A1..A3.

Acceptance criteria in Jira:
- AC-01: Prompt text exact
- AC-02: Empty input validation loop
- AC-03: Title case output format
- AC-04: App folder + entrypoint
- AC-05: Tests present and runnable
- AC-06: README present

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app at apps/title_case/app.py runnable with: python apps/title_case/app.py
- Prompt exactly: Enter a sentence: 
- Validate input in a loop; on empty or whitespace-only input print: Error: please enter a sentence.
- Convert non-empty sentence to title case and print: Title: <text>
- Pytest tests that verify behavior
- README in apps/title_case describing run and test commands

Out of scope:
- GUI/web UI
- Locale-aware or style-guide title case rules beyond str.title() assumption
- Packaging/distribution (pip install, exe, etc.)

## 3. Decisions (from Clarifications) and Assumptions
Decisions/clarifications (from Jira):
- Q-001/A1: Title case uses Python built-in str.title().
- Q-002/A2: Whitespace-only input is treated as empty via sentence.strip() == "".
- Q-003/A3: Preserve punctuation/numbers; casing behavior is whatever str.title() produces.
- Q-004: On invalid input, print the error and re-prompt until valid.
- Q-005: Exact strings:
  - Prompt: Enter a sentence: 
  - Empty error: Error: please enter a sentence.
  - Success: Title: <text>

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|----------|
| W1 | Inspect repo test conventions (pytest config, layout) to align new tests (no behavior changes) | - | S | AC-05 |
| W2 | Define app structure: implement pure function title_case(text) and an input loop wrapper main() in apps/title_case/app.py (design only in this plan) | W1 | S | AC-01, AC-02, AC-03, AC-04 |
| W3 | Define console I/O contract details: exact prompt string, exact printed lines, and loop behavior for empty/whitespace input | W2 | S | AC-01, AC-02, AC-03 |
| W4 | Define pytest approach for interactive loop: patch builtins.input and capture stdout, including repeated prompts and error message, plus unit tests for title_case() | W3 | M | AC-01, AC-02, AC-03, AC-05 |
| W5 | Define README contents: prerequisites (Python 3.12+), run command, test command, expected behavior/examples | W2 | S | AC-06 |
| W6 | Define Definition of Done checklist and CI expectations (pytest green) | W4, W5 | S | AC-05, AC-06 |

## 5. Build Order
1. W1: Repo conventions (where tests live, how pytest is invoked in CI).
2. W2: App structure and function boundaries (logic vs I/O).
3. W3: Lock exact strings and loop semantics for deterministic tests.
4. W4: Test plan (unit + integration-ish console loop tests).
5. W5: README plan.
6. W6: Final DoD and verification steps.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Testing strategy (must be automated with pytest):
- AC-01 (prompt exact):
  - Test patches builtins.input and asserts input() was called with exactly "Enter a sentence: ".
- AC-02 (empty loop):
  - Test provides inputs ["", "   ", "hello"] and asserts stdout contains the error line for each empty/whitespace entry and ultimately prints Title: Hello.
- AC-03 (title output):
  - Unit tests for title_case() using representative strings (simple words, mixed case, punctuation) and expected output per str.title().
  - Console-level test asserts final printed line begins with exactly "Title: ".
- AC-04 (entrypoint path):
  - Repository contains apps/title_case/app.py; optionally a test that imports it.
- AC-05 (tests runnable):
  - Running pytest from repo root succeeds.
- AC-06 (README):
  - apps/title_case/README.md exists and includes run + test instructions.

Definition of Done:
- All ACs satisfied by implementation and covered by pytest.
- No extra scope added beyond Jira.
- CI (if present) passes; local: python -m pytest passes.
- Console I/O strings match exactly (including punctuation and spacing).

## 7. Risks & Mitigations
- Risk: str.title() has edge cases with apostrophes/hyphens (e.g., "rock'n'roll"), causing surprising outputs.
  - Mitigation: Tests should encode expected outputs based on str.title() (align with assumption A1) and keep examples simple unless explicitly required.
- Risk: Prompt and output strings mismatch due to whitespace/newline differences.
  - Mitigation: Centralize constants for strings; assert exact prompt argument and exact printed lines in tests.
- Risk: Interactive loop tests can be flaky if not isolating stdout.
  - Mitigation: Use pytest capsys/capfd and monkeypatch for input; keep main() return behavior deterministic.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- apps/title_case/app.py
  - A pure function title_case(sentence: str) -> str using sentence.title().
  - A main() that loops:
    - sentence = input("Enter a sentence: ")
    - if sentence.strip() == "": print("Error: please enter a sentence.") and continue
    - else: print(f"Title: {title_case(sentence)}") and exit
  - if __name__ == "__main__": main()
- tests:
  - Add pytest tests that cover prompt string, empty/whitespace loop, and title output.
- apps/title_case/README.md
  - How to run: python apps/title_case/app.py
  - How to test: pytest

Key decisions to follow:
- Title case rule is Python str.title() (A1).
- Empty includes whitespace-only (A2).
- Exact strings per AC-01/02/03.

Open questions:
- None beyond Jira; assumptions are explicitly documented in the story (A1-A3).

Recommended implementation order:
1. Implement title_case() unit-tested first.
2. Implement main() loop with exact prompt and outputs.
3. Add console-loop tests using monkeypatch/capsys.
4. Add README.
