ARCHITECTURE

Title: EPMCDMETST-79526 Parity Console App - Technical Design

This design describes a small Python 3.12+ console application that prompts for a whole number and prints whether it is Even or Odd, with retry-on-error behavior, plus unit tests and documentation.

Mermaid diagram:
```mermaid
flowchart TD
  User[User in Windows terminal] -->|types text| App[app.py]
  App -->|calls| Parse[parity.parse_int(text)]
  App -->|calls| Parity[parity.parity(n)]
  App -->|prints| Stdout[stdout]

  subgraph Codebase
    App
    Parse
    Parity
  end

  Tests[pytest tests] -->|import| Parse
  Tests -->|import| Parity
```

Components:
- app.py
  - Responsible for interactive input loop, exact stdout messages, and program termination behavior.
  - Catches KeyboardInterrupt to exit quietly.
- parity.py
  - Pure functions used by the CLI and by tests:
    - parse_int(text): parse/validate whole-number input after trimming spaces.
    - parity(n): return "Even" or "Odd" for an integer n (including negatives, zero).
- tests/test_parity.py
  - pytest unit tests for parse_int() and parity().
  - Recommended: CLI loop behavior test via monkeypatch/capsys (optional but aligns with exact-output risk).
- README.md
  - Run and test steps (Windows, Python 3.12+).
- requirements.txt
  - Contains pytest as the only dependency.

Non-goals / out of scope:
- No database, GUI, packaging, logging, networking, or additional numeric checks.

---

HIGH-LEVEL DESIGN

Behavior summary (from Jira story + approved plan):
- Program runs via: python app.py
- Prompts the user for input (prompt wording can be anything).
- Input handling:
  - Trim spaces.
  - Accept whole numbers, including negative integers and zero.
  - Reject empty input, decimals like 3.5, and non-numeric strings.
- On invalid input:
  - Print exactly: Error: please enter a whole number.
  - Ask again (no retry limit).
- On valid input:
  - Print exactly Even or Odd on its own line.
  - Exit immediately.
- Ctrl+C exits quietly (no traceback).

User flow:
1. Start app.
2. Prompt for input.
3. If input invalid -> print error line -> go back to prompt.
4. If input valid -> compute parity -> print result line -> exit.
5. If Ctrl+C at any time -> exit quietly.

Testing strategy:
- Unit tests for parity(n) for negative, zero, positive values.
- Unit tests for parse_int(text) covering:
  - whitespace trimming
  - valid ints (including negative and zero)
  - invalid cases: empty, decimals, letters
  - optional plus sign case (+7) treated as valid (int() accepts it).
- Optional: console behavior test to ensure exact output lines and retry behavior.

Repository/file layout:
- app.py
- parity.py
- tests/
  - test_parity.py
- requirements.txt
- README.md

---

LOW-LEVEL DESIGN

1) parity.py

Function: parse_int(text)
- Signature: parse_int(text) -> int
- Responsibility:
  - Take raw user input (string), trim whitespace, and validate it is a whole-number integer string.
  - Return parsed integer on success.
  - On invalid input (empty after trim, decimals, non-numeric), signal invalid (raise exception or return sentinel; tests and app.py will be consistent).
- Validation rules:
  - After trimming, reject "".
  - Accept optional leading + or - followed by digits (0-9).
  - Reject any other characters, including decimal point.
- Notes:
  - Leading + is treated as valid (assumption in approved plan, consistent with Python int()).
  - Examples:
    - "   0  " -> 0
    - "-3" -> -3
    - "+7" -> 7
    - "" -> invalid
    - "3.5" -> invalid
    - "abc" -> invalid

Function: parity(n)
- Signature: parity(n: int) -> str
- Responsibility:
  - Return "Even" if n is even, else "Odd".
- Rules:
  - Even if n % 2 == 0 (works for negatives and zero as well).
- Examples:
  - parity(2) -> "Even"
  - parity(-3) -> "Odd"
  - parity(0) -> "Even"

2) app.py

Main loop responsibilities:
- Loop:
  - Prompt user (prompt text not constrained).
  - Read input.
  - Call parse_int(text).
  - If invalid:
    - print exactly: Error: please enter a whole number.
    - continue looping.
  - If valid:
    - call parity(n)
    - print exactly Even or Odd
    - exit program.
- Ctrl+C handling:
  - Wrap input loop in try/except KeyboardInterrupt.
  - On KeyboardInterrupt: exit without printing a traceback (and without printing extra text).

Exact output requirements:
- On success: output must be exactly "Even" or "Odd" on its own line.
- On invalid input: output must be exactly "Error: please enter a whole number." on its own line.

3) tests/test_parity.py

Unit tests:
- parity():
  - test_even_positive: 2 -> Even
  - test_odd_positive: 3 -> Odd
  - test_zero: 0 -> Even
  - test_negative_even: -2 -> Even
  - test_negative_odd: -3 -> Odd
- parse_int():
  - trims whitespace: "  12 " -> 12
  - accepts negative: "-1" -> -1
  - accepts plus: "+7" -> 7
  - rejects empty: "" and "   "
  - rejects decimal: "3.5"
  - rejects letters: "abc"

Optional CLI loop tests (recommended by plan):
- Simulate stdin sequence: invalid then valid; assert:
  - error line printed exactly once per invalid input
  - success line printed exactly once
  - program ends after success
- Simulate Ctrl+C:
  - If testing, ensure KeyboardInterrupt is handled and no traceback is printed.

4) requirements.txt
- Contains: pytest

5) README.md
- Must include:
  - Prerequisites: Windows 10/11, Python 3.12+
  - Install: pip install -r requirements.txt
  - Run: python app.py
  - Test: pytest

---

WIREFRAMES

Console interaction (text-only):

```


Enter a whole number: abc
Error: please enter a whole number.
Enter a whole number: 3.5
Error: please enter a whole number.
Enter a whole number:   -4
Even


```

Notes:
- Prompt text can vary; only the output lines "Even"/"Odd" and the exact error line must match exactly.
- After printing Even/Odd, the app ends.
- Ctrl+C exits quietly (no additional output required).
