# Technical Design - EPMCDMETST-79939

## 1. Architecture

### Context
This change adds a small, console-only Python application that:
- Prompts the user for a whole number.
- Validates input (trim whitespace; reject empty/whitespace-only and non-integers such as decimals/letters).
- Accepts negative integers and zero.
- Prints the multiplication table for the number from 1 to 10 (10 lines) in an exact format.
- Exits after printing one valid table.
- Exits quietly on Ctrl+C.

No GUI and no database are used.

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Components
- app.py
  - Owns console input/output loop.
  - Handles KeyboardInterrupt (Ctrl+C) to exit quietly.
  - Uses table.parse_int and table.make_table.
- table.py
  - Pure functions for parsing and table generation.
- tests/test_table.py
  - Unit tests for table.py.
- README.md, requirements.txt
  - Usage and dependency installation.

### Component diagram
```mermaid
flowchart TD
  U[User] -->|types input| APP[app.py
console loop]
  APP -->|calls| PARSE[table.py::parse_int]
  APP -->|calls| MAKE[table.py::make_table]
  MAKE -->|returns list[str]| APP
  APP -->|prints| U
  T[pytest] --> TESTS[tests/test_table.py]
  TESTS --> PARSE
  TESTS --> MAKE
```

### Key decisions
- Decision: Keep parsing and formatting in table.py (pure functions).
  - Reason: Enables deterministic unit testing (AC-06) and reduces formatting drift risk.
- Decision: parse_int strips whitespace then uses Python int conversion.
  - Reason: Meets trimming requirement (AC-02) and rejects non-integers (AC-03/AC-04) with minimal logic.
- Decision: app.py prints the error message only on invalid input and re-prompts indefinitely.
  - Reason: Matches AC-03/AC-04 and "no retry limit" clarification.
- Decision: Catch KeyboardInterrupt at the top-level input loop and exit without printing.
  - Reason: Satisfies "Ctrl+C exits quietly" (AC-05) and prevents traceback.

## 2. High-Level Design

### Main user flow
- Start app (python app.py)
- Loop:
  - Read one line from stdin
  - Attempt to parse as whole number
    - If invalid: print exact error message and continue loop
    - If valid: generate table lines (1..10), print them, exit
- If Ctrl+C: exit immediately and quietly

### Sequence diagram
```mermaid
sequenceDiagram
  participant User
  participant App as app.py
  participant Table as table.py

  User->>App: start "python app.py"
  loop until valid integer
    App->>User: prompt for input
    User->>App: input line
    App->>Table: parse_int(text)
    alt invalid (empty/whitespace/non-integer)
      App->>User: print "Error: please enter a whole number."
    else valid int n
      App->>Table: make_table(n)
      Table-->>App: list of 10 lines
      App->>User: print 10 lines
      App-->>User: exit
    end
  end
  opt Ctrl+C
    User->>App: KeyboardInterrupt
    App-->>User: exit quietly (no output)
  end
```

### Components affected
- New/updated: app.py, table.py
- New/updated tests: tests/test_table.py
- Docs/config: README.md, requirements.txt

## 3. Low-Level Design

### Module: table.py

#### Function: parse_int
Signature:
- def parse_int(text: str) -> int

Behavior:
- Input: raw text from input() (may include leading/trailing spaces).
- Steps:
  1. trimmed = text.strip()
  2. If trimmed == "": raise ValueError
  3. Try: return int(trimmed)
  4. Except ValueError: raise ValueError

Validation rules and edge cases:
- Accept: "0", "-3", "+7", "  -3  " (leading/trailing whitespace is ignored).
- Reject (raise ValueError): "", "   ", "3.14", "abc", "1 2", "--1", "+-1".

User-facing messages:
- None (parse_int does not print; app.py owns user-facing messaging).

#### Function: make_table
Signature:
- def make_table(n: int) -> list[str]

Behavior:
- Produces exactly 10 strings for i in 1..10 inclusive.
- Line format MUST be exactly:
  - "<n> x <i> = <result>"
- Example for n=3:
  - "3 x 1 = 3" ... "3 x 10 = 30"

Edge cases:
- n can be negative or zero; results are computed as n * i.

User-facing messages:
- None (make_table returns strings; app.py prints them).

### Module: app.py

#### Function: main
Signature:
- def main() -> None

Behavior:
- Runs an input loop until a valid integer is obtained.
- Pseudocode:
  - while True:
      - try:
          - raw = input("Enter a whole number: ")
        except KeyboardInterrupt:
          - return
      - try:
          - n = parse_int(raw)
        except ValueError:
          - print(ERROR_MESSAGE)
          - continue
      - lines = make_table(n)
      - for line in lines: print(line)
      - return

Notes:
- Prompt string is not specified in the story; any prompt text is acceptable as long as it prompts again on invalid input.
- Ctrl+C must terminate without printing an additional error message (no traceback, no custom text).

User-facing messages (must be exact):
- Error: please enter a whole number.

### Tests: tests/test_table.py (pytest)

Test approach mapped to acceptance criteria:

- AC-06 parse_int accepts trimmed whole numbers (including negatives and zero)
  - test_parse_int_accepts_integers:
    - inputs: "0", "-3", "  -3  ", "+7"
    - assert returned ints

- AC-06 parse_int rejects empty/whitespace-only and non-whole-number input
  - test_parse_int_rejects_empty_or_whitespace:
    - inputs: "", "   "
    - assert ValueError
  - test_parse_int_rejects_non_integers:
    - inputs: "3.14", "abc", "1 2", "--1", "+-1"
    - assert ValueError

- AC-06 make_table returns 10 strings with exact formatting
  - test_make_table_length_and_format:
    - n=3
    - assert len(lines) == 10
    - assert lines[0] == "3 x 1 = 3"
    - assert lines[9] == "3 x 10 = 30"
    - optionally assert full list equality for stronger guarantee
  - test_make_table_negative:
    - n=-2
    - assert first line "-2 x 1 = -2"
    - assert last line "-2 x 10 = -20"

Non-goals for unit tests (per scope):
- No need to test app.py interactive loop via subprocess; core logic is in table.py.

## 4. Wireframes

### Console: initial prompt
```
$ python app.py
Enter a whole number: _
```

### Console: invalid input (empty, whitespace-only, decimals, letters)
```
$ python app.py
Enter a whole number:
Error: please enter a whole number.
Enter a whole number: _
```

### Console: valid input prints table then exits
```
$ python app.py
Enter a whole number: 3
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
3 x 4 = 12
3 x 5 = 15
3 x 6 = 18
3 x 7 = 21
3 x 8 = 24
3 x 9 = 27
3 x 10 = 30
```

### Console: Ctrl+C exits quietly
```
$ python app.py
Enter a whole number: ^C
$ 
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 (Valid integer prints table 1..10 and exits)
  - HLD: Main user flow
  - LLD: table.py make_table; app.py main (prints and returns)
  - Wireframes: "valid input" state
- AC-02 (Whitespace trimming)
  - LLD: table.py parse_int (strip)
  - Tests: parse_int acceptance tests
- AC-03 (Empty input rejected and re-prompts)
  - LLD: table.py parse_int raises on trimmed==""; app.py prints exact error and loops
  - Wireframes: invalid input state
  - Tests: parse_int rejects empty/whitespace
- AC-04 (Non-whole-number rejected and re-prompts)
  - LLD: parse_int int conversion failure -> ValueError; app.py prints exact error and loops
  - Tests: parse_int rejects non-integers
- AC-05 (Ctrl+C exits quietly)
  - HLD: sequence diagram opt Ctrl+C
  - LLD: app.py catches KeyboardInterrupt and returns
- AC-06 (Unit tests)
  - LLD: tests/test_table.py coverage described
- AC-07 (README and requirements)
  - Architecture: repo docs/config components (README.md, requirements.txt)

### Assumptions
- None (requirements and clarifications are fully specified in Jira).

### Open Questions
- None.
