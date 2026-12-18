# Technical Design - EPMCDMETST-80900

## 1. Architecture

### Context
This change adds a small, local-only Python console program under `apps/max_finder`.
The program repeatedly prompts the user for a comma-separated list of whole numbers, validates the input, and prints the maximum value.

### Components
- Console UI (stdin/stdout): prompt + printing results/errors
- Parsing/validation + max computation: pure logic to enable unit testing
- Tests (pytest): unit tests for parsing/max; interactive loop tests with mocked `input()`
- Documentation: `apps/max_finder/README.md`

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Component diagram
```mermaid
flowchart TB
  U[User] -->|types input| CLI[Console loop\napps/max_finder/main.py]
  CLI -->|calls| L[parse_and_max()\napps/max_finder/max_finder.py]
  L -->|returns max int or raises ValueError| CLI
  CLI -->|prints| U

  T[pytest] -->|unit tests| L
  T -->|loop tests (mock input, capture stdout)| CLI
```

### Key decisions
- Decision: Implement a pure function for parsing/validation/max and keep console I/O minimal.
  - Reason: Makes behavior easy to test (AC-06) and reduces risk of infinite loops in tests.
- Decision: Treat "whole numbers" as non-negative integers only (assumption A2).
  - Reason: Explicit in Jira clarifications/assumptions; avoids ambiguity.
- Decision: Trim whitespace around each token (assumption A3).
  - Reason: Required by AC-02.
- Decision: Treat empty line/whitespace-only input and any empty token caused by commas as invalid (assumption A4).
  - Reason: Required by AC-03 and AC-05.


## 2. High-Level Design

### Main user flow
- Start program.
- Prompt user for comma-separated whole numbers.
- Read input.
- Parse by splitting on commas and trimming whitespace.
- Validate:
  - Input not empty/whitespace-only
  - No empty tokens
  - Each token is digits only (no sign, no decimals)
- If invalid:
  - Print error line exactly
  - Re-prompt
- If valid:
  - Compute maximum
  - Print `Max: <n>` exactly
  - Exit

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant CLI as main() console loop
  participant L as parse_and_max()

  CLI->>U: Prompt (input())
  U-->>CLI: Raw input string
  CLI->>L: parse_and_max(raw)
  alt invalid input
    L-->>CLI: raise ValueError
    CLI->>U: print "Error: please enter whole numbers separated by commas."
    CLI->>U: Prompt again
  else valid input
    L-->>CLI: returns max_int
    CLI->>U: print "Max: <n>"
  end
```

### Components affected
- New module(s) under `apps/max_finder/` for the console app.
- New tests under the repository's pytest-discovered test layout.
- New README under `apps/max_finder/`.


## 3. Low-Level Design

### User-facing messages (exact)
These strings MUST match exactly (including punctuation/case):
- Success:
  - `Max: <n>`
- Error:
  - `Error: please enter whole numbers separated by commas.`

### Files/modules

#### `apps/max_finder/main.py`
Responsibilities: console loop; prompt, call logic, print results/errors.

Proposed functions:
- `def main() -> None:`
  - Loop forever:
    - read a line via `input()`
    - call `parse_and_max(line)`
    - on success: `print(f"Max: {max_value}")` and `return`
    - on `ValueError`: `print(ERROR_MESSAGE)` and continue

Entrypoint:
- `if __name__ == "__main__": main()`

Notes:
- Do not add extra output beyond the required messages. (The prompt text itself is not constrained by AC; however, to reduce brittle I/O assertions, loop tests should not depend on prompt text.)


#### `apps/max_finder/max_finder.py`
Responsibilities: parsing, validation, and max computation.

Constants:
- `ERROR_MESSAGE = "Error: please enter whole numbers separated by commas."`

Functions:
- `def parse_and_max(raw: str) -> int:`
  - Input: raw line from user
  - Output: maximum integer from the list
  - Raises: `ValueError` when invalid

Algorithm (validation rules):
1. Reject empty/whitespace-only input:
   - If `raw is None` or `raw.strip() == ""`: raise `ValueError`
2. Split into tokens:
   - `parts = raw.split(",")`
3. Trim each token:
   - `token = part.strip()`
4. Reject empty token:
   - If `token == ""`: raise `ValueError`
   - Covers: `","`, `"1,"`, `",1"`, `"1,,2"` (AC-05)
5. Reject non-whole-number tokens:
   - Whole number definition per A2: non-negative integer, digits only
   - If not `token.isdigit()`: raise `ValueError`
   - This rejects negatives (e.g., `-1`), plus signs, decimals, words (AC-04)
6. Convert to int and compute max:
   - `nums.append(int(token))`
   - return `max(nums)`

Edge cases:
- Very large integers: Python int supports arbitrary precision; accepted.
- Leading zeros: `"001"` accepted and parsed to `1`.
- Whitespace: accepted due to trimming (AC-02).


### Test approach (pytest) per acceptance criterion

Test philosophy:
- Unit tests focus on `parse_and_max()` to cover most behavior deterministically.
- Interactive loop tests verify re-prompting and exact printed messages by mocking `input()` and capturing stdout.

AC-01 (Valid input prints max)
- Unit tests:
  - `"5"` -> `5`
  - `"1,2,3"` -> `3`
  - `"5,1,5"` -> `5`
- Optional loop test: provide one valid input and assert printed line is `Max: 3`.

AC-02 (Whitespace handling)
- Unit tests:
  - `"1, 2,   3"` -> `3`
  - `"  10 ,0"` -> `10`

AC-03 (Empty input re-prompts)
- Unit tests:
  - `""` raises `ValueError`
  - `"   "` raises `ValueError`
- Loop test:
  - Mock `input()` sequence: `["", "1,2"]`
  - Assert stdout contains, in order:
    - `Error: please enter whole numbers separated by commas.`
    - `Max: 2`

AC-04 (Invalid token re-prompts)
- Unit tests:
  - `"1,two,3"` raises `ValueError`
  - `"1,2.5,3"` raises `ValueError`
  - `"-1,2"` raises `ValueError` (per A2)
- Loop test:
  - Mock `input()` sequence: `["1,two,3", "3,4"]`
  - Assert stdout includes the error line once, then `Max: 4`.

AC-05 (Empty token re-prompts)
- Unit tests:
  - `","` raises `ValueError`
  - `"1,"` raises `ValueError`
  - `",1"` raises `ValueError`
  - `"1,,2"` raises `ValueError`
- Loop test:
  - Mock `input()` sequence: `["1,,2", "2,3"]`
  - Assert stdout contains the error line then `Max: 3`.

AC-06 (Pytest coverage)
- Ensure tests exist for all categories above and pass under Python 3.12+.

AC-07 (README)
- README includes:
  - Requirements: Windows 10/11, Python 3.12+
  - Run: `python apps/max_finder/main.py`
  - Test: `pytest`


## 4. Wireframes

### Screen/state: Prompting for input
```
[Console]

(Program waits for user input)
User enters: 1, 2, 3
```

### Screen/state: Successful result
```
[Console]

Max: 3
```

### Screen/state: Validation error then re-prompt
```
[Console]

Error: please enter whole numbers separated by commas.

(Program prompts again / waits for user input)
```


## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 (Valid input prints max) -> HLD main flow; LLD `parse_and_max`; Tests (AC-01)
- AC-02 (Whitespace handling) -> LLD validation rules; Tests (AC-02)
- AC-03 (Empty input re-prompts) -> HLD alt path; LLD error handling; Loop tests (AC-03)
- AC-04 (Invalid token re-prompts) -> LLD validation rules; Loop tests (AC-04)
- AC-05 (Empty token re-prompts) -> LLD validation rules; Loop tests (AC-05)
- AC-06 (Pytest coverage) -> LLD test approach section
- AC-07 (README) -> LLD README bullets

### Assumptions (from Jira)
- A1: Entrypoint is `apps/max_finder/main.py`, run using `python apps/max_finder/main.py`.
- A2: Whole numbers are non-negative integers (0 and above); negative integers are invalid.
- A3: Whitespace around tokens is trimmed before validation.
- A4: Empty line, whitespace-only input, and any empty token caused by commas are invalid and trigger the error message + re-prompt.

### Open Questions
- None beyond Jira-listed assumptions; implement exactly per AC-01..AC-07 and A1..A4.
