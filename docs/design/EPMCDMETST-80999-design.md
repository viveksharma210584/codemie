# Technical Design - EPMCDMETST-80999

## 1. Architecture

### Context
A small Python console application that repeatedly prompts the user for a comma-separated list of whole numbers, validates the input (including whitespace trimming), prints the total in a specific format, and exits on success.

### Components
- Console UI: stdin/stdout prompt-loop.
- Parser/validator: pure functions to validate and sum integers.
- Tests: pytest unit tests for parsing and loop behavior.
- Documentation: README with run/test instructions.

### Stack
- Language/runtime: Python 3.12+
- UI: Standard console I/O (builtins.input / print)
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  U[User] -->|types input| APP[apps/sum_numbers/app.py]
  APP -->|reads| STDIN[(stdin)]
  APP -->|writes| STDOUT[(stdout)]
  APP --> PARSE[parse_and_sum(raw: str)]
  PARSE --> APP
  TESTS[pytest tests] -->|imports/calls| PARSE
  TESTS -->|executes| APP
```

### Key decisions
- Decision: Use a pure parsing function that returns either an integer sum or an error.
  - Reason: Simplifies unit testing and ensures exact validation behavior.
- Decision: Keep user-facing strings as constants.
  - Reason: Ensures exact prompt and message matching per acceptance criteria.
- Decision: Treat signed integers as valid whole numbers.
  - Reason: Explicit AC-06 and Jira assumption A1.
- Decision: Treat empty tokens from splitting on commas as invalid.
  - Reason: Explicit AC-05 and Jira assumption A2.

## 2. High-Level Design

### Main user flow
- App starts.
- Loop:
  - Prompt with exact text `Enter numbers: `.
  - Read input.
  - Trim full input.
  - Validate/sum comma-separated tokens (trim each token).
  - If invalid/empty: print exact error message and repeat.
  - If valid: print `Sum: <n>` and exit.

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py (main loop)
  participant P as parse_and_sum

  loop Until valid input
    A->>U: Prompt "Enter numbers: "
    U->>A: raw input line
    A->>P: parse_and_sum(raw)
    alt invalid or empty
      P-->>A: error
      A->>U: Print "Error: please enter whole numbers separated by commas."
    else valid
      P-->>A: total (int)
      A->>U: Print "Sum: <n>"
      A-->>U: Exit
    end
  end
```

### Components affected
- New/updated folder: `apps/sum_numbers/`
  - `app.py`
  - `README.md`
  - `tests/` (pytest)

## 3. Low-Level Design

### Files / modules
- `apps/sum_numbers/app.py`
- `apps/sum_numbers/tests/test_parser.py`
- `apps/sum_numbers/tests/test_app_loop.py`
- `apps/sum_numbers/README.md`

### app.py design

#### Constants (exact user-facing strings)
- PROMPT = `Enter numbers: `
- ERROR_MESSAGE = `Error: please enter whole numbers separated by commas.`

Note: Success line format is exactly `Sum: <n>`.

#### Functions

1) `def parse_and_sum(raw: str) -> int:`
- Purpose: Parse a raw input line and return the integer sum if valid; raise `ValueError` if invalid.
- Steps:
  - `s = raw.strip()`
  - If `s == ""`: raise `ValueError`
  - `parts = s.split(",")`
  - For each `p` in `parts`:
    - `token = p.strip()`
    - If `token == ""`: raise `ValueError` (covers `1,,2`, `,1`, `1,2,`)
    - Try `value = int(token)`; on exception raise `ValueError`
  - Return sum of values
- Validation rules (covers AC):
  - Trims whitespace around full input and each item (AC-02).
  - Rejects empty input after trimming (AC-03).
  - Rejects any non-integer token like `2.5` (AC-04).
  - Rejects empty items (AC-05).
  - Accepts signed integers like `-3`, `+5` via Python `int()` (AC-06).

2) `def run() -> None:`
- Purpose: Interactive loop.
- Steps:
  - `while True:`
    - `raw = input(PROMPT)`
    - `try: total = parse_and_sum(raw)`
    - `except ValueError:`
      - `print(ERROR_MESSAGE)`
      - `continue`
    - `print(f"Sum: {total}")`
    - `return`

3) `def main() -> None:`
- Calls `run()`.

4) Module entrypoint
- `if __name__ == "__main__": main()`

#### Edge cases
- Leading/trailing whitespace: `"  3, 8  "` -> valid sum 11.
- Multiple spaces around tokens: `"1,   2,3"` -> valid.
- Empty tokens: `"1,,2"`, `"1,2,"`, `",1"` -> invalid (error + re-prompt).
- Decimal/scientific: `"1,2.5,3"`, `"1,1e3"` -> invalid.
- Signed integers: `"-3,+5,10"` -> valid sum 12.

### Exact user-facing messages (verbatim)
- Prompt (input): `Enter numbers: `
- Error (printed on invalid input): `Error: please enter whole numbers separated by commas.`
- Success (printed once valid): `Sum: <n>` where `<n>` is the integer total.

### Test approach (per acceptance criterion)

Test framework: pytest.

- AC-01: test that `parse_and_sum("1,2,3") == 6` and/or run loop with input `1,2,3` prints `Sum: 6`.
- AC-02: test that `parse_and_sum("  3, 8  ") == 11`.
- AC-03: loop test with inputs `["   ", "1,2,3"]`:
  - Captured stdout contains the exact error line once, then `Sum: 6`.
  - Ensure `input` was called twice with exact prompt.
- AC-04: loop test with inputs `["1,2.5,3", "1,2,3"]`:
  - Captured stdout includes the exact error line then `Sum: 6`.
- AC-05: parametrized loop test for `"1,,2"`, `"1,2,"`, `",1"` followed by a valid input.
- AC-06: test that `parse_and_sum("-3,+5,10") == 12`.
- AC-07: tests located under `apps/sum_numbers/tests` and run via `pytest`.
- AC-08: README presence checked by repository review; optional test can assert file exists, but not required.

Implementation detail for loop tests:
- Monkeypatch `builtins.input` with an iterator.
- Record prompt arguments to verify exact `Enter numbers: ` prompt is used.
- Use `capsys.readouterr()` to assert printed lines include exact strings.

## 4. Wireframes

### State: Initial prompt
```
(Program waits for user input)
Enter numbers: _
```

### State: Error and re-prompt
```
Error: please enter whole numbers separated by commas.
Enter numbers: _
```

### State: Success and exit
```
Sum: <n>
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3 (parse_and_sum, run), tests per AC
- AC-02: Sections 3 (whitespace trimming), tests per AC
- AC-03: Sections 2 (loop), 3 (validation + exact error), tests per AC
- AC-04: Sections 3 (int-only parsing), tests per AC
- AC-05: Sections 3 (reject empty tokens), tests per AC
- AC-06: Sections 3 (signed integers via int), tests per AC
- AC-07: Section 3 (test approach)
- AC-08: Section 1/3 (README noted), and README content to be implemented

### Assumptions
(From Jira story; no new scope)
- A1: Signed whole numbers (e.g., `-3`, `+3`) are accepted if they parse as Python `int` after trimming.
- A2: Empty items after splitting by commas are invalid (e.g., `1,,2`, `1,2,`, `,1`).
- A3: After printing a valid `Sum: <n>`, the program exits.
- A4: Ctrl+C / EOF ends the program with default behavior (no custom messaging).

### Open Questions
- None (requirements and assumptions are specified in the Jira story and plan).
