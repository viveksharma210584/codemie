# Technical Design - EPMCDMETST-79631

## 1. Architecture

### Context
A simple Windows console application (Python 3.12+) that prompts the user for text, validates non-blank input (blank meaning empty or whitespace-only after trimming), prints the reversed text, and exits.

### Components
- app.py: Console I/O loop; calls core logic; handles KeyboardInterrupt.
- reverser.py: Pure functions for validation and reversal.
- tests/test_reverser.py: Pytest unit tests for pure functions.
- requirements.txt, README.md: Developer dependencies and usage.

### Stack
- Language/runtime: Python 3.12+
- UI: Console (stdin/stdout via input()/print())
- Test framework: pytest

### Component diagram
```mermaid
flowchart TD
  U[User] -->|stdin| APP[app.py\nconsole loop]
  APP --> REV[reverser.py\nis_blank(), reverse_text()]
  APP -->|stdout| U
  T[pytest] --> REV
```

### Key decisions
- Keep core logic in pure functions (reverser.py) / keep I/O in app.py
  - Reason: enables easy unit testing and avoids coupling to console.
- Validation trims only for blank detection; reversal uses original input
  - Reason: matches Jira assumption A2 and AC-03.
- Catch KeyboardInterrupt at the top-level prompt loop
  - Reason: ensures Ctrl+C exits quietly without a stack trace (AC-04).

## 2. High-Level Design

### Main user flow
- Start app (python app.py).
- Prompt user for text.
- If input is blank after trimming: print error message and re-prompt.
- Else: reverse the original input character-by-character, print output, and exit.
- If user presses Ctrl+C while prompting: exit immediately with no stack trace.

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py
  participant R as reverser.py

  U->>A: launch python app.py
  loop until valid input
    A->>U: prompt (input())
    alt Ctrl+C
      U-->>A: KeyboardInterrupt
      A-->>U: (no output)
      A-->>U: process exits
    else User enters text
      U-->>A: text
      A->>R: is_blank(text)
      alt blank
        R-->>A: True
        A-->>U: print Error: please enter a word.
      else non-blank
        R-->>A: False
        A->>R: reverse_text(text)
        R-->>A: reversed
        A-->>U: print Reversed: <reversed>
        A-->>U: process exits
      end
    end
  end
```

### Components affected
- New/updated: app.py, reverser.py, tests/test_reverser.py
- Documentation: README.md, requirements.txt

## 3. Low-Level Design

### Modules, files, and function signatures

#### reverser.py
- def is_blank(text: str | None) -> bool:
  - Returns True if text is None or text.strip() == "".
- def reverse_text(text: str) -> str:
  - Returns the character-by-character reverse of text (no trimming), e.g. text[::-1].

#### app.py
- def main() -> int:
  - Runs the prompt/validate loop.
  - Exits quietly on KeyboardInterrupt.
  - Returns an exit code (0).
- if __name__ == "__main__":
  - raise SystemExit(main())

### Validation rules
- Blank input definition: input is considered blank when input_str.strip() == "".
- On blank input: print the exact message and re-prompt.

### Exact user-facing messages (verbatim)
- Error message on blank input:
  - Error: please enter a word.
- Output message on success:
  - Reversed: <text>
  - Where <text> is replaced with the reversed string.

Notes:
- Prompt text is intentionally unspecified by the story (Assumption A1). Use a simple prompt such as "Enter text: " but do not add extra user-visible messages besides prompt, error, and success line.

### Edge cases
- Input is empty string "": treated as blank; show error; re-prompt.
- Input is whitespace-only ("   ", "\t\n"): treated as blank; show error; re-prompt.
- Input includes leading/trailing spaces but also characters ("  hi  "):
  - Not blank; reverse the original input including those spaces -> "  ih  ".
- Input includes internal spaces/symbols ("a b!", "!@#"):
  - Reverse strictly by characters.
- Ctrl+C at prompt:
  - Exit with no stack trace; no required output.

### Test approach per acceptance criterion

- AC-01 Valid input reverses and exits
  - Unit test reverse_text("hello") == "olleh".
  - (App exit is I/O; not required to unit test per scope; manual smoke covered in README.)
- AC-02 Blank input shows error and re-prompts
  - Unit test is_blank("") is True; is_blank("   ") is True.
- AC-03 Internal spaces/symbols preserved
  - Unit test reverse_text("a b!") == "!b a".
  - Unit test reverse_text("  hi  ") == "  ih  " (demonstrates no trimming on reverse).
- AC-04 Ctrl+C exits quietly
  - Manual verification: run app, press Ctrl+C at prompt; ensure no stack trace.
- AC-05 Unit tests cover core functions
  - tests/test_reverser.py includes parameterized tests for is_blank and reverse_text.
- AC-06 Documentation and dependencies provided
  - README includes run/test commands; requirements.txt includes pytest.

## 4. Wireframes

### State: initial prompt
```
+--------------------------------------+
| Enter text: _                        |
+--------------------------------------+
```

### State: blank input entered
```
+--------------------------------------+
| Error: please enter a word.          |
| Enter text: _                        |
+--------------------------------------+
```

### State: valid input entered (success)
```
+--------------------------------------+
| Reversed: <text>                     |
+--------------------------------------+
```

### State: Ctrl+C
```
+--------------------------------------+
| (program exits immediately; no text) |
+--------------------------------------+
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 -> HLD main flow; LLD tests (AC-01)
- AC-02 -> HLD main flow; LLD validation + exact message
- AC-03 -> Architecture decision (no trim on reverse); LLD edge cases + tests
- AC-04 -> HLD alt flow; LLD edge cases
- AC-05 -> Architecture (pytest) + LLD tests
- AC-06 -> Architecture (README/requirements) + LLD notes

### Assumptions
- A1: Prompt text is not specified; any reasonable prompt is acceptable.
- A2: reverse_text reverses original input (not trimmed); is_blank trims for blank detection.

### Open Questions
- None.
