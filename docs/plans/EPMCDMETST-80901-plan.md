# Implementation Plan - EPMCDMETST-80901

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-80901
- Summary: Console app to find maximum whole number from comma-separated input
- Source of truth: Jira description, acceptance criteria AC-01..AC-07, clarifications Q-001..Q-005, assumption A1.

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python console app under apps/max_finder, runnable with: python apps/max_finder/app.py (Windows 10/11, Python 3.12+).
- Prompt repeatedly with exact prompt text: Enter numbers: 
- Parse comma-separated whole numbers allowing whitespace around entire input and each value.
- Allow negatives and zero.
- On valid input: print exactly "Max: <n>" and exit code 0.
- On invalid input (empty input, empty values like 3,,5, decimals, letters): print exact error and reprompt.
- Ctrl+C (KeyboardInterrupt) or EOF exits quietly with code 0.
- Add README and pytest tests within apps/max_finder.

Out of scope:
- GUI
- Database
- Packaging/distribution
- Any files required for this feature outside apps/max_finder

## 3. Decisions (from Clarifications) and Assumptions
Decisions (Clarifications):
- Prompt must be exactly "Enter numbers: " including trailing space. (Q-001)
- Trimming rules: strip whitespace around whole input and each comma-separated token. (Q-002)
- Valid numbers: whole numbers (integers), including negatives and zero; single number allowed. (Q-002)
- Invalid inputs include: empty input, empty tokens (e.g., 3,,5), decimals (e.g., 1.2), letters (e.g., a,2). (Q-002, AC-05)
- On valid input: print exactly "Max: <n>" and exit 0. (Q-003)
- On invalid input: print exactly "Error: please enter whole numbers separated by commas." and reprompt. (Q-003)
- Ctrl+C or EOF: exit quietly with code 0 and no additional output. (Q-004)
- All artifacts must remain inside apps/max_finder; out-of-scope items remain out. (Q-005)

Assumptions:
- A1: README filename can be README.md (or equivalent) as long as it is a README located within apps/max_finder.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Create folder structure under apps/max_finder (app.py, README.md, tests package) ensuring no files needed outside folder | - | S | AC-07 |
| T-02 | Implement parsing helper (pure function) that validates input per rules: strip whole string, split by ',', strip tokens, reject empty string or empty token, reject non-integer tokens, return list[int] | T-01 | S | AC-02, AC-03, AC-04, AC-05 |
| T-03 | Implement console loop in app.py: prompt exactly, call parser, on success compute max and print exact output then exit 0; on invalid print exact error and continue; handle KeyboardInterrupt/EOF to exit quietly 0 | T-02 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| T-04 | Write pytest unit tests for parsing helper: whitespace cases, single number, negatives/zero, invalid inputs (empty, 3,,5, decimals, letters), ensuring correct exceptions/return | T-02 | M | AC-02, AC-03, AC-04, AC-05 |
| T-05 | Write pytest tests for CLI behavior using monkeypatch/capsys: prompt text, reprompt after invalid, success output, quiet exit on EOF/KeyboardInterrupt | T-03 | M | AC-01, AC-02, AC-03, AC-05, AC-06 |
| T-06 | Add README.md with run instructions, input format rules, examples, how to run tests (pytest) | T-01 | S | AC-07 |
| T-07 | Local/CI verification checklist: run pytest, lint if present, ensure output strings exact, ensure exits are code 0, verify no changes outside apps/max_finder | T-04, T-05, T-06 | S | AC-01..AC-07 |

## 5. Build Order
1. T-01: Create folder structure under apps/max_finder.
2. T-02: Implement parsing helper as a pure function (testable).
3. T-04: Add unit tests for the parser.
4. T-03: Implement console loop and I/O behavior in app.py.
5. T-05: Add CLI-level tests (monkeypatch input, capture output).
6. T-06: Write README.md.
7. T-07: Final verification.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done:
- All acceptance criteria AC-01..AC-07 satisfied.
- Tests (pytest) added and passing.
- Strings are exact:
  - Prompt: "Enter numbers: "
  - Success: "Max: <n>" (newline allowed as printed by print)
  - Error: "Error: please enter whole numbers separated by commas."
- Reprompt occurs after any invalid input; success exits immediately with code 0.
- Ctrl+C (KeyboardInterrupt) and EOF exit quietly with code 0 (no additional output).
- All required artifacts (app.py, README, tests) live under apps/max_finder.
- PR contains only changes needed for this feature; no out-of-scope additions (no packaging, no GUI).

Test mapping to ACs:
- AC-01: CLI test asserts prompt string used for input.
- AC-02: Parser tests + CLI test for "3, 8 ,1" => "Max: 8".
- AC-03: Parser tests + CLI test for "42" => "Max: 42".
- AC-04: Parser tests + CLI test for "-5, 0, -2" => "Max: 0".
- AC-05: Parser tests for invalid tokens; CLI test verifies error printed then reprompt.
- AC-06: CLI tests simulate EOFError/KeyboardInterrupt and assert no output.
- AC-07: Repo structure check (manual/review) plus README and tests exist under apps/max_finder.

## 7. Risks & Mitigations
- Risk: Off-by-one exactness in prompt/output/error strings causing tests to fail.
  - Mitigation: Centralize constants for prompt/success/error; write tests asserting exact strings.
- Risk: Windows console EOF behavior differences (Ctrl+Z) and newline differences.
  - Mitigation: Handle EOFError, KeyboardInterrupt explicitly; assert output content rather than platform-specific newline nuances.
- Risk: Ambiguity between "trim whole input" and token trimming could allow empty tokens accidentally.
  - Mitigation: Explicitly reject any token that becomes empty after stripping.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- apps/max_finder/app.py
  - Contains a small, testable parser function plus a main loop.
  - Prompts with "Enter numbers: ", validates and parses integers separated by commas.
  - On success: prints "Max: <n>" and exits 0.
  - On invalid input: prints "Error: please enter whole numbers separated by commas." and repeats.
  - On EOFError/KeyboardInterrupt: exits quietly with code 0.
- apps/max_finder/README.md
  - How to run: python apps/max_finder/app.py
  - Examples of valid and invalid input
  - How to run tests: pytest (from repo root)
- apps/max_finder/tests/
  - Unit tests for parser
  - CLI behavior tests (monkeypatch builtins.input, capsys)

Key decisions to follow:
- Exact prompt and output/error strings per AC.
- Reject empty input and empty tokens (3,,5).
- Allow whitespace around tokens, negatives, and zero.

Open questions:
- None (requirements and clarifications fully specified in Jira).

Recommended order:
- Implement parser + unit tests first, then console loop, then CLI tests, then README.
