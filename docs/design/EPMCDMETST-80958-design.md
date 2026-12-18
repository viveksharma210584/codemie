# Technical Design - EPMCDMETST-80958

## 1. Architecture

### Context
A small Python console application that repeatedly prompts the user for a comma-separated list of whole numbers, validates/parses the input, prints the smallest value, and exits. Invalid input yields a fixed error message and re-prompt. Ctrl+C or EOF exits quietly.

### Components
- Console UI loop (stdin/stdout)
- Parser/validator (pure function)
- Min computation (built-in min over parsed integers)
- Tests (pytest)

### Stack
- Language/runtime: Python 3.12+
- UI: Standard console I/O (built-in input/print)
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  U[User] -- types text --> APP[apps/min_finder/app.py]
  APP -->|calls| PARSE[parse_numbers(input: str) -> list[int]]
  PARSE -->|returns list[int] or raises ValueError| APP
  APP -->|prints| OUT[stdout]
  APP -->|reads| IN[stdin]
  T[pytest] -->|imports/tests| PARSE
  T -->|black-box tests| APP
```

### Key decisions
- Use a pure parsing function that either returns list[int] or raises ValueError.
  - Reason: Enables simple unit tests for parsing and clear separation from I/O loop.
- Centralize user-facing strings as constants.
  - Reason: Requirements demand exact messages/prompt; centralizing reduces mismatch risk.
- Handle KeyboardInterrupt and EOFError at the input boundary and exit 0 without output.
  - Reason: Matches AC-08/AC-09 and keeps behavior consistent across OS.

## 2. High-Level Design

### Main user flow
1. App prompts with exactly `Enter numbers: `.
2. Reads one line from stdin.
3. Trims whitespace around overall input.
4. Validates:
   - Input must not be empty after trimming.
   - Splits on comma.
   - Each token is trimmed.
   - No token may be empty (covers `3,,5`, leading/trailing commas).
   - Each token must be a whole number literal (optional leading `+`/`-`, digits only), no decimals.
5. On invalid input: print error line exactly and go back to step 1.
6. On valid input: compute minimum, print `Min: <n>` exactly, exit code 0.
7. On Ctrl+C or EOF while waiting for input: exit quietly code 0.

### Sequence diagram
```mermaid
sequenceDiagram
  actor User
  participant App as app.py (main loop)
  participant Parser as parse_numbers

  loop until valid input
    App->>User: prompt "Enter numbers: "
    User-->>App: line (or EOF/Ctrl+C)
    alt EOF or Ctrl+C
      App-->>App: catch EOFError/KeyboardInterrupt
      App-->>User: (no output)
      App-->>App: exit(0)
    else line received
      App->>Parser: parse_numbers(line)
      alt invalid
        Parser-->>App: raise ValueError
        App-->>User: print "Error: please enter whole numbers separated by commas."
      else valid
        Parser-->>App: list[int]
        App-->>User: print "Min: <n>"
        App-->>App: exit(0)
      end
    end
  end
```

### Components affected
- New folder: `apps/min_finder/`
- New/updated code: `apps/min_finder/app.py` (and optionally `apps/min_finder/__init__.py` if needed)
- New tests: `apps/min_finder/tests/test_*.py` (location per repo conventions; contained under app folder per story)
- New documentation: `apps/min_finder/README.md`

## 3. Low-Level Design

### File layout
- `apps/min_finder/app.py`
  - Contains constants for prompt/messages
  - Parsing function
  - Main console loop
- `apps/min_finder/README.md`
  - Run instructions, examples, test instructions
- `apps/min_finder/tests/test_parser.py`
  - Unit tests for parse/validation
- `apps/min_finder/tests/test_cli.py`
  - Integration-style tests for prompt/retry/exit handling

### Constants (exact user-facing strings)
- PROMPT = `Enter numbers: `
- SUCCESS prefix format: `Min: <n>` (exactly `Min: ` then integer)
- ERROR = `Error: please enter whole numbers separated by commas.`

These messages must be printed verbatim, with the default print newline.

### Functions and signatures

#### apps/min_finder/app.py
```python
PROMPT: str
ERROR_MESSAGE: str

def parse_numbers(raw: str) -> list[int]:
    """Parse comma-separated whole numbers.

    Rules:
    - Trim whitespace around entire input and each token.
    - Reject empty input.
    - Split by ','; reject any empty token (covers consecutive commas and leading/trailing commas).
    - Accept optional leading + or -.
    - Reject decimals and any non-digit characters.

    Returns list of ints; raises ValueError on invalid input.
    """


def main() -> int:
    """Interactive loop.

    - Prompt exactly PROMPT.
    - On invalid input, print ERROR_MESSAGE and re-prompt.
    - On valid input, print "Min: <n>" and return 0.
    - On KeyboardInterrupt/EOFError, return 0 without printing.
    """


if __name__ == "__main__":
    raise SystemExit(main())
```

### Parsing/validation rules (edge cases included)
- Input line is obtained from `input(PROMPT)`.
- `raw.strip()`:
  - If empty after strip: invalid.
- `tokens = stripped.split(",")`:
  - For each token: `t = token.strip()`
  - If `t == ""`: invalid (covers `3,,5`, `,1,2`, `1,2,`).
  - Validate whole number:
    - Accept if matches regex `^[+-]?\d+$`.
    - Otherwise invalid (covers `2.5`, `two`, `1e3`, `--1`, `+ 1`).
- Convert via `int(t)` and collect.
- After successful parse:
  - list length >= 1 guaranteed.
  - min value computed by `min(nums)`.

### Console loop behavior
- Loop until parse succeeds.
- On ValueError from parse: print ERROR_MESSAGE (exact), continue.
- On KeyboardInterrupt or EOFError during input(): return 0 immediately without output.

### Test approach per acceptance criterion
- AC-01: Integration test: feed input `"3, 8 ,1"` and assert stdout equals `"Min: 1\n"`.
- AC-02: Integration test: feed `"7"` -> `"Min: 7\n"`.
- AC-03: Integration test: feed `"0, -2, 5"` -> `"Min: -2\n"`.
- AC-04: Integration test: feed `"\n"` then `"1"`; assert output equals `"Error: please enter whole numbers separated by commas.\nMin: 1\n"` and that prompt was issued twice (by monkeypatching input or capturing prompt usage).
- AC-05: Integration test: feed `"1, two, 3"` then `"1,2,3"`; assert error printed once then success.
- AC-06: Integration test: feed `"3,,5"` then `"3,5"`; assert error then success.
- AC-07: Unit tests for parser reject `"1,2,"` and `",1,2"`; integration test can cover at least one of these for retry.
- AC-08: Integration test: monkeypatch input() to raise KeyboardInterrupt; assert no output; main returns 0.
- AC-09: Integration test: monkeypatch input() to raise EOFError; assert no output; main returns 0.
- AC-10:
  - Repo contains `apps/min_finder/README.md`.
  - `pytest` runs tests under `apps/min_finder/tests`.

## 4. Wireframes

### State: waiting for input
```
Enter numbers: _
```

### State: invalid input then re-prompt
```
Enter numbers: 3,,5
Error: please enter whole numbers separated by commas.
Enter numbers: _
```

### State: valid input then exit
```
Enter numbers: 3, 8 ,1
Min: 1
```

### State: Ctrl+C / EOF
```
Enter numbers: _
[Ctrl+C]
# exits with no additional output
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
| Acceptance Criterion | Design section |
|---|---|
| AC-01 valid list | HLD Main user flow; LLD Tests AC-01 |
| AC-02 single value | HLD Main user flow; LLD Tests AC-02 |
| AC-03 negatives/zero | LLD Parsing rules; LLD Tests AC-03 |
| AC-04 empty input retries | LLD Parsing rules; LLD Console loop; LLD Tests AC-04 |
| AC-05 non-integer token retries | LLD Parsing rules; LLD Tests AC-05 |
| AC-06 empty value between commas | LLD Parsing rules; LLD Tests AC-06 |
| AC-07 trailing/leading comma invalid | LLD Parsing rules; LLD Tests AC-07 |
| AC-08 Ctrl+C quiet exit | HLD Sequence diagram; LLD Console loop; LLD Tests AC-08 |
| AC-09 EOF quiet exit | HLD Sequence diagram; LLD Console loop; LLD Tests AC-09 |
| AC-10 tests + README | Architecture/Components affected; LLD File layout; LLD Tests AC-10 |

### Assumptions
- A1 (from story/plan): Any empty value produced by consecutive commas or leading/trailing commas (e.g., `3,,5`, `1,2,`, `,1,2`) is invalid and triggers the standard error message and re-prompt.

### Open Questions
- None. Requirements and clarifications fully specify behavior.
