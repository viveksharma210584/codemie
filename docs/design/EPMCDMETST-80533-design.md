# Technical Design - EPMCDMETST-80533

## 1. Architecture

### Context
This story adds a small Windows CLI application executed via `python app.py` that reads a user-entered number, validates it, prints the square using an exact output format, and exits. On invalid input it prints an exact error line and re-prompts. Ctrl+C exits quietly.

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Components
- `app.py`: CLI entrypoint and interactive loop.
- `square.py`: pure(ish) domain logic (parse, square, format).
- `tests/test_square.py`: unit tests for `square.py` + CLI behavior tests via subprocess.

### Component diagram
```mermaid
flowchart TD
  U[User
(Windows CMD/PowerShell)] -->|types input| APP[app.py
CLI loop]
  APP -->|parse_number(text)| SQ[square.py]
  APP -->|square(n)| SQ
  APP -->|format_result(n)| SQ
  APP -->|prints| U

  T[pytest] -->|unit tests| SQ
  T -->|subprocess CLI tests| APP
```

### Key decisions
- Decision: No additional prompt text (beyond the specified success/error lines).
  - Reason: Assumption A1 and tests will validate exact output.
- Decision: Accept numbers with optional leading `-` and optional decimal portion using `.`; reject empty/non-numeric.
  - Reason: Jira clarification D2 / AC-04.
- Decision: Format whole-number squares without trailing `.0`.
  - Reason: AC-05.
- Decision: Ctrl+C terminates without printing anything additional.
  - Reason: AC-06.

## 2. High-Level Design

### Main user flow
- App starts.
- Repeatedly:
  - Read a line from stdin.
  - Trim spaces.
  - If valid numeric input:
    - Compute square.
    - Format.
    - Print `Square: <result>` exactly and exit.
  - Else:
    - Print `Error: please enter a number.` exactly and continue.
- If Ctrl+C while waiting for input: exit immediately with no output.

### Sequence diagram
```mermaid
sequenceDiagram
  actor User
  participant App as app.py
  participant Sq as square.py

  User->>App: launch: python app.py
  loop until valid
    App->>User: (waits for input)
    User->>App: line of text
    App->>Sq: parse_number(text)
    alt valid number
      Sq-->>App: n
      App->>Sq: square(n)
      Sq-->>App: n2
      App->>Sq: format_result(n2)
      Sq-->>App: result_text
      App->>User: print "Square: <result_text>"
      App-->>User: process exits
    else invalid
      Sq-->>App: None / raises ValueError
      App->>User: print "Error: please enter a number."
    end
  end
  Note over App,User: Ctrl+C during input => exit quietly
```

### Components affected
- New/updated files:
  - `app.py`
  - `square.py`
  - `tests/test_square.py`
  - `requirements.txt`
  - `README.md`

## 3. Low-Level Design

### Module: `square.py`

#### `parse_number(text: str) -> float | int`
Purpose: Convert raw user input into a numeric value after trimming spaces, enforcing the input rules.

Proposed behavior (strict, minimal scope):
- `text_stripped = text.strip()`.
- If `text_stripped == ""`: invalid.
- Accept patterns:
  - Integer: `-?\d+`
  - Decimal: `-?\d+\.\d+`
- Reject any other form, including commas, multiple dots, missing integer part (e.g., `.5`), trailing dot (e.g., `3.`), plus sign, or scientific notation, unless explicitly allowed by the pattern.
- Return type:
  - If integer pattern: return `int(text_stripped)`
  - If decimal pattern: return `float(text_stripped)`

Notes:
- Using a regex keeps behavior deterministic and aligned with the explicit requirements (dot separator only).

Edge cases:
- Input like `"  -3  "` => valid.
- Input like `"1,5"` => invalid (A2).
- Input like `"1e3"` => invalid (A3: not required).

#### `square(n: float | int) -> float | int`
Purpose: Compute square.
- Implementation: `return n * n`

#### `format_result(n: float | int) -> str`
Purpose: Format computed square per AC-05.

Rules:
- If the value is mathematically a whole number, return without trailing `.0`.
  - For `int` input: return `str(n)`.
  - For `float`: if `n.is_integer()` then return `str(int(n))`.
- Otherwise return a string representation without introducing extra formatting.
  - Minimal approach: `str(n)`.

Risks/notes:
- Floating point artifacts (e.g., `0.1` squared) are possible; story tests focus on provided examples and whole-number detection. Keep tests aligned to AC examples.

### Module: `app.py`

Entrypoint behavior:
- Implement a loop:
  1. Read input using `input()`.
  2. Call `parse_number`.
  3. If valid:
     - `result = square(n)`
     - `result_text = format_result(result)`
     - Print exactly one line:
       - Success message (exact): `Square: <result>`
     - Exit.
  4. If invalid:
     - Print exactly one line:
       - Error message (exact): `Error: please enter a number.`
     - Continue.

Ctrl+C handling:
- Catch `KeyboardInterrupt` around the input loop and exit without printing anything.

User-facing messages (verbatim; must match exactly)
- Success:
  - `Square: <result>`
- Error:
  - `Error: please enter a number.`

### Tests: `tests/test_square.py`

Testing approach mapped to acceptance criteria:
- AC-01 Valid integer input
  - Subprocess run `python app.py`, send `"4\n"` on stdin.
  - Assert stdout exactly equals `"Square: 16\n"`.
  - Assert process exits.
- AC-02 Valid decimal input
  - Subprocess send `"1.5\n"`, assert `"Square: 2.25\n"`.
- AC-03 Negative number input
  - Subprocess send `"-3\n"`, assert `"Square: 9\n"`.
- AC-04 Invalid input re-prompt
  - Subprocess send `"abc\n4\n"`.
  - Assert stdout exactly equals:
    - `Error: please enter a number.\nSquare: 16\n`
  - Also include empty input case (`"\n4\n"`) to validate empty treated as invalid.
- AC-05 Result formatting
  - Unit tests for `format_result`:
    - `format_result(16.0) == "16"`
    - `format_result(2.25) == "2.25"`
- AC-06 Ctrl+C behavior
  - Spawn process, wait until it is ready for input, send interrupt.
  - Assert no stdout/stderr output.
  - Platform note: Windows Ctrl+C delivery differs; use `signal.CTRL_C_EVENT` where available and appropriate subprocess creation flags, otherwise mark test as skipped with a clear reason when the signal cannot be delivered reliably.
- AC-07 Project files and tests
  - Repository contains required files; `pytest` test suite covers all above.

### Validation summary
- Trim spaces: `strip()`.
- Numeric allowed: optional leading `-`, digits, optional `.digits`.
- Invalid: empty string after trim, non-numeric.

## 4. Wireframes

### State A: Waiting for input (no prompt text)
```
[Program running; cursor waiting for user input]

> _
```

### State B: Invalid input then re-prompt
```
Error: please enter a number.
> _
```

### State C: Valid input and exit
```
Square: <result>
[program terminates]
```

### State D: Ctrl+C exit
```
[User presses Ctrl+C]
[program terminates with no additional output]
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 -> HLD (main flow), LLD app.py, Tests AC-01
- AC-02 -> HLD (main flow), LLD app.py/square.py formatting, Tests AC-02
- AC-03 -> HLD, LLD parse/compute, Tests AC-03
- AC-04 -> HLD loop, LLD parse validation + error message, Tests AC-04
- AC-05 -> LLD `format_result`, Tests AC-05
- AC-06 -> HLD Ctrl+C note, LLD Ctrl+C handling, Tests AC-06
- AC-07 -> Architecture components list, LLD tests + repo files

### Assumptions (from Jira)
- A1: No additional prompt text is required/validated besides the specified success/error output lines.
- A2: Decimal separator is `.` only; commas are non-numeric.
- A3: Scientific notation is not required.

### Open Questions
- OQ1: Should `+3`, `.5`, `3.`, or `1e3` be treated as valid? Current LLD rejects these to stay strict and aligned with examples.
- OQ2: Should `format_result` use Decimal for stable formatting beyond the examples, or is float acceptable? Current approach uses float/int and minimal string conversion.
- OQ3: CI environment for Ctrl+C subprocess test: is it executed on Windows runners (preferred) or on Linux? Ctrl+C simulation strategy may need conditional handling.
