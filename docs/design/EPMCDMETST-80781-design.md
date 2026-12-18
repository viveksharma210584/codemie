# Technical Design - EPMCDMETST-80781

## 1. Architecture

### Context
This change adds a small Python console application located in `apps/vowel_counter` that repeatedly prompts the user for a word and prints the number of vowels in the trimmed input. It must match exact prompt/output strings and handle invalid input and termination signals per the Jira acceptance criteria.

### Components
- `apps/vowel_counter/app.py`
  - CLI loop: prompt -> read input -> validate -> count -> print -> exit
  - Small, testable vowel counting function
- `apps/vowel_counter/tests/*` (pytest)
  - Unit tests for vowel counting
  - Integration-style tests for prompt/output/looping/EOF/Ctrl+C
- `apps/vowel_counter/README.md`
  - Run and test instructions

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Component diagram

```mermaid
flowchart TD
  U[Console user] -->|stdin| A[apps/vowel_counter/app.py]
  A -->|stdout| U
  T[pytest tests] --> A
```

### Key decisions
- Decision: Implement vowel counting as a pure function, called by the CLI loop.
  - Reason: Enables fast unit tests and reduces risk around mocking interactive IO.
- Decision: Treat input as invalid if empty after `strip()`.
  - Reason: Matches AC-02 and clarifications.
- Decision: Catch `EOFError` and `KeyboardInterrupt` around the prompt/read and exit without printing anything.
  - Reason: Matches AC-05.
- Decision: Keep dependencies minimal (standard library + pytest only).
  - Reason: No packaging/extra scope; Windows 10/11 compatibility.

## 2. High-Level Design

### Main user flow
- Start program
- Prompt user with exact prompt text
- Read a line from stdin
  - If EOF or Ctrl+C: exit quietly with code 0
- Trim whitespace
  - If empty: print exact error message; loop back to prompt
  - Else: count vowels (a/e/i/o/u, case-insensitive; exclude y)
- Print exact result and exit code 0

### Sequence diagram

```mermaid
sequenceDiagram
  participant User
  participant App as app.py

  App->>User: print prompt "Enter a word: "
  User->>App: input line
  alt EOF or Ctrl+C
    App-->>User: (no output)
    App->>App: exit(0)
  else line received
    App->>App: trimmed = line.strip()
    alt trimmed == ""
      App->>User: print "Error: please enter a word."
      App->>User: print prompt "Enter a word: "
      User->>App: input line
      App->>App: (repeat until valid)
    else valid
      App->>App: n = count_vowels(trimmed)
      App->>User: print "Vowels: <n>"
      App->>App: exit(0)
    end
  end
```

### Components affected
- New folder content under `apps/vowel_counter/` (app, tests, README).
- No other repository components are affected.

## 3. Low-Level Design

### Files / modules

#### `apps/vowel_counter/app.py`

Constants (exact user-facing strings):
- `PROMPT = "Enter a word: "`
- `ERROR_EMPTY = "Error: please enter a word."`
- `RESULT_PREFIX = "Vowels: "` (used to form `Vowels: <n>`)

Functions:
- `def count_vowels(word: str) -> int:`
  - Input: `word` is expected to already be trimmed; function will still work if not.
  - Behavior:
    - Counts only the characters in set `{a, e, i, o, u}`.
    - Case-insensitive (use `casefold()` or `lower()`).
    - `y` is not a vowel.
  - Returns: integer count.

- `def run(input_fn=input, output_fn=print) -> int:`
  - Purpose: testable entry point that can be exercised with injected IO.
  - Pseudocode:
    - loop:
      - try: `raw = input_fn(PROMPT)`
      - except (EOFError, KeyboardInterrupt): return 0
      - `trimmed = raw.strip()`
      - if `trimmed == ""`:
        - `output_fn(ERROR_EMPTY)`
        - continue
      - `n = count_vowels(trimmed)`
      - `output_fn(f"Vowels: {n}")`
      - return 0

- `def main() -> None:`
  - Calls `raise SystemExit(run())`.

- `if __name__ == "__main__": main()`

Validation rules and edge cases:
- Trimming: Use `str.strip()` to remove leading/trailing whitespace.
- Empty after trimming is invalid (including input "" and "   ").
- Accept any other text as "word" (letters, digits, punctuation are allowed); only vowel letters are counted.
- Ctrl+C and EOF:
  - `KeyboardInterrupt` (Ctrl+C) or `EOFError` must produce no additional output and return/exit 0.

Exact user-facing messages (MUST MATCH):
- Prompt: `Enter a word: `
- Error: `Error: please enter a word.`
- Success output format: `Vowels: <n>`

#### `apps/vowel_counter/tests/test_app.py`

Test strategy aligns to AC-01..AC-06.

Suggested helpers (in tests only):
- Use `monkeypatch` to replace `builtins.input` and/or call `run()` with custom `input_fn`.
- Use `capsys` to capture stdout.

Tests (by acceptance criterion):
- AC-01 prompt exactness
  - Arrange: `input_fn` returns a valid word.
  - Assert: prompt passed to `input_fn` is exactly `Enter a word: `.

- AC-02 re-prompt on empty-after-trim
  - Arrange: input sequence: `"   "` then `"abc"`.
  - Assert stdout lines exactly:
    1. `Error: please enter a word.`
    2. `Vowels: 1`
  - Also assert that `input_fn` was called twice (reprompt).

- AC-03 vowel counting rules
  - Unit tests for `count_vowels`:
    - `"aEi"` -> 3
    - `"Yy"` -> 0
    - `"rhythm"` -> 0
    - `"education"` -> 5

- AC-04 exit after success
  - Arrange: input sequence `"abc"` then (if called again) fail.
  - Assert: `run()` returns 0 after first valid input and does not request more input.

- AC-05 EOF/Ctrl+C quiet exit
  - EOF: `input_fn` raises `EOFError`; assert `run()` returns 0 and captured stdout is empty.
  - Ctrl+C: `input_fn` raises `KeyboardInterrupt`; assert `run()` returns 0 and captured stdout is empty.

Notes on exact string assertions:
- Use `capsys.readouterr().out.splitlines()` for line-level comparisons.
- Ensure tests do not include extra whitespace; match punctuation exactly.

#### `apps/vowel_counter/README.md`

Content requirements:
- How to run (exact command): `python apps/vowel_counter/app.py`
- How to run tests (from repo root): `pytest`
- Brief description of behavior (vowels a/e/i/o/u, case-insensitive, y excluded; trims whitespace; reprompts on empty).

## 4. Wireframes

### State: Initial prompt

```
Enter a word: _
```

### State: Invalid input (empty after trimming) then reprompt

```
Enter a word:    
Error: please enter a word.
Enter a word: _
```

### State: Valid input then output and exit

```
Enter a word: education
Vowels: 5
```

### State: EOF or Ctrl+C

```
Enter a word: ^D
<no output; process exits with code 0>
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 (prompt text exactly `Enter a word: `):
  - HLD: Main user flow; Sequence diagram
  - LLD: `PROMPT` constant; prompt assertion test
- AC-02 (trim; empty -> exact error then reprompt):
  - HLD: Main user flow; Sequence diagram
  - LLD: validation rules; `ERROR_EMPTY` constant; reprompt test
- AC-03 (count vowels a/e/i/o/u case-insensitive; y excluded; print `Vowels: <n>`):
  - HLD: Main user flow
  - LLD: `count_vowels`; unit tests; exact success format
- AC-04 (after success exit 0, no further prompts):
  - HLD: Sequence diagram
  - LLD: `run()` returns 0 after printing; test ensures no extra input calls
- AC-05 (Ctrl+C/EOF exit quietly with code 0):
  - HLD: Sequence diagram
  - LLD: exception handling around input; tests for quiet behavior
- AC-06 (pytest tests verify behaviors and exact strings):
  - LLD: tests section
- AC-07 (README present with run/test instructions):
  - LLD: README section

### Assumptions
- None.

### Open Questions
- None.
