# Technical Design - EPMCDMETST-79951

## 1. Architecture

### Context
A small Windows 10/11 command-line Python application that repeatedly prompts the user for a year, validates the input, determines whether it is a leap year, prints an exact message, and exits. Invalid input prints an exact error message and reprompts with no retry limit. Ctrl+C exits quietly.

### Stack
- Language/runtime: Python 3.12+
- UI: Windows console (stdin/stdout) CLI, run via `python app.py`
- Test framework: pytest

### Components
- app.py: CLI entry point; input loop; prints exact user-facing messages
- leap.py: pure logic helpers
  - parse_year(text): sanitize + validate input, returns int or raises
  - is_leap(year): leap-year predicate
- tests/test_leap.py: unit tests (pytest)

### Component diagram
```mermaid
flowchart TD
  User[Windows user
(Command Prompt / PowerShell)] -->|types year / Ctrl+C| App[app.py
CLI loop]
  App -->|parse_year(text)| Leap[leap.py]
  Leap -->|int year or error| App
  App -->|is_leap(year)| Leap
  App -->|prints result/error| User

  Tests[pytest
tests/test_leap.py] --> Leap
```

### Key decisions
- Decision: Keep input parsing/validation in `leap.py` (parse_year) and I/O loop in `app.py`.
  - Reason: Separates pure logic from side effects, making unit testing straightforward.
- Decision: Use exceptions to signal invalid input from parse_year.
  - Reason: Simplifies the I/O loop: try/except around parse + compute.
- Decision: Implement leap-year logic manually (no date libraries).
  - Reason: Explicitly required by out-of-scope constraints.

## 2. High-Level Design

### Main user flow
- User runs `python app.py`.
- App prompts for input and reads a line.
- If Ctrl+C occurs while waiting, exit immediately with no output.
- App trims the input and validates it is a whole number in range 1..9999.
  - If invalid: print the exact error message and prompt again.
  - If valid: compute leap-year status, print the exact result message, and exit.

### Sequence diagram
```mermaid
sequenceDiagram
  actor U as User
  participant A as app.py
  participant L as leap.py

  U->>A: python app.py
  loop Until valid input
    A->>U: prompt for year
    U->>A: input line (or Ctrl+C)
    alt Ctrl+C
      A-->>U: (no output)
      A-->>U: process exits
    else normal input
      A->>L: parse_year(text)
      alt invalid
        L-->>A: raise ValueError
        A->>U: print "Error: please enter a valid year."
      else valid year
        L-->>A: year:int
        A->>L: is_leap(year)
        L-->>A: bool
        alt true
          A->>U: print "Leap year"
        else false
          A->>U: print "Not a leap year"
        end
        A-->>U: process exits
      end
    end
  end
```

Components affected: `app.py`, `leap.py`, `tests/test_leap.py`, plus `requirements.txt` and `README.md` (documentation).

## 3. Low-Level Design

### 3.1 Files and modules

#### leap.py
Purpose: pure parsing/validation + leap-year logic.

Functions:

```python
from __future__ import annotations


def parse_year(text: str) -> int:
    """Parse and validate a year from user input.

    Rules:
    - Trim leading/trailing whitespace.
    - Accept whole numbers only.
    - Accept range 1..9999 inclusive.

    Returns:
        Validated year as int.

    Raises:
        ValueError: if the input is invalid.
    """


def is_leap(year: int) -> bool:
    """Return True if year is a leap year using Gregorian rules.

    Rule:
    - divisible by 4
    - except centuries (divisible by 100) are not leap years
    - unless divisible by 400
    """
```

Implementation details:
- parse_year:
  - `s = text.strip()`
  - Reject if `s == ""`.
  - Reject if not all digits (`s.isdigit()` must be True).
    - This rejects negatives ("-1"), decimals ("2024.0"), letters ("abc"), and mixed content.
  - Convert: `year = int(s)`
  - Range check: `1 <= year <= 9999`; otherwise reject.
  - On any rejection: raise `ValueError`.
- is_leap:
  - If `year % 400 == 0`: True
  - Else if `year % 100 == 0`: False
  - Else: `year % 4 == 0`

Edge cases explicitly handled:
- Leading/trailing spaces: " 2024 " -> valid.
- Empty or whitespace-only input -> invalid.
- Internal spaces: "20 24" -> invalid (not all digits).
- Plus sign: "+2024" -> invalid (not all digits).
- Very large numeric strings: would parse to int but rejected by range > 9999.

#### app.py
Purpose: user interaction loop and exact user-visible messages.

Constants (must match exactly):
- SUCCESS_LEAP = "Leap year"
- SUCCESS_NOT_LEAP = "Not a leap year"
- ERROR_INVALID = "Error: please enter a valid year."

Behavior:
- Repeatedly prompt/read.
- On valid parse:
  - If is_leap(year) True: print exactly `Leap year` then exit.
  - Else: print exactly `Not a leap year` then exit.
- On invalid parse (ValueError):
  - print exactly `Error: please enter a valid year.` then continue loop.
- On KeyboardInterrupt:
  - exit immediately with no additional output (no error line, no traceback).

Function-level sketch:

```python
from __future__ import annotations

from leap import is_leap, parse_year

SUCCESS_LEAP = "Leap year"
SUCCESS_NOT_LEAP = "Not a leap year"
ERROR_INVALID = "Error: please enter a valid year."


def main() -> None:
    """CLI loop. Exits on first valid year or Ctrl+C."""
    try:
        while True:
            text = input("Enter year: ")
            try:
                year = parse_year(text)
            except ValueError:
                print(ERROR_INVALID)
                continue

            if is_leap(year):
                print(SUCCESS_LEAP)
            else:
                print(SUCCESS_NOT_LEAP)
            return
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
```

Notes:
- Prompt string is not specified by the story; it is not validated by acceptance criteria. Any prompt is acceptable as long as it does not violate Ctrl+C and message requirements.
- Ctrl+C must not print anything; keep KeyboardInterrupt handler free of prints.

#### tests/test_leap.py
Purpose: unit tests for leap-year logic, plus parsing tests for validation confidence.

Tests (minimum required by AC-07):
- is_leap(2000) is True
- is_leap(1900) is False
- is_leap(2024) is True
- is_leap(2023) is False

Additional recommended tests (supports AC-03..AC-05):
- parse_year(" 2024 ") == 2024
- parse_year("") raises ValueError
- parse_year("abc") raises ValueError
- parse_year("2024.0") raises ValueError
- parse_year("0") raises ValueError
- parse_year("-1") raises ValueError
- parse_year("10000") raises ValueError

No subprocess/integration tests are required by AC; keep tests stable and fast.

### 3.2 Validation rules and exact user-facing messages

Validation rules:
- Trim leading/trailing whitespace.
- Input must represent a whole number (digits only).
- Range must be between 1 and 9999 inclusive.

Exact messages (verbatim):
- On leap year (valid):
  - `Leap year`
- On non-leap year (valid):
  - `Not a leap year`
- On invalid input (including empty, letters, decimals, 0, negative, out of range):
  - `Error: please enter a valid year.`

Ctrl+C behavior:
- No output at all; process exits.

### 3.3 Test approach per acceptance criterion
- AC-01: Unit tests for is_leap(2000) and is_leap(2024); manual smoke by running app and entering those years.
- AC-02: Unit tests for is_leap(1900) and is_leap(2023); manual smoke by running app and entering those years.
- AC-03: Unit test parse_year(" 2024 ") == 2024; optional manual smoke with spaced input.
- AC-04: Unit tests that invalid strings raise ValueError; manual smoke ensures app prints exact error and reprompts.
- AC-05: Unit test parse_year("10000") raises ValueError; manual smoke ensures same exact error and reprompt.
- AC-06: Manual only: press Ctrl+C at the prompt and confirm no output/no traceback.
- AC-07: Implement pytest tests for the required examples; ensure `pytest` passes.

## 4. Wireframes

CLI is a single-screen console interaction; below are text wireframes for key states.

### 4.1 Initial prompt state
```
$ python app.py
Enter year: _
```

### 4.2 Invalid input then reprompt
```
$ python app.py
Enter year: abc
Error: please enter a valid year.
Enter year: _
```

### 4.3 Valid leap year then exit
```
$ python app.py
Enter year: 2024
Leap year
```

### 4.4 Valid non-leap year then exit
```
$ python app.py
Enter year: 2023
Not a leap year
```

### 4.5 Ctrl+C exit (no output)
```
$ python app.py
Enter year: ^C
$
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3.1 (is_leap, app.py), 3.2 (messages), 3.3 (tests)
- AC-02: Sections 2 (flow), 3.1 (is_leap, app.py), 3.2 (messages), 3.3 (tests)
- AC-03: Sections 2 (flow), 3.1 (parse_year), 3.2 (validation), 3.3 (tests)
- AC-04: Sections 2 (flow), 3.1 (parse_year/app loop), 3.2 (error message), 3.3 (tests)
- AC-05: Sections 3.1 (parse_year range), 3.2 (error message), 3.3 (tests)
- AC-06: Sections 2 (Ctrl+C path), 3.1 (app.py KeyboardInterrupt handling), 3.2
- AC-07: Sections 3.1 (tests/test_leap.py), 3.3

### Assumptions
- Prompt text is not specified by the story; only the result/error output strings are strict.
- Persona is a generic Windows command-line Python user (per Jira assumption A1).

### Open Questions
- Q-001 in Jira clarifications (placeholder replacement text/persona) remains unspecified; no functional impact to this CLI design.
