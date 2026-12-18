# Technical Design - EPMCDMETST-80901

## 1. Architecture

### Context
This change adds a small, self-contained Python console application under `apps/max_finder` that repeatedly prompts for a comma-separated list of whole numbers, prints the maximum, and exits. Invalid inputs print an error and reprompt. EOF/Ctrl+C exits quietly.

### Components
- Console UI (stdin/stdout): prompt, read input, print output/errors.
- Parsing/validation: strict parsing of comma-separated whole numbers with whitespace trimming.
- Max computation: compute maximum of parsed integers.
- Tests: pytest unit tests for parsing and I/O-loop behavior.
- Documentation: README in `apps/max_finder`.

### Stack
- Language/runtime: Python 3.12+
- UI: Python console (`input()`, `print()`)
- Test framework: pytest

### Component diagram
```mermaid
graph TD
  U[Console User] -->|stdin| APP[apps/max_finder/app.py]
  APP -->|stdout| U
  APP --> PARSE[parse_numbers(text)->list[int]]
  APP --> MAX[max(list[int])->int]
  TESTS[pytest] -->|imports/calls| APP
  TESTS --> PARSE
```

### Key decisions
- Use a pure helper function for parsing/validation (decision) / keeps logic testable and avoids I/O in unit tests (reason).
- Centralize user-facing strings as constants (decision) / ensures exact messages and easy assertion in tests (reason).
- Handle `EOFError` and `KeyboardInterrupt` at the input loop boundary (decision) / ensures quiet exit with code 0 with no extra output (reason).

## 2. High-Level Design

### Main user flow
- App starts and enters a loop.
- Prints prompt exactly `Enter numbers: ` and reads one line.
- Trims whitespace around full input; validates non-empty.
- Splits by comma, trims each token.
- Validates each token is a whole number (optional leading `-`, digits only) and no token is empty.
- On valid parse: computes max and prints exactly `Max: <n>` then exits with code 0.
- On invalid parse: prints exactly `Error: please enter whole numbers separated by commas.` and repeats.
- On Ctrl+C or EOF: exits quietly with code 0 and no output.

### Sequence diagram
```mermaid
sequenceDiagram
  actor User
  participant App as app.py
  participant Parser as parse_numbers

  loop until success or exit
    App->>User: Enter numbers: 
    User-->>App: line (or EOF/Ctrl+C)
    alt EOF or Ctrl+C
      App-->>User: (no output)
      App-->>App: exit(0)
    else line provided
      App->>Parser: parse_numbers(line)
      alt valid
        Parser-->>App: list[int]
        App-->>User: Max: <n>
        App-->>App: exit(0)
      else invalid
        Parser-->>App: raises ValueError
        App-->>User: Error: please enter whole numbers separated by commas.
      end
    end
  end
```

### Components affected
- New: `apps/max_finder/app.py`
- New: `apps/max_finder/README.md`
- New: `apps/max_finder/tests/test_parser.py` (unit)
- New: `apps/max_finder/tests/test_cli.py` (I/O loop)

## 3. Low-Level Design

### Files/modules

#### `apps/max_finder/app.py`

Constants (exact user-facing strings):
- `PROMPT = "Enter numbers: "`
- `ERROR_MESSAGE = "Error: please enter whole numbers separated by commas."`
- `SUCCESS_PREFIX = "Max: "` (used to print `Max: <n>`)

Functions:
- `def parse_numbers(raw: str) -> list[int]:`
  - Input: raw user input string (may include surrounding whitespace).
  - Output: list of parsed integers.
  - Raises: `ValueError` if invalid.

- `def run(input_fn=input, output_fn=print) -> int:`
  - Drives the prompt/reprompt loop.
  - Returns process exit code (always 0 per requirements).
  - Dependency injection via `input_fn`/`output_fn` to simplify tests without subprocess.

- `def main() -> None:`
  - Calls `run()` and returns.

- `if __name__ == "__main__": main()`

Parsing/validation rules (must match Jira AC exactly):
1. Trim whitespace around the whole input: `raw = raw.strip()`.
2. If the trimmed input is empty -> invalid.
3. Split by commas: `parts = raw.split(',')`.
4. For each part:
   - `token = part.strip()`.
   - If token is empty -> invalid (rejects `3,,5`, `,3`, `3,`).
   - Token must represent a whole number:
     - Allowed forms: `"0"`, positive digits, negative with leading `-` followed by digits.
     - Disallowed: decimals (`1.2`), plus sign (`+1`), scientific notation (`1e3`), spaces within token, letters.
   - Convert using `int(token)` only after validating format.
5. Return list[int].

Max computation:
- After successful parse: `m = max(nums)`.
- Print exactly: `output_fn(f"Max: {m}")`.

I/O loop behavior:
- Read input with `input_fn(PROMPT)`.
- Catch `EOFError` and `KeyboardInterrupt`:
  - Return 0 immediately.
  - Do not print anything.
- On `ValueError` from parser:
  - Print exactly: `output_fn(ERROR_MESSAGE)`
  - Continue loop.

Edge cases:
- Single number `"42"` -> valid; output `Max: 42`.
- All negative numbers `"-5,-2"` -> valid; output `Max: -2`.
- Leading zeros `"001,2"` -> treated as whole numbers by `int`; acceptable since still whole number.
- Any empty token after trimming -> invalid.

Exact messages (verbatim):
- Prompt: `Enter numbers: `
- Success: `Max: <n>`
- Error: `Error: please enter whole numbers separated by commas.`

#### `apps/max_finder/tests/test_parser.py`
Unit tests target `parse_numbers` directly.

Recommended tests (examples):
- Valid:
  - `"3, 8 ,1" -> [3,8,1]`
  - `"42" -> [42]`
  - `"-5, 0, -2" -> [-5,0,-2]`
- Invalid raises `ValueError`:
  - `""`, `"   "`
  - `"3,,5"`, `",3"`, `"3,"`
  - `"1.2,3"`, `"a,2"`

#### `apps/max_finder/tests/test_cli.py`
Tests target `run()` to verify prompt usage, reprompt, and quiet exits.

Approach:
- Provide a stub `input_fn` that:
  - Captures the prompt argument(s) to assert prompt exactness.
  - Returns staged inputs (e.g., invalid then valid).
  - Raises `EOFError` or `KeyboardInterrupt` for AC-06.
- Provide an `output_fn` that appends to a list for assertions.

Test approach per acceptance criterion:
- AC-01: Assert `input_fn` called with prompt exactly `Enter numbers: `.
- AC-02: Inputs: `"3, 8 ,1"` -> outputs exactly one line `Max: 8`; return code 0.
- AC-03: Input `"42"` -> output `Max: 42`; return code 0.
- AC-04: Input `"-5, 0, -2"` -> output `Max: 0`; return code 0.
- AC-05: Inputs: `""` then `"3,4"` -> outputs first error line exactly then success; asserts reprompt occurs (multiple prompt captures).
- AC-06: Input_fn raises `EOFError` (and separately `KeyboardInterrupt`) -> no output; return code 0.
- AC-07: Covered by repository structure and presence of README/tests under `apps/max_finder` (checked in review); optionally a lightweight test can assert module imports without relying on files outside the folder.

## 4. Wireframes

Console states (text-only).

### State A: Prompt
```
Enter numbers: 
```

### State B: Error then reprompt
```
Enter numbers: 
Error: please enter whole numbers separated by commas.
Enter numbers: 
```

### State C: Success and exit
```
Enter numbers: 
Max: <n>
```

### State D: EOF/Ctrl+C exit (quiet)
```
Enter numbers: 
[no further output; process exits 0]
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 Prompt text -> HLD Main user flow; LLD `run()` and constants; CLI wireframes.
- AC-02 Valid parsing with whitespace -> Architecture parsing component; LLD parsing rules; tests in `test_parser.py` and `test_cli.py`.
- AC-03 Single number -> LLD parsing rules; tests.
- AC-04 Negative and zero allowed -> LLD parsing rules; tests.
- AC-05 Invalid input causes error and reprompt -> LLD I/O loop behavior; exact error message; tests.
- AC-06 Exit behavior on Ctrl+C/EOF -> LLD exception handling in `run()`; tests.
- AC-07 Artifacts in folder -> Architecture components list; repo layout section in HLD; review checklist in tests approach.

### Assumptions
- README filename can be `README.md` as long as it is within `apps/max_finder`.

### Open Questions
- None (requirements fully specified in Jira story and plan).
