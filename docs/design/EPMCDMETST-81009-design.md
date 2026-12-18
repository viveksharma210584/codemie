# Technical Design - EPMCDMETST-81009

## 1. Architecture

### Context
A small interactive console program that reads a comma-separated list of numbers from stdin, validates the input, computes the arithmetic mean, prints the result rounded to two decimals, and exits. On invalid input it prints an error message and reprompts. On Ctrl+C or EOF it exits quietly with code 0.

### Components
- Console user (stdin/stdout)
- `apps/average_calc/app.py`
  - input loop (prompt, read line)
  - parsing/validation
  - average computation and formatting
- Test suite under `apps/average_calc` (pytest)
- README under `apps/average_calc`

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  U[User] -->|stdin| APP[apps/average_calc/app.py]
  APP -->|stdout| U

  subgraph Tests
    PYTEST[pytest] --> APP
  end
```

### Key decisions
- Use a pure helper function to parse/validate input so tests can cover edge cases without relying only on full-process integration. (Reason: simpler, more robust tests.)
- Centralize user-visible strings as constants to guarantee exact output. (Reason: acceptance criteria require exact messages.)
- Treat `KeyboardInterrupt` and `EOFError` as immediate, quiet exit with status 0. (Reason: AC-08/AC-09.)

## 2. High-Level Design

### Main user flow
- App prompts with exact text `Enter numbers: `.
- User enters a line.
- App trims whitespace, splits by comma, trims each token.
- Validation:
  - reject empty line
  - reject any empty token (e.g., `3,,5`)
  - reject any token that cannot be parsed as a number (float)
- If invalid:
  - print exact error line `Error: please enter numbers separated by commas.`
  - loop to prompt again
- If valid:
  - compute average = sum(values) / len(values)
  - format to 2 decimals
  - print exact `Average: <n>`
  - exit 0
- If Ctrl+C or EOF during prompt/read:
  - exit quietly with code 0

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py

  loop Until valid input or user exits
    A->>U: Prompt "Enter numbers: "
    alt EOF or Ctrl+C
      A-->>U: (no output)
      A->>A: exit(0)
    else line entered
      U->>A: input line
      A->>A: parse/validate
      alt invalid
        A-->>U: "Error: please enter numbers separated by commas."
      else valid
        A->>A: compute average, format .2f
        A-->>U: "Average: <n>"
        A->>A: exit(0)
      end
    end
  end
```

## 3. Low-Level Design

### Files / modules
All files are inside `apps/average_calc` (per story constraints), except this design doc.

- `apps/average_calc/app.py`
- `apps/average_calc/README.md`
- `apps/average_calc/tests/test_app.py`

### Constants (exact user-facing messages)
These strings MUST be used verbatim:
- Prompt: `Enter numbers: `
- Success prefix: `Average: ` (full output is `Average: <n>`)
- Error: `Error: please enter numbers separated by commas.`

### Functions and signatures
In `apps/average_calc/app.py`:

```python
PROMPT = "Enter numbers: "
ERROR_MESSAGE = "Error: please enter numbers separated by commas."


def parse_numbers(line: str) -> list[float]:
    """Parse a comma-separated input line into floats.

    Rules:
    - Trim whitespace around the whole line and around each value.
    - Empty overall input is invalid.
    - Empty values (e.g., '3,,5' or '3, ,5') are invalid.
    - Tokens must be valid Python float literals using dot for decimals.

    Returns list of floats on success.

    Raises:
        ValueError: if the input is invalid by the rules above.
    """


def compute_average(values: list[float]) -> float:
    """Return arithmetic mean. Precondition: values is non-empty."""


def format_average(avg: float) -> str:
    """Format average to exactly two decimals."""


def main() -> int:
    """Interactive loop. Returns process exit code (always 0 in spec)."""
```

#### `parse_numbers` validation rules
- `line.strip()` is applied first.
- If stripped line is empty: invalid.
- Split by `,` into raw tokens.
- For each token: `token.strip()`.
- If any stripped token is empty: invalid.
- Convert each token via `float(token)`.
  - If conversion fails (`ValueError`): invalid.
- Note: This intentionally disallows empty values and non-numeric tokens. It allows negatives and dot decimals.

#### Average computation and formatting
- Average calculation: `sum(values) / len(values)`.
- Formatting: `f"{avg:.2f}"`.
- Output: `print(f"Average: {avg_str}")`.

#### Input loop and exit behavior
- Loop:
  - `input(PROMPT)` inside `try` block.
  - `except (EOFError, KeyboardInterrupt): return 0` with no printing.
  - On successful read:
    - Try parsing; on `ValueError`:
      - `print(ERROR_MESSAGE)`
      - continue looping.
    - On success:
      - print average line and return 0.

### Edge cases
- `4` -> valid (single token) -> prints `Average: 4.00`.
- `  1, 2 ,3  ` -> trims correctly -> prints `Average: 2.00`.
- `-1,2.5,0` -> prints `Average: 0.50`.
- Empty line / whitespace-only -> error then reprompt.
- `3,,5` or `3, ,5` -> error then reprompt.
- `1,a,3` -> error then reprompt.
- EOF/Ctrl+Z or Ctrl+C at prompt -> no output, exit 0.

### Test approach per acceptance criterion
Tests implemented with pytest under `apps/average_calc/tests`.

Approach:
- Unit tests for `parse_numbers` (fast, deterministic).
- Behavioral tests for the reprompt loop by monkeypatching `builtins.input` to return a sequence of values or raise exceptions.
- Capture stdout using `capsys` to assert exact output.
- Verify prompt text by mocking `input` and asserting it was called with `PROMPT`.

Mapping:
- AC-01: Provide `"1,2,3"` from mocked input; assert stdout equals `"Average: 2.00\n"` and `main()` returns 0.
- AC-02: Provide `"  1, 2 ,3  "`; assert same output.
- AC-03: Provide `"-1,2.5,0"`; assert `"Average: 0.50\n"`.
- AC-04: Provide `"4"`; assert `"Average: 4.00\n"`.
- AC-05: Provide `""` then `"1,2"`; assert output equals:
  - `Error: please enter numbers separated by commas.\n`
  - then `Average: 1.50\n`
  and assert `input` called twice with exact prompt.
- AC-06: Provide `"1,a,3"` then `"1,2,3"`; assert error then success; prompt called twice.
- AC-07: Provide `"3,,5"` then `"3,5"`; assert error then success; prompt called twice.
- AC-08: Make mocked `input` raise `KeyboardInterrupt`; assert stdout is empty and `main()` returns 0.
- AC-09: Make mocked `input` raise `EOFError`; assert stdout is empty and `main()` returns 0.
- AC-10: Repo checks are implicit: tests and README existence are satisfied by file placement; optionally add a test that README file exists relative to test file path.

## 4. Wireframes

Console (initial prompt):
```
Enter numbers: 
```

Console (invalid input, then reprompt):
```
Enter numbers: <user types invalid>
Error: please enter numbers separated by commas.
Enter numbers: 
```

Console (valid input, then exit):
```
Enter numbers: 1,2,3
Average: 2.00
```

Console (Ctrl+C or EOF):
```
Enter numbers: ^C
```
(no further output; exits 0)

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3 (average formatting, tests)
- AC-02: Sections 2 (parsing), 3 (parse_numbers rules, tests)
- AC-03: Sections 2/3 (float parsing, compute/format, tests)
- AC-04: Sections 3 (single token allowed, tests)
- AC-05: Sections 2/3 (invalid handling loop, exact error message, tests)
- AC-06: Sections 2/3 (invalid token handling, tests)
- AC-07: Sections 2/3 (empty value handling, tests)
- AC-08: Sections 2/3 (KeyboardInterrupt handling, tests)
- AC-09: Sections 2/3 (EOFError handling, tests)
- AC-10: Sections 1/3 (files under apps/average_calc, README/tests)

### Assumptions
- A1: No CLI args; interactive stdin only.
- A2: Use Python fixed-point formatting to 2 decimals (e.g., f"{avg:.2f}").

### Open Questions
- None (all clarifications provided in the story).
