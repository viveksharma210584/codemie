# Coding Brief — EPMCDMETST-79526 (Python Even/Odd Console App)

## Branch
- `feature/EPMCDMETST-79526`

## Stack (must match Jira/plan/design)
- Language: **Python 3.12+**
- Runtime: **Windows 10/11 console**
- Test tool: **pytest**
- Dependencies: `requirements.txt` includes **pytest**
- Database: **None** (explicitly out of scope)
- GUI: **None** (explicitly out of scope)
- Packaging: **None** (explicitly out of scope)

## Goal (what to build)
Create a small console program run via `python app.py` that:
- Prompts user for input (prompt wording can be anything).
- Trims whitespace.
- Accepts whole numbers (integers) including **negative integers and zero**.
- Rejects: empty input, decimals like `3.5`, and non-numeric text like `abc`.
- On invalid input: print **exactly** `Error: please enter a whole number.` and prompt again (no retry limit).
- On valid input: print **exactly** `Even` or `Odd` on its own line, then **exit** with code 0.
- Ctrl+C exits quietly (no traceback).

Assumption in Jira: leading `+` (e.g., `+7`) is valid after trimming (Python `int()` behavior). Implement accordingly.

## Folders & Files to Create
```
app.py
parity.py
requirements.txt
README.md
tests/
  test_parity.py
```

## Modules / Functions (per design)
### `parity.py`
- `parse_int(text) -> int`
  - Trim whitespace.
  - Validate whole-number integer string (allow `-` and `+` sign, then digits).
  - Reject empty (after trim), decimals, non-numeric text.
  - On invalid, raise `ValueError` (recommended for clarity in tests + app loop).
- `parity(n: int) -> str`
  - Return `"Even"` if `n % 2 == 0` else `"Odd"` (works for negatives and zero).

### `app.py`
- Contains input loop and is the entry point.
- Repeatedly:
  - reads input with a prompt,
  - calls `parse_int`,
  - prints exact error string and continues on `ValueError`,
  - prints exact parity string and exits on success.
- Wrap loop to catch `KeyboardInterrupt` and exit cleanly without printing anything extra (no traceback).

## Tests (`pytest`)
Create `tests/test_parity.py` with unit tests covering:
- `parity()`:
  - even positive, odd positive, zero, negative even, negative odd
- `parse_int()`:
  - trims whitespace (`"   0  "` valid)
  - negative valid (`"-3"`)
  - plus-sign valid (`"+7"`) (assumption)
  - invalid: empty `""`, whitespace-only `"   "`, decimals `"3.5"`, letters `"abc"`

Optional but recommended (to protect exact-output requirements):
- CLI behavior test using `monkeypatch` + `capsys` to simulate invalid → retry → valid and assert exact output lines.

## Acceptance Criteria Checklist (must be covered)
- Input `2` prints `Even` and exits.
- Input `-3` prints `Odd` and exits.
- Input `"   0  "` trims and prints `Even` and exits.
- Empty input prints exact error and prompts again.
- Inputs `3.5` and `abc` print exact error and prompts again.
- Ctrl+C exits without traceback.
- Repo contains required files.
- `pytest` passes and covers both `parse_int()` and `parity()`.

---

## PROMPT 1 — Project skeleton (no DB)
Paste to codemie-claude:

Create the project skeleton for Jira story EPMCDMETST-79526 (Python 3.12+, Windows console app). Do NOT use Git commands.

Requirements:
- Create these files/folders:
  - app.py
  - parity.py
  - tests/test_parity.py
  - requirements.txt (must include pytest)
  - README.md (can be placeholder for now)
- No database folder and no SQLite scripts (database is explicitly out of scope).
- Keep code minimal but runnable.
- Ensure tests folder is recognized by pytest.

Output:
- Provide the full contents of each created file.

## PROMPT 2 — Core logic + validation + unit tests
Paste to codemie-claude:

Implement core logic for EPMCDMETST-79526.

In parity.py implement:
- parse_int(text) -> int:
  - trim whitespace
  - accept integers including negative and zero
  - reject empty after trim, decimals like "3.5", and non-numeric text like "abc"
  - allow leading "+" as valid (assumption; Python int accepts it)
  - on invalid input raise ValueError
- parity(n: int) -> str:
  - return exactly "Even" if n % 2 == 0 else "Odd" (works for negatives and zero)

In tests/test_parity.py add pytest unit tests:
- parity(): positive even/odd, zero, negative even/odd
- parse_int(): trims whitespace, accepts "-3", accepts "+7", rejects "" and "   ", rejects "3.5", rejects "abc"

Constraints:
- Tests must assert exact strings for parity() results.
- Do not add any dependencies beyond pytest.
- Provide updated full file contents for parity.py and tests/test_parity.py.

## PROMPT 3 — Console app loop (UI) + Ctrl+C behavior
Paste to codemie-claude:

Implement app.py for EPMCDMETST-79526.

Behavior:
- Run via: python app.py
- Prompt user for input (prompt text can be anything).
- Read input, pass to parse_int from parity.py.
- If parse_int raises ValueError:
  - print EXACTLY: Error: please enter a whole number.
  - then prompt again (no retry limit)
- If parse_int returns an int:
  - compute result = parity(n)
  - print EXACTLY "Even" or "Odd" on its own line
  - exit with code 0 immediately after printing
- Ctrl+C (KeyboardInterrupt) should exit quietly (no traceback, no extra output).

Also add (recommended) one pytest test in tests/test_parity.py (or a new tests/test_app.py if you prefer) that simulates:
- user enters "abc" then "2"
- assert output contains exactly one error line then "Even"
Use monkeypatch to override builtins.input and capsys to capture stdout. Ensure the test is robust and doesn’t hang.

Output:
- Provide full updated contents of app.py
- Provide any updated/added test file contents.

## PROMPT 4 — Run tests, fix failures, finalize README, verify AC coverage
Paste to codemie-claude:

Finalize EPMCDMETST-79526 end-to-end.

Tasks:
1) Review the code and tests for correctness and Windows/Python 3.12 compatibility.
2) Ensure all pytest tests pass; if you find failures or edge cases, fix them by updating code/tests accordingly.
3) Write README.md with:
   - prerequisites: Windows 10/11, Python 3.12+
   - install deps: pip install -r requirements.txt
   - run: python app.py
   - test: pytest
   - brief description of behavior and exact output strings
4) Verify every acceptance criterion from the Jira story is covered by either tests or clearly described behavior.
   - Ensure exact strings: "Even", "Odd", and "Error: please enter a whole number."
   - Ensure Ctrl+C exits without traceback (document it and keep the handler in app.py)

Output:
- Provide full final contents of README.md
- Provide any final edits to app.py/parity.py/tests if needed
- Provide a short checklist mapping each Jira acceptance criterion to a test name or implementation note.