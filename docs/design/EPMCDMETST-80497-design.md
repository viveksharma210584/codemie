# Technical Design - EPMCDMETST-80497

## 1. Architecture

### Context
This change adds a small Python console application that prompts the user for text and prints whether it is a palindrome. The app must retry on blank input and must exit after printing the result for the first non-blank input.

### Components
- CLI entrypoint: `app.py`
- Domain logic module: `palindrome.py`
- Automated tests: `tests/test_palindrome.py`
- Docs and dependencies: `README.md`, `requirements.txt`

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  U[User] -->|stdin| APP[app.py]
  APP -->|calls| PAL[palindrome.py
is_blank()
is_palindrome()]
  APP -->|stdout| U

  T[pytest] --> TESTS[tests/test_palindrome.py]
  TESTS -->|imports| PAL
```

### Key decisions
- Decision: Palindrome evaluation is case-insensitive and ignores spaces (ASCII space character) within the text.
  - Reason: Jira clarifications Q-001/Q-004 and AC-04.
- Decision: Blank input is defined as empty string or whitespace-only after trimming (`strip()`).
  - Reason: AC-01 and AC-05.
- Decision: Exact user-facing output strings are fixed and must match exactly.
  - Reason: AC-01..AC-03 and Q-005.
- Decision: App exits after printing the result for first non-blank input; Ctrl+C exits quietly.
  - Reason: AC-02/AC-03 and NFR.

## 2. High-Level Design

### Components affected
- New/updated: `app.py`, `palindrome.py`, `tests/test_palindrome.py`, `requirements.txt`, `README.md`

### Main user flow
```mermaid
sequenceDiagram
  actor User
  participant App as app.py
  participant Pal as palindrome.py

  User->>App: start `python app.py`
  loop until non-blank input
    App->>User: prompt for input
    User->>App: entered_text
    App->>Pal: is_blank(entered_text)
    alt blank
      App->>User: print "Error: please enter a word."
    else non-blank
      App->>Pal: is_palindrome(entered_text)
      alt palindrome
        App->>User: print "Palindrome"
      else not palindrome
        App->>User: print "Not a palindrome"
      end
      App-->>User: exit
    end
  end

  Note over User,App: Ctrl+C terminates app with no additional output.
```

## 3. Low-Level Design

### Files/modules

#### `palindrome.py`
Pure functions that encapsulate validation and palindrome logic.

Functions:
- `def is_blank(text: str | None) -> bool:`
  - Behavior:
    - Returns `True` if `text is None`.
    - Returns `True` if `text.strip() == ""`.
    - Else returns `False`.

- `def is_palindrome(text: str) -> bool:`
  - Inputs:
    - Expects a non-blank string (callers should guard with `is_blank`).
  - Normalization rules:
    - Case-insensitive: compare using `casefold()` (preferred) or `lower()`.
    - Ignore spaces: remove literal ASCII space characters (`" "`) from the string.
    - No other normalization: punctuation, digits, symbols remain and participate in comparison.
  - Algorithm:
    - `normalized = text.replace(" ", "").casefold()`
    - Return `normalized == normalized[::-1]`

Edge cases:
- Input contains multiple internal spaces: ignored.
- Input contains tabs/newlines: not removed by space removal; they only affect blank detection via `strip()`.
- Single-character normalized string returns `True`.

#### `app.py`
Console entrypoint.

Functions:
- `def main() -> int:`
  - Loop:
    - Read user input via `input(...)`.
    - If `is_blank(value)`: print error message and continue.
    - Else:
      - If `is_palindrome(value)`: print `Palindrome` else print `Not a palindrome`.
      - Return `0`.
  - Ctrl+C handling:
    - Wrap loop in `try/except KeyboardInterrupt`.
    - On interrupt: return `0` without printing.

- `if __name__ == "__main__": raise SystemExit(main())`

Validation rules and exact user-facing messages (verbatim):
- On blank input (empty or whitespace-only):
  - `Error: please enter a word.`
- On palindrome result:
  - `Palindrome`
- On non-palindrome result:
  - `Not a palindrome`

Notes:
- Prompt wording is not part of acceptance criteria; tests should not assert prompt text.

#### `tests/test_palindrome.py`
pytest tests. Focus on deterministic unit tests for helper functions and (optional) a CLI flow test that does not assert prompt text.

Proposed tests (minimum):
- `test_is_blank_empty_string()` -> True
- `test_is_blank_whitespace_only()` -> True
- `test_is_blank_non_whitespace()` -> False
- `test_is_palindrome_case_insensitive_spaces_ignored()` with `"Race car"` -> True
- `test_is_palindrome_true_simple()` with `"level"` -> True
- `test_is_palindrome_false()` with `"hello"` -> False

Optional CLI behavior test:
- Simulate inputs: first blank ("   "), then `"Race car"`.
- Assert stdout contains exactly these printed lines in order:
  1) `Error: please enter a word.`
  2) `Palindrome`
- Do not assert prompt contents.

#### `requirements.txt`
- Must include `pytest`.
- Version pinning is optional; keep minimal (`pytest>=7`) as long as compatible with Python 3.12.

#### `README.md`
- Run: `python app.py`
- Tests: `pytest`
- Document behavior:
  - case-insensitive
  - spaces ignored
  - punctuation not specially handled
  - blank input retries

### Test approach per acceptance criterion
- AC-01 (Blank input retry)
  - Prefer CLI-level test simulating blank then non-blank; assert first printed line is exactly `Error: please enter a word.` and that a second read occurs (implied by second output).
- AC-02 (Palindrome output)
  - Unit test for `is_palindrome("Race car") is True`.
  - CLI optional: assert printed line exactly `Palindrome` and program terminates.
- AC-03 (Not a palindrome output)
  - Unit test for `is_palindrome("hello") is False`.
  - CLI optional: assert printed line exactly `Not a palindrome` and program terminates.
- AC-04 (Space handling rules)
  - Unit tests with internal spaces and mixed case.
- AC-05 (Blank detection helper)
  - Unit tests for `""`, whitespace-only, and non-whitespace strings.
- AC-06 (Automated tests)
  - Ensure `pytest` runs green and covers at least the minimum cases above.
- AC-07 (README)
  - Review-only: verify instructions present and accurate.

## 4. Wireframes

### Console - initial prompt
```
[console]
<user runs: python app.py>

<app prompts for input>
```

### Console - blank input error then reprompt
```
[console]
<user enters: "   ">
Error: please enter a word.

<app prompts for input again>
```

### Console - palindrome result then exit
```
[console]
<user enters: "Race car">
Palindrome
<process exits>
```

### Console - not a palindrome result then exit
```
[console]
<user enters: "hello">
Not a palindrome
<process exits>
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 -> HLD (Main user flow), LLD (`app.py` loop; exact error message)
- AC-02 -> HLD (result branch), LLD (`is_palindrome`; exact output)
- AC-03 -> HLD (result branch), LLD (`is_palindrome`; exact output)
- AC-04 -> Architecture (decision), LLD (`is_palindrome` normalization)
- AC-05 -> LLD (`is_blank` rules)
- AC-06 -> LLD (tests), Architecture (pytest)
- AC-07 -> LLD (README content)

### Assumptions
- Only ASCII space characters are ignored for palindrome comparison; all other characters (including punctuation) are compared as-is.
- Prompt text is not part of the acceptance criteria and is not asserted in tests.

### Open Questions
- None (all behavior specified by Jira story and clarifications).
