# Implementation Plan - EPMCDMETST-79628

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-79628
- Summary: Console app: convert Celsius input to Fahrenheit with validation + tests + README
- Source of truth: Jira description, acceptance criteria (AC-01..AC-08), clarifications table (Q-001..Q-005 answers), and assumptions (A1..A2).

## 2. Scope Summary (in scope / out of scope)
In scope
- Python 3.12+ console app runnable on Windows 10/11 via `python app.py`.
- Prompt for Celsius input, trim spaces, validate numeric input.
- Convert using F = C * 9 / 5 + 32.
- Print output exactly as "<F> F" rounded to 1 decimal and exit after success.
- On invalid input (empty after trim or not a number), print exactly "Error: please enter a number." and prompt again (no retry limit).
- Ctrl+C exits quietly (no traceback / no extra output).
- Code structure: app.py, converter.py (parse_celsius, to_fahrenheit), tests/test_converter.py (pytest), requirements.txt (pytest), README.md.

Out of scope
- Fahrenheit-to-Celsius conversion, Kelvin or other units.
- GUI, database.
- Packaging/distribution beyond running `python app.py`.

## 3. Decisions (from Clarifications) and Assumptions
Decisions (from Jira clarifications)
- D1: Input is trimmed; whitespace-only is treated as empty and is invalid (Q-002).
- D2: Accept decimals and negatives; dot is the decimal separator (Q-003).
- D3: Output format is exactly "<F> F" with 1 decimal place and then exit (Q-004, Q-005).
- D4: On invalid input, print exactly "Error: please enter a number." and re-prompt, no retry limit (Q-001).
- D5: Ctrl+C exits quietly (AC-06).

Assumptions (from Jira)
- A1: Prompt text is not specified; choose a reasonable default (e.g., "Enter temperature in Celsius: ").
- A2: Scientific notation is not required by tests; behavior may follow Python float() but is not mandated.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Define console UX strings: prompt text (per A1), exact error text, exact output format; document in README and tests | None | S | AC-01, AC-04, AC-05, AC-08 |
| T-02 | Implement `converter.py`: `to_fahrenheit(c: float) -> float` and `parse_celsius(text: str) -> float` (trim, validate) | T-01 | S | AC-01, AC-02, AC-03, AC-04, AC-05, AC-07 |
| T-03 | Implement `app.py` loop: prompt, read input, call parse/convert, print formatted output, exit on success; handle KeyboardInterrupt to exit quietly | T-02 | S | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| T-04 | Add pytest unit tests in `tests/test_converter.py` for converter functions (as per AC-07) including whitespace trim and invalid cases | T-02 | S | AC-07 |
| T-05 | Add minimal console integration tests (optional but recommended) using monkeypatch/capsys to validate exact output and retry behavior, and KeyboardInterrupt handling | T-03 | M | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |
| T-06 | Add `requirements.txt` with pytest (pinned or compatible) and update project structure if needed | None | S | AC-07, AC-08 |
| T-07 | Write `README.md` with setup (venv), `pip install -r requirements.txt`, run app, run tests; state constraints (Windows, Python 3.12+, exact output) | T-01, T-06 | S | AC-08 |
| T-08 | CI/local checks: run `python -m compileall`, run `pytest`, ensure lint-free enough to pass (no extra tools required) | T-03, T-04, T-07 | S | AC-01..AC-08 |

## 5. Build Order
1. T-01 UX strings finalized (prompt/error/output).
2. T-02 Implement converter functions.
3. T-04 Unit tests for converter functions (fast feedback).
4. T-03 Implement app loop and KeyboardInterrupt behavior.
5. T-05 (Recommended) Console-level tests for retry and Ctrl+C behavior.
6. T-06 Add requirements.txt.
7. T-07 Write README instructions.
8. T-08 Run full verification.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
Definition of Done
- All acceptance criteria AC-01..AC-08 are demonstrably met.
- `pytest` passes locally and in CI (if present).
- No changes beyond story scope (no GUI, DB, extra units).
- Output strings match exactly for success and error messages.

Test coverage per AC
- AC-01: Unit test `to_fahrenheit(0) == 32.0`; optional integration test for app output "32.0 F".
- AC-02: Unit test `parse_celsius("  36.6  ") == 36.6` and formatting yields "97.9 F"; optional integration test for app output.
- AC-03: Unit test `to_fahrenheit(-40) == -40.0`; optional integration test for app output.
- AC-04: Integration test: empty/whitespace triggers error and re-prompt; unit test `parse_celsius` rejects whitespace.
- AC-05: Integration test: non-numeric triggers error and re-prompt; unit test `parse_celsius` rejects "abc".
- AC-06: Integration test: simulate KeyboardInterrupt during input and assert no traceback/output and clean exit.
- AC-07: Ensure tests exist and pass; cover required cases listed in AC-07.
- AC-08: Manual verification by following README steps to run app and tests.

## 7. Risks & Mitigations
- R1: Prompt text is unspecified and could be asserted by hidden tests.
  - Mitigation: Keep prompt minimal and stable (A1), and ensure hidden tests are likely focused on output/error lines rather than prompt; avoid extra prints.
- R2: Floating rounding edge cases (e.g., 1.005 style) may format unexpectedly.
  - Mitigation: Use Python formatting `f"{value:.1f}"` on the computed Fahrenheit float; prefer `round(value, 1)` only if needed but formatting is usually enough.
- R3: Ctrl+C behavior could accidentally print a newline or traceback.
  - Mitigation: Wrap input loop in try/except KeyboardInterrupt and `sys.exit(0)` without printing.
- R4: Parsing rules: scientific notation ambiguous (A2).
  - Mitigation: Use `float()` for parsing; document that scientific notation is not guaranteed; tests should not depend on it.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build
- `converter.py`
  - `parse_celsius(text)`:
    - `text = text.strip()`
    - If empty: raise ValueError
    - Parse to float; if parsing fails: raise ValueError
  - `to_fahrenheit(c)`:
    - Return `c * 9 / 5 + 32`
- `app.py`
  - Loop: prompt (A1), read input, parse, convert, print `f"{fahrenheit:.1f} F"`, exit.
  - On ValueError: print exactly `Error: please enter a number.` and continue loop.
  - On KeyboardInterrupt: exit quietly.
- Tests
  - Unit tests for `parse_celsius` and `to_fahrenheit` per AC-07.
  - Recommended: integration tests for `app.py` using monkeypatch/capsys.
- Docs
  - `requirements.txt` includes pytest.
  - `README.md` contains setup/run/test instructions.

Key decisions to follow
- Output must be exactly "<F> F" with 1 decimal place and nothing else on that line.
- Error must be exactly "Error: please enter a number." and must re-prompt.
- Trim input; whitespace-only is invalid.
- Program ends after successful conversion.

Open questions
- OQ-01: Prompt text is not specified by Jira; implement a simple prompt (A1) and avoid additional prints.
- OQ-02: Scientific notation acceptance is not specified (A2); using float() may accept it, but tests should not depend on it.

Recommended order
- Implement converter functions with unit tests first (T-02, T-04), then implement app loop and add integration tests (T-03, T-05), then docs (T-06, T-07).
