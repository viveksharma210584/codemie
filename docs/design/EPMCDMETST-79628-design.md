# Technical Design - EPMCDMETST-79628

## 1. Architecture

### Context
A small Python console application converts a user-provided temperature in Celsius to Fahrenheit and prints the result formatted to 1 decimal place. The program must validate input, retry on invalid input, and exit quietly on Ctrl+C.

### Components
- Console user (stdin/stdout)
- `app.py` (CLI entry point, input loop, formatting, exit behavior)
- `converter.py` (pure conversion and parsing logic)
- `tests/` (pytest unit and console-level tests)

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout), no GUI
- Test framework: pytest
- OS target: Windows 10/11 (but logic is cross-platform)

### Component diagram

```mermaid
flowchart LR
    U[Console User] -->|stdin| APP[app.py
input loop]
    APP -->|calls| CONV[converter.py
parse_celsius/to_fahrenheit]
    CONV --> APP
    APP -->|stdout| U

    T[pytest] -->|imports| CONV
    T -->|imports| APP
```

### Key decisions
- Separate pure functions (`converter.py`) from I/O (`app.py`) to allow deterministic unit testing.
- Use `text.strip()` for trimming and `float()` for parsing; treat empty/whitespace-only as invalid.
- Use formatting `f"{fahrenheit:.1f} F"` to ensure exactly 1 decimal output.
- Catch `KeyboardInterrupt` around the prompt loop and exit without printing.


## 2. High-Level Design

### Main user flow
- App starts and prompts for Celsius.
- User enters value.
  - If empty after trim or not parseable as float: print error message and re-prompt.
  - If parseable: convert to Fahrenheit, print formatted result, exit.
- If user presses Ctrl+C while waiting for input: exit immediately with no output.

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant A as app.py
    participant C as converter.py

    A->>U: prompt for Celsius
    U-->>A: user input text
    alt empty/whitespace or non-numeric
        A->>C: parse_celsius(text)
        C-->>A: raises ValueError
        A->>U: prints "Error: please enter a number."
        A->>U: prompt again
    else valid number
        A->>C: parse_celsius(text)
        C-->>A: celsius float
        A->>C: to_fahrenheit(celsius)
        C-->>A: fahrenheit float
        A->>U: prints "<F> F" (1 decimal)
        A-->>U: exit
    end
    opt Ctrl+C
        U-->>A: KeyboardInterrupt
        A-->>U: exit quietly (no output)
    end
```

Components affected
- `app.py`: implements the loop, exact message printing, and KeyboardInterrupt handling.
- `converter.py`: implements parsing and conversion functions.
- `tests/`: tests for converter behavior and recommended console loop behavior.
- `README.md`, `requirements.txt`: usage and dependency setup.


## 3. Low-Level Design

### 3.1 Files/modules

#### `converter.py`
Pure logic module.

Functions (signatures)
- `def parse_celsius(text: str) -> float:`
  - Behavior:
    - `trimmed = text.strip()`
    - If `trimmed == ""`: raise `ValueError`
    - Try `value = float(trimmed)`
      - If `float()` raises `ValueError`: raise `ValueError`
    - Return `value`
  - Validation rules:
    - Whitespace-only is invalid.
    - Non-numeric (e.g., `abc`) is invalid.
    - Decimals and negatives are allowed.
  - Notes:
    - Scientific notation is not required by story; `float()` will accept it, but no tests depend on it.

- `def to_fahrenheit(celsius: float) -> float:`
  - Behavior: `return celsius * 9 / 5 + 32`

#### `app.py`
Console entrypoint.

Functions (signatures)
- `def format_fahrenheit(value: float) -> str:`
  - Returns the output line string as `f"{value:.1f} F"`.

- `def run(prompt: str = "Enter temperature in Celsius: ") -> int:`
  - Loop:
    - `try: raw = input(prompt)`
      - If `KeyboardInterrupt`: return `0` immediately (no prints).
    - `try: c = parse_celsius(raw)`
      - On `ValueError`:
        - Print exact error message (see below).
        - Continue loop.
    - Compute `f = to_fahrenheit(c)`.
    - Print `format_fahrenheit(f)`.
    - Return `0`.

- `if __name__ == "__main__": raise SystemExit(run())`

Prompt text
- Not specified by Jira; use a simple stable default:
  - `Enter temperature in Celsius: `

### 3.2 Exact user-facing messages (verbatim)
The following strings must match exactly.

- Error message (on invalid input):
  - `Error: please enter a number.`

- Success output format (single line):
  - `"<F> F"` where `<F>` is the Fahrenheit value rounded/formatted to 1 decimal place.
  - Examples required by AC:
    - `32.0 F`
    - `97.9 F`
    - `-40.0 F`

Important constraints
- Do not print additional labels (e.g., "Fahrenheit:") or extra whitespace on the output line.
- On Ctrl+C: print nothing.

### 3.3 Edge cases
- Input: `""` or whitespace-only: triggers error and re-prompt.
- Input: `"abc"`: triggers error and re-prompt.
- Input: leading/trailing whitespace around a valid number: accepted.
- Negative values: accepted.
- Very large/small floats: accepted as per Python float range (no extra handling required).

### 3.4 Test approach (per acceptance criterion)

Test suite: pytest.

- AC-01 (valid integer input):
  - Unit: `to_fahrenheit(0) == 32.0`.
  - Recommended integration: patch `builtins.input` to return `"0"`, run `run()`, capture stdout equals `"32.0 F\n"`.

- AC-02 (valid decimal + trimming):
  - Unit: `parse_celsius("  36.6  ") == 36.6`.
  - Recommended integration: input `"  36.6  "` => stdout `"97.9 F\n"`.

- AC-03 (valid negative):
  - Unit: `to_fahrenheit(-40) == -40.0`.
  - Recommended integration: input `"-40"` => stdout `"-40.0 F\n"`.

- AC-04 (empty/whitespace-only retries):
  - Unit: `parse_celsius("   ")` raises `ValueError`.
  - Recommended integration: simulate two inputs: whitespace then `0`; stdout should include exactly one error line then success line.

- AC-05 (non-numeric retries):
  - Unit: `parse_celsius("abc")` raises `ValueError`.
  - Recommended integration: simulate `"abc"` then `"0"`; stdout error then success.

- AC-06 (Ctrl+C exits quietly):
  - Recommended integration: patch `builtins.input` to raise `KeyboardInterrupt`; verify stdout is empty and exit code is 0.

- AC-07 (unit tests included):
  - Ensure tests exist for:
    - `to_fahrenheit(0) == 32.0`
    - `to_fahrenheit(-40) == -40.0`
    - `parse_celsius` trims and parses decimals/negatives
    - `parse_celsius` rejects empty/whitespace and non-numeric

- AC-08 (README):
  - Manual: follow README steps to install requirements and run `python app.py` / `pytest`.


## 4. Wireframes

Console is the only UI. Wireframes show expected console states.

### 4.1 Initial prompt

```
Enter temperature in Celsius: |
```

### 4.2 Invalid input: empty or non-numeric (re-prompt)

```
Enter temperature in Celsius: 
Error: please enter a number.
Enter temperature in Celsius: |
```

### 4.3 Valid input: prints result and exits

```
Enter temperature in Celsius: 36.6
97.9 F
```

### 4.4 Ctrl+C during prompt (quiet exit)

```
Enter temperature in Celsius: ^C
```


## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2, 3.1 (`to_fahrenheit`, `run`), 3.2 (output), 3.4 tests, 4.3
- AC-02: Sections 2, 3.1 (`parse_celsius` trimming), 3.2, 3.4 tests, 4.3
- AC-03: Sections 2, 3.1, 3.2, 3.4 tests, 4.3
- AC-04: Sections 2, 3.1 (`parse_celsius`), 3.2 (exact error), 3.4 tests, 4.2
- AC-05: Sections 2, 3.1, 3.2, 3.4 tests, 4.2
- AC-06: Sections 2, 3.1 (`run` KeyboardInterrupt), 3.2 (no output), 3.4 tests, 4.4
- AC-07: Section 3.4
- AC-08: Section 1 (stack), Section 3.1 (files), README referenced in Sections 2 and 3.4

### Assumptions
- Prompt text is not specified by the story; use `Enter temperature in Celsius: ` and avoid other output.
- Scientific notation is not required; `float()` behavior is acceptable either way.

### Open Questions
- None (prompt text not specified; handled via assumption above).
