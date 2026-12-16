# Implementation Plan - EPMCDMETST-79939

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-79939
- Summary: Python console app prints multiplication table (1-10) with input validation + pytest + README
- Source of truth: Jira description, acceptance criteria (AC-01..AC-07), clarifications table Q-001..Q-005.

## 2. Scope Summary (in scope / out of scope)
In scope
- Python 3.12+ console app runnable as: python app.py on Windows 10/11.
- Prompt for a number, trim whitespace, validate as whole number (int), accept negatives and zero.
- On valid input: print multiplication table for i=1..10 as 10 lines, format: "<n> x <i> = <result>", then exit.
- On invalid input (empty/whitespace-only, decimals, letters, etc.): print exactly "Error: please enter a whole number." and re-prompt indefinitely.
- Ctrl+C exits quietly (no additional error message).
- Repo structure: app.py, table.py (parse_int, make_table), tests/test_table.py (pytest), requirements.txt (pytest), README.md.

Out of scope
- GUI, database.
- Packaging/distribution (installers, PyPI), any range other than 1..10.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (from Jira clarifications)
- D1: Target platform: Windows 10/11; Python 3.12+; run with python app.py (Q-001).
- D2: Input parsing: trim spaces; accept whole numbers only; negatives and zero allowed; decimals/letters/empty invalid (Q-002).
- D3: Output: exactly 10 lines, no header, each line exactly: <n> x <i> = <n*i> for i=1..10 (Q-003).
- D4: After one valid table print, the app ends (Q-004).
- D5: Invalid input message must be exactly: Error: please enter a whole number. then re-prompt; Ctrl+C exits quietly (Q-005).

Assumptions
- A1: None stated in Jira.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
| --- | --- | --- | --- | --- |
| T1 | Create docs plan only (this PR) with traceability and build order | None | S | AC-01..AC-07 (planning) |
| T2 | Implement table.py: parse_int(text) that trims whitespace and validates whole number; returns int or raises/returns None per design | T1 | S | AC-02, AC-03, AC-04, AC-06 |
| T3 | Implement table.py: make_table(n) returns list[str] of 10 formatted lines for i=1..10 | T2 | S | AC-01, AC-06 |
| T4 | Implement app.py: prompt loop, uses parse_int + make_table, prints lines, exits after first valid run; handles invalid inputs with exact error and re-prompt | T2,T3 | M | AC-01, AC-02, AC-03, AC-04 |
| T5 | Implement Ctrl+C quiet exit behavior in app.py (KeyboardInterrupt handling without extra prints) | T4 | S | AC-05 |
| T6 | Add pytest tests for parse_int: accepts trimmed ints incl negatives/zero; rejects empty/whitespace-only and non-integers | T2 | S | AC-06 (parse_int portions), AC-02, AC-03, AC-04 |
| T7 | Add pytest tests for make_table: returns exactly 10 strings; exact formatting and correct multiplication | T3 | S | AC-06 (make_table portions), AC-01 |
| T8 | Add requirements.txt including pytest | T1 | S | AC-07 |
| T9 | Add README.md with install + run + test instructions for Windows/Python 3.12+ | T1,T8 | S | AC-07 |
| T10 | Local/CI verification: run pytest, run app manually with valid/invalid samples; ensure ASCII-only and exact error/output strings | T4,T5,T6,T7,T9 | S | AC-01..AC-07 |

Notes
- T2 design choice: parse_int can either (a) return int or None or (b) raise ValueError. app.py will map failure to the required error message. Tests will align to the chosen behavior.

## 5. Build Order
1. table.py parse_int (T2)
2. table.py make_table (T3)
3. tests for table.py (T6, T7) to lock parsing and formatting
4. app.py core loop (T4)
5. app.py Ctrl+C behavior (T5)
6. requirements.txt + README.md (T8, T9)
7. Final verification (T10)

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done
- All acceptance criteria AC-01..AC-07 demonstrably met.
- pytest passes locally and in CI.
- No GUI usage, no database usage.
- Output strings match exact required formatting and error message (case and punctuation).
- README instructions are accurate for Windows 10/11 and Python 3.12+.
- Code is clean and minimal; functions are unit-tested.

Test coverage mapped to AC
- AC-01: Unit tests for make_table(n) covering a positive n (e.g., 3) and ensuring 10 exact lines; manual run of app.py verifying prints then exits.
- AC-02: Unit tests for parse_int with leading/trailing whitespace and negative values.
- AC-03: Unit tests for parse_int rejecting "" and "   ". Manual run verifying error message and re-prompt.
- AC-04: Unit tests for parse_int rejecting "3.14", "abc", "+-1" etc. Manual run verifying error message and re-prompt.
- AC-05: Manual verification: run app.py and press Ctrl+C at prompt; confirm immediate termination without extra prints.
- AC-06: tests/test_table.py includes parse_int and make_table tests; all pass.
- AC-07: README includes venv setup, pip install -r requirements.txt, python app.py, pytest.

## 7. Risks & Mitigations
- Risk: Output mismatch due to extra whitespace/newlines or different formatting.
  - Mitigation: Centralize formatting in make_table and assert exact strings in unit tests.
- Risk: Input parsing edge cases (leading +, internal spaces, newline behavior).
  - Mitigation: Define parse_int behavior strictly: strip() then int conversion; reject if strip() yields empty or if conversion fails; add tests for representative invalid inputs.
- Risk: Ctrl+C prints a traceback if not handled.
  - Mitigation: Catch KeyboardInterrupt in app.py main loop and exit silently.

## 8. Handoff to Design/Development
What to build
- Implement a small console app per Jira:
  - table.py with:
    - parse_int(text): strip whitespace; validate whole number; accept negatives and zero; reject empty/whitespace-only and non-integers.
    - make_table(n): produce 10 strings: "<n> x <i> = <n*i>" for i 1..10.
  - app.py:
    - Prompt user for input until parse_int succeeds.
    - On invalid input, print exactly: Error: please enter a whole number. then continue.
    - On valid input, print all lines from make_table(n) and exit.
    - Handle Ctrl+C by exiting quietly.
  - tests/test_table.py verifies parse_int and make_table.
  - requirements.txt includes pytest.
  - README.md documents setup and usage.

Key decisions to follow
- Use the exact output format and exact error message (including period) from Jira.
- Exit after one successful table print.
- Keep everything console-only.

Open questions
- None (Jira clarifications answered all).

Recommended implementation order
- Build table.py + unit tests first, then app.py loop + Ctrl+C behavior, then README/requirements, then final verification.
