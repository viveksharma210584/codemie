# Technical Design - EPMCDMETST-80894

## 1. Architecture

### Context
A small, standalone Python console application that repeatedly prompts a user for a whole number, validates the input, and prints whether the number is even or odd. It must run on Windows 10/11 with Python 3.12+ and be executed via:

- python apps/even_odd/app.py

### Components
- Console UI (stdin/stdout): prompt, read input, print result/error.
- Domain logic:
  - Parse and validate whole-number input per assumptions.
  - Determine parity and map to exact output messages.
- Tests (pytest): unit tests for logic plus console interaction tests.
- Documentation (README): run and test instructions.

### Stack
- Language/runtime: Python 3.12+
- UI: Console (built-in input()/print())
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  User[User] -->|types input| App[apps/even_odd/app.py]
  App -->|calls| Parse[parse_whole_number(text)->int|None]
  App -->|calls| Parity[even_or_odd(n:int)->str]
  App -->|prints| User

  Tests[pytest tests] --> App
  Tests --> Parse
  Tests --> Parity
```

### Key decisions
- Decision: Accept whole numbers with optional leading/trailing whitespace and optional leading +/-. Reject decimals (3.0), scientific notation (1e3), and non-numeric text.
  - Reason: Jira clarifications/assumptions A1.
- Decision: Output must be exact strings, case and punctuation sensitive.
  - Reason: Non-functional requirement and AC-01..AC-05.
- Decision: Structure code to allow testing console loop deterministically by injecting input/output functions.
  - Reason: Makes AC-07 console interaction tests stable.

## 2. High-Level Design

### Main user flow
- Program starts.
- Repeatedly:
  - Prompt user for a number.
  - If input is empty or invalid: print exact error message and prompt again.
  - If input is valid: compute parity, print exact result, and exit.

```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py (main loop)
  participant P as parse_whole_number
  participant E as even_or_odd

  A->>U: Prompt for input
  U->>A: Enter text
  A->>P: parse_whole_number(text)
  alt invalid or empty
    P-->>A: None
    A->>U: Error: please enter a whole number.
    A->>U: Prompt again
  else valid
    P-->>A: int n
    A->>E: even_or_odd(n)
    E-->>A: "Even" or "Odd"
    A->>U: Print result
  end
```

### Components affected
- New folder: apps/even_odd/
  - app.py: entrypoint, loop, wiring.
  - (optional) logic module under same folder for helpers.
  - tests/ or test_*.py under apps/even_odd for pytest discovery.
  - README.md

## 3. Low-Level Design

### Files/modules
Planned files under apps/even_odd:
- apps/even_odd/app.py
- apps/even_odd/README.md
- apps/even_odd/test_even_odd.py (or apps/even_odd/tests/test_even_odd.py)

Note: Implementation may keep helper functions in app.py for simplicity, as long as tests can import them.

### Functions and signatures
In apps/even_odd/app.py:

1) Parsing/validation helper
- def parse_whole_number(text: str) -> int | None:
  - Input: raw text from input() (may contain whitespace).
  - Output: int if valid whole number; otherwise None.

Validation rules (per A1 and AC-03/AC-04):
- Strip leading/trailing whitespace.
- If, after stripping, the string is empty: invalid.
- Accept optional leading '+' or '-' followed by one or more digits.
- Reject anything else, including:
  - decimals (e.g., "3.0")
  - scientific notation (e.g., "1e3")
  - non-numeric strings (e.g., "abc")
  - embedded spaces (e.g., "1 2")

2) Parity helper
- def even_or_odd(n: int) -> str:
  - Returns the exact output string:
    - "Even" if n % 2 == 0
    - "Odd" otherwise
  - 0 is treated as even (A2).

3) Console loop
- def run_console(input_fn=input, output_fn=print) -> None:
  - Uses input_fn() to read from stdin (test can inject a stub).
  - Uses output_fn(...) to write to stdout (test can capture).
  - Loop until parse_whole_number returns an int.
  - After valid n, output_fn(even_or_odd(n)) and return.

- def main() -> None:
  - Calls run_console() with defaults.

- if __name__ == "__main__":
  - main()

### User-facing messages (verbatim)
These messages must match exactly:
- Success outputs:
  - Even
  - Odd
- Error output:
  - Error: please enter a whole number.

(Any prompt text, if implemented, is not specified by AC; therefore prompt should be minimal and tests should not depend on it.)

### Edge cases
- Input: "0" -> Even
- Input with whitespace: "  2  " -> Even
- Input with sign: "+3" -> Odd, "-4" -> Even
- Leading zeros: "007" -> Odd
- Empty input: "" or "   " -> error + re-prompt
- Invalid formats: "3.0", "1e3", "abc", "--1", "+-1" -> error + re-prompt

### Test approach per acceptance criterion
All tests are run with pytest from repo root.

- AC-01:
  - Unit: even_or_odd(2) == "Even"
  - Console: simulate input "2\n" and assert output contains a line "Even".

- AC-02:
  - Unit: even_or_odd(3) == "Odd"
  - Console: simulate input "3\n" and assert output contains a line "Odd".

- AC-03:
  - Console: simulate inputs ["\n", "2\n"] and assert output includes:
    - "Error: please enter a whole number."
    - then final "Even"

- AC-04:
  - Console: simulate inputs ["3.0\n", "abc\n", "3\n"] and assert output includes the error message twice and then "Odd".

- AC-05:
  - Console: simulate multiple invalids followed by valid; assert number of error messages equals invalid count; ensure final output is correct; and loop stops after valid (no further reads).

- AC-06:
  - Console test that calling run_console() reads from provided input_fn and produces output; ensures entrypoint exists (app.py runnable).

- AC-07:
  - Ensure tests are discoverable (test_*.py). Use monkeypatch/capsys or injected output_fn list collector.

- AC-08:
  - Repo-level check: README exists at apps/even_odd/README.md and includes run and test commands.

## 4. Wireframes

Console states (text wireframes).

### State A: Waiting for input
```
[console]
<program running>
<cursor waiting for user to type a whole number>
```

### State B: Invalid input entered
```
[console]
Error: please enter a whole number.
<cursor waiting for user to type a whole number>
```

### State C: Valid even entered
```
[console]
Even
```

### State D: Valid odd entered
```
[console]
Odd
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3 (even_or_odd, messages, tests)
- AC-02: Sections 2 (flow), 3 (even_or_odd, messages, tests)
- AC-03: Sections 2 (flow), 3 (parse_whole_number rules, run_console loop, messages, tests)
- AC-04: Sections 2 (flow), 3 (validation, loop, messages, tests)
- AC-05: Sections 2 (flow), 3 (loop termination behavior, tests)
- AC-06: Sections 1 (stack/entrypoint), 3 (main/__main__)
- AC-07: Section 3 (test approach)
- AC-08: Sections 2 (components affected), 3 (README requirement)

### Assumptions (from Jira)
- A1: Whole-number parsing accepts integers with optional leading/trailing whitespace and optional leading +/-. Reject decimals and scientific notation.
- A2: 0 is Even.
- A3: Valid outputs are exactly "Even" or "Odd" on their own line.
- A4: Tests cover both logic and console interaction.

### Open Questions
- None (requirements and assumptions are explicitly stated in Jira).
