# Technical Design - EPMCDMETST-80783

## 1. Architecture

### Context
A small interactive console app that reads a sentence from stdin, reverses the word order, and prints the normalized reversed sentence. The app must retry on empty/whitespace-only input and must exit quietly on EOF or Ctrl+C.

### Components
- Console UI (stdin/stdout) loop
- Pure transformation logic: sentence -> reversed sentence
- Tests (pytest)
- README (usage)

### Stack
- Language/runtime: Python 3.12+
- UI: Python console I/O (`input`, `print`)
- Test framework: pytest

### Component diagram
```mermaid
flowchart TD
  User[User at console]
  App[apps/word_reverser/app.py\nmain loop]
  Logic[reverse_words(text)\npure function]
  StdIO[(stdin/stdout)]
  Tests[pytest\napps/word_reverser/tests]

  User -->|types sentence| StdIO
  StdIO -->|input()| App
  App -->|calls| Logic
  Logic -->|returns reversed text| App
  App -->|print()| StdIO
  Tests -->|imports & tests| Logic
  Tests -->|simulates input()/captures output| App
```

### Key decisions
- Use `str.split()` to split on any whitespace and normalize multiple spaces/tabs/newlines into single spaces when joined.
  - Reason: Matches requirement "split on any whitespace" and "joined with single spaces".
- Keep logic in a pure function and keep I/O in `main()`.
  - Reason: Makes behavior deterministic and easy to test.
- Catch `EOFError` and `KeyboardInterrupt` and exit with status code 0 and no extra output.
  - Reason: Required quiet termination behavior.

## 2. High-Level Design

### Main user flow
- Program starts.
- Repeatedly prompt user for a sentence.
- If the trimmed input is empty, print the error message and prompt again.
- Otherwise reverse words, print the result, and exit 0.
- If EOF or Ctrl+C happens during prompting, exit 0 with no additional output.

### Sequence diagram
```mermaid
sequenceDiagram
  actor User
  participant App as app.py (main loop)
  participant Logic as reverse_words()

  loop until valid input or termination
    App->>User: prompt "Enter a sentence: "
    alt EOF
      User-->>App: EOF
      App-->>User: (no output)
      App-->>User: exit(0)
    else Ctrl+C
      User-->>App: KeyboardInterrupt
      App-->>User: (no output)
      App-->>User: exit(0)
    else Input received
      User-->>App: text
      App->>App: trim
      alt empty after trim
        App-->>User: print "Error: please enter a sentence."
      else non-empty
        App->>Logic: reverse_words(text)
        Logic-->>App: reversed_text
        App-->>User: print "Reversed: <reversed_text>"
        App-->>User: exit(0)
      end
    end
  end
```

### Components affected
- New folder and files under `apps/word_reverser/` only (per constraint):
  - `apps/word_reverser/app.py`
  - `apps/word_reverser/tests/test_app.py` (and/or more tests)
  - `apps/word_reverser/README.md`

## 3. Low-Level Design

### Files / modules

#### `apps/word_reverser/app.py`

Responsibilities:
- Prompt loop, validation, error handling for EOF/Ctrl+C.
- Print exact messages.
- Provide a pure function for word reversal.

Proposed structure (signatures are normative for tests/imports; internal details may vary):

- Constants:
  - `PROMPT: str = "Enter a sentence: "`
  - `ERROR_EMPTY: str = "Error: please enter a sentence."`
  - `OUTPUT_PREFIX: str = "Reversed: "`

- Functions:
  - `def reverse_words(sentence: str) -> str:`
    - Input: raw user-provided string.
    - Behavior:
      - `trimmed = sentence.strip()`
      - `words = trimmed.split()`  # split on any whitespace
      - `reversed_words = list(reversed(words))`
      - return `" ".join(reversed_words)`
    - Note: Caller ensures non-empty after trimming; function may still handle empty defensively by returning empty string.

  - `def is_invalid_sentence(sentence: str) -> bool:`
    - Returns True iff `sentence.strip()` is empty.

  - `def main() -> int:`
    - Loop:
      - Try to read `input(PROMPT)`.
      - If `EOFError` or `KeyboardInterrupt`: return 0.
      - If invalid:
        - `print(ERROR_EMPTY)`
        - continue loop
      - Else:
        - `reversed_text = reverse_words(sentence)`
        - `print(f"{OUTPUT_PREFIX}{reversed_text}")`
        - return 0

  - `if __name__ == "__main__": raise SystemExit(main())`

### Validation rules (with exact user-facing messages)

1. Prompt shown on every attempt:
- Exact prompt: `Enter a sentence: `

2. Invalid input:
- Condition: `sentence.strip()` is empty (covers empty string, spaces, tabs, newlines).
- Action: print exact error and re-prompt.
- Exact message: `Error: please enter a sentence.`

3. Valid input:
- Condition: `sentence.strip()` is not empty.
- Transformation:
  - Split into words using `split()` (any whitespace).
  - Reverse word order.
  - Join with single spaces.
  - Leading/trailing whitespace removed by `.strip()`.
- Action: print output and exit.
- Exact message format: `Reversed: <text>`
  - Example: `Reversed: world big hello`

4. Termination on EOF / Ctrl+C:
- Condition: `input()` raises `EOFError` or `KeyboardInterrupt`.
- Action: exit quietly.
- Exact message: none (no output).
- Exit code: 0.

### Edge cases
- Multiple spaces/tabs between words: must normalize to one space in output.
- Leading/trailing whitespace: trimmed before splitting.
- Single word input: output equals that word.
- Very long input: handled in-memory; no special treatment required.
- EOF/Ctrl+C after one or more invalid attempts: still must exit quietly (do not print error on termination event).

### Test approach (mapped to acceptance criteria)

Tests are located inside `apps/word_reverser/` (e.g., `apps/word_reverser/tests/test_app.py`).

- AC-01 Prompt is exactly `Enter a sentence: `
  - Monkeypatch `builtins.input` to assert the prompt argument equals the constant.

- AC-02 Reverse words and whitespace normalization
  - Unit test `reverse_words("hello  big\tworld") == "world big hello"`.
  - CLI-level test: simulate input returning the string, capture stdout, and verify exact output line `Reversed: world big hello`.

- AC-03 Trimming outer whitespace
  - Unit test `reverse_words("  one two  ") == "two one"`.

- AC-04 Retry on empty/whitespace-only
  - Simulate sequential inputs: first `"   "`, then `"one two"`.
  - Capture stdout and assert error printed exactly once and then the reversed output.
  - Ensure input was called twice with the exact prompt.

- AC-05 EOF exits quietly with code 0
  - Monkeypatch `builtins.input` to raise `EOFError`.
  - Call `main()`; assert return code 0; capture stdout is empty.

- AC-06 Ctrl+C exits quietly with code 0
  - Monkeypatch `builtins.input` to raise `KeyboardInterrupt`.
  - Call `main()`; assert return code 0; capture stdout is empty.

- AC-07 pytest coverage exists
  - Ensure tests cover `reverse_words` and `main()` behaviors above.

- AC-08 README content
  - Lightweight test optional (not required by Jira). Prefer manual verification in review; keep tests focused on runtime behavior.

## 4. Wireframes

### State: Prompt
```text
Enter a sentence: _
```

### State: Error then re-prompt
```text
Enter a sentence:    
Error: please enter a sentence.
Enter a sentence: _
```

### State: Success and exit
```text
Enter a sentence: hello  big	world
Reversed: world big hello
```

### State: EOF (quiet exit)
```text
Enter a sentence: ^D
# program exits, no additional output
```

### State: Ctrl+C (quiet exit)
```text
Enter a sentence: ^C
# program exits, no additional output
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01 -> HLD: Main user flow; LLD: constants + input prompt tests
- AC-02 -> Architecture decision on split/join; LLD: `reverse_words`; tests
- AC-03 -> LLD: trimming in `reverse_words`; tests
- AC-04 -> HLD loop + LLD validation rule; tests
- AC-05 -> HLD termination path; LLD exception handling; tests
- AC-06 -> HLD termination path; LLD exception handling; tests
- AC-07 -> LLD test approach and location
- AC-08 -> Architecture/Components + repo layout; README file under app folder

### Assumptions
- A1: No CLI arguments; interaction strictly via prompt and stdin.
- A2: Exit code 0 is acceptable for both successful processing and quiet termination.

### Open Questions
- None (requirements specify exact prompt/output/behavior).
