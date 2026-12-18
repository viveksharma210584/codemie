# Technical Design - EPMCDMETST-80839

## 1. Architecture

### Context
A small Python console application that:
- Prompts the user for a sentence.
- Re-prompts on empty/whitespace-only input.
- Prints the provided sentence in title case.

Source of truth:
- Jira story EPMCDMETST-80839 (AC-01..AC-06, clarifications/assumptions).
- Plan: docs/plans/EPMCDMETST-80839-plan.md.

### Components
- Console UI (stdin/stdout): prompt, read input, print messages.
- Application logic: input validation and conversion to title case.
- Tests (pytest): unit and console-loop behavior verification.
- Documentation: README in apps/title_case.

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout)
- Test framework: pytest

### Component diagram

```mermaid
flowchart LR
  U[User] -->|types input| STDIN[stdin]
  STDIN --> APP[apps/title_case/app.py\nmain() + title_case()]
  APP --> STDOUT[stdout]
  STDOUT --> U

  TEST[pytest] -->|imports & runs| APP
```

### Key decisions
- Title case rule: use Python built-in `str.title()` (per Jira assumptions A1 / Q-001).
- Empty input definition: treat empty string and whitespace-only as empty via `sentence.strip() == ""` (A2 / Q-002).
- Punctuation/numbers: preserved; casing around them follows `str.title()` behavior (A3 / Q-003).
- Exact user-facing strings are fixed to satisfy ACs (AC-01..AC-03).

## 2. High-Level Design

### Main user flow
- App starts.
- Prompt user with exact prompt.
- If input is empty/whitespace-only:
  - Print exact error.
  - Loop back to prompt.
- Else:
  - Convert to title case.
  - Print `Title: <text>`.
  - Exit.

### Sequence diagram

```mermaid
sequenceDiagram
  participant User
  participant App as app.py

  loop Until non-empty sentence
    App->>User: Enter a sentence: 
    User->>App: sentence
    alt sentence is empty or whitespace-only
      App->>User: Error: please enter a sentence.
    else sentence is non-empty
      App->>App: title_case(sentence)
      App->>User: Title: <text>
    end
  end
```

### Components affected
- New/updated application entry point: `apps/title_case/app.py`.
- New tests under repo test conventions (pytest).
- New README: `apps/title_case/README.md`.

## 3. Low-Level Design

### Files/modules

1) `apps/title_case/app.py`
- Responsibilities:
  - Define pure conversion logic in a function.
  - Implement console loop with exact prompt and messages.

2) `tests/test_title_case_app.py` (exact path may follow repo conventions; tests must be discoverable by pytest)
- Responsibilities:
  - Verify prompt argument passed to `input()` exactly.
  - Verify validation loop behavior and exact printed lines.
  - Verify title casing output is based on `str.title()`.

3) `apps/title_case/README.md`
- Responsibilities:
  - Describe prerequisites, how to run, how to test.

### Functions and signatures

In `apps/title_case/app.py`:

- `def title_case(sentence: str) -> str:`
  - Returns: `sentence.title()`
  - Notes: This is intentionally thin to match assumption A1.

- `def is_empty_input(sentence: str) -> bool:`
  - Returns: `True` if `sentence.strip() == ""`, else `False`.

- `def main() -> None:`
  - Loop:
    - `sentence = input(PROMPT)`
    - If `is_empty_input(sentence)`:
      - `print(ERROR_EMPTY)`
      - continue
    - else:
      - `print(f"{TITLE_PREFIX}{title_case(sentence)}")`
      - return

- Constants (to avoid string drift):
  - `PROMPT = "Enter a sentence: "`
  - `ERROR_EMPTY = "Error: please enter a sentence."`
  - `TITLE_PREFIX = "Title: "`

Entrypoint:
- `if __name__ == "__main__": main()`

### Validation rules
- Empty input check:
  - Condition: `sentence.strip() == ""`
  - Behavior:
    - Print exact message: `Error: please enter a sentence.`
    - Re-prompt.

### Exact user-facing messages (verbatim)
- Prompt (passed to `input()` exactly):
  - `Enter a sentence: `
- Empty input error (printed exactly):
  - `Error: please enter a sentence.`
- Success output prefix (printed exactly, followed by converted text):
  - `Title: `

### Edge cases
- Whitespace-only input (e.g., "   ") is treated as empty and triggers the error + re-prompt.
- Mixed casing input uses `str.title()` rules (e.g., "hELLo" -> "Hello").
- Punctuation/hyphens/apostrophes/numbers are preserved; `str.title()` determines casing of letter segments.
- The app exits after printing the title-cased output for the first valid input.

### Test approach (mapped to acceptance criteria)

- AC-01 (Prompt text exact)
  - Patch/monkeypatch `builtins.input` to record the prompt parameter.
  - Assert it was called with exactly `"Enter a sentence: "`.

- AC-02 (Empty input validation loop)
  - Provide a sequence of inputs: `["", "   ", "hello world"]`.
  - Capture stdout.
  - Assert stdout contains two lines exactly equal to `Error: please enter a sentence.` (each on its own line).
  - Assert final output line equals `Title: Hello World`.

- AC-03 (Title case output format)
  - Unit-test `title_case()` directly for representative cases:
    - `"hello world" -> "Hello World"`
    - `"mIxEd CaSe" -> "Mixed Case"`
  - Console test asserts the printed line starts with `Title: ` and matches expected converted text.

- AC-04 (App folder + entrypoint)
  - Test imports `apps.title_case.app` or verifies file existence via import (depending on repo conventions).

- AC-05 (Tests present and runnable)
  - Ensure tests are standard pytest tests and run with `pytest`.

- AC-06 (README present)
  - Add README file; optionally test for file existence if repository practice includes documentation checks (not required by Jira, but allowed).

## 4. Wireframes

### State 1: Initial prompt

```
Console:

Enter a sentence: _
```

### State 2: Empty input error then re-prompt

```
Console:

Enter a sentence: 
Error: please enter a sentence.
Enter a sentence: _
```

### State 3: Success output and exit

```
Console:

Enter a sentence: hello world
Title: Hello World
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 Prompt text exact -> HLD: Main user flow; LLD: Exact messages; Tests: AC-01
- AC-02 Empty input validation loop -> HLD: Main user flow; LLD: Validation rules; Tests: AC-02; Wireframes: State 2
- AC-03 Title case output format -> LLD: title_case() and messages; Tests: AC-03; Wireframes: State 3
- AC-04 App folder + entrypoint -> Architecture/Components; LLD: Files/modules
- AC-05 Tests present and runnable -> Architecture/Stack; LLD: Test approach
- AC-06 README present -> Architecture/Components; LLD: Files/modules

### Assumptions (from Jira)
- A1: Title case is implemented using Python `str.title()`.
- A2: Whitespace-only input is treated as empty.
- A3: Punctuation/numbers are preserved and cased per `str.title()` behavior.

### Open Questions
- None beyond the Jira-documented assumptions (Q-001..Q-005 already resolved as assumptions/answers in the story).
