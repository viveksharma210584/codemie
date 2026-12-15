# Technical Design - EPMCDMETST-79624

## 1. Architecture

### Context
A small Python console application runs on Windows 10/11 (Python 3.12+) and asks the user for a sentence, validates it is not empty/whitespace-only, counts words split by any whitespace, and prints the word count.

No GUI, no database, no packaging/distribution.

### Components
- Console UI (stdin/stdout): `app.py`
- Domain logic utilities: `counter.py`
- Automated tests: `tests/test_counter.py`
- Documentation and dependencies: `README.md`, `requirements.txt`

### Stack
- Language/runtime: Python 3.12+
- UI: Standard console I/O (`input()`, `print()`)
- Test framework: pytest

### Component diagram
```mermaid
graph TD
  U[User] -->|types sentence| APP[app.py\nconsole loop]
  APP -->|validates| BLANK[is_blank(text)\ncounter.py]
  APP -->|counts| COUNT[count_words(text)\ncounter.py]
  APP -->|prints| U

  TEST[pytest\n tests/test_counter.py] --> BLANK
  TEST --> COUNT
```

### Key decisions
- Use `text.split()` for word counting.
  - Reason: Meets requirement to split on any whitespace and to treat multiple spaces as a single separator.
- Keep all user-facing required output strings in `app.py` as constants.
  - Reason: Prevents accidental changes and enables exact string compliance.
- Unit tests cover pure functions only (`count_words`, `is_blank`).
  - Reason: Matches story clarification that tests focus on these behaviors; interactive loop is best validated via manual smoke testing.
- Handle Ctrl+C by catching `KeyboardInterrupt` around the input loop and exiting without printing.
  - Reason: Prevents traceback and meets AC-05.

## 2. High-Level Design

### Main user flow
- Start program (`python app.py`).
- Repeatedly prompt for a sentence.
- If input is empty or whitespace-only: print error message and re-prompt.
- Else: compute word count, print result, exit.
- If user presses Ctrl+C while waiting for input: exit quietly.

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py
  participant C as counter.py

  U->>A: launch python app.py
  loop until valid sentence
    A->>U: prompt for sentence
    U->>A: input text
    alt Ctrl+C
      U-->>A: KeyboardInterrupt
      A-->>U: (no output)
      A-->>U: exit
    else normal input
      A->>C: is_blank(text)
      alt blank
        C-->>A: True
        A-->>U: print "Error: please enter a sentence."
      else non-blank
        C-->>A: False
        A->>C: count_words(text)
        C-->>A: n
        A-->>U: print "Word count: <n>"
        A-->>U: exit
      end
    end
  end
```

Components affected: `app.py`, `counter.py`, `tests/test_counter.py`, `README.md`, `requirements.txt`.

## 3. Low-Level Design

### Files/modules

#### `counter.py`
Purpose: Provide testable, side-effect-free utilities.

Functions:
- `def is_blank(text: str) -> bool:`
  - Returns `True` when `text` is empty or contains only whitespace characters.
  - Implementation detail: `return text.strip() == ""`

- `def count_words(text: str) -> int:`
  - Returns the number of words in `text`.
  - Validation: assumes caller passes non-blank text (enforced by `app.py`).
  - Word parsing rule: split on any whitespace, collapsing consecutive whitespace.
  - Implementation detail: `return len(text.split())`

Edge cases:
- Multiple spaces: `"a   b" -> 2` (via `split()`).
- Tabs/newlines: treated as separators (per assumption A2 in story).
- Punctuation: preserved as part of tokens (e.g., `"Hi, there" -> 2`).

#### `app.py`
Purpose: Interactive console loop.

Constants (exact messages):
- `ERROR_MESSAGE = "Error: please enter a sentence."`
- `RESULT_PREFIX = "Word count: "` (used to construct exact result line)

I/O loop:
- `def main() -> None:`
  - `try:` loop forever:
    - Read input: `text = input("Enter a sentence: ")` (prompt text is not specified by AC; any prompt is acceptable).
    - If `is_blank(text)`:
      - Print exactly: `Error: please enter a sentence.`
      - Continue looping.
    - Else:
      - `n = count_words(text)`
      - Print exactly: `Word count: <n>`
      - `return`
  - `except KeyboardInterrupt:`
    - `return` without printing anything.

Exact user-facing messages (MUST be verbatim):
1) `Error: please enter a sentence.`
2) `Word count: <n>` where `<n>` is the integer result.

Validation rules:
- Reject when:
  - input is `""` (empty line)
  - input contains only whitespace (e.g., `"   "`, `"\t"`)
- Accept otherwise.

Behavior on Ctrl+C:
- Catch `KeyboardInterrupt` during `input()` and exit without printing a traceback or any additional messages.

### Test approach (pytest) per acceptance criterion

- AC-01 (Valid input counts words):
  - Test `count_words("Hi, there") == 2`.
  - Note: Punctuation should remain part of word tokens; splitting behavior yields two tokens.

- AC-02 (Multiple spaces treated as single separator):
  - Test `count_words("a   b") == 2`.

- AC-03 (Whitespace-only rejected):
  - Test `is_blank("   ") is True` and optionally `is_blank("\t\n") is True`.

- AC-04 (Empty rejected):
  - Test `is_blank("") is True`.

- AC-05 (Ctrl+C exits quietly):
  - Manual verification note (since unit tests focus on pure functions per clarification Q-005).
  - Optionally, a future test could monkeypatch `builtins.input` to raise `KeyboardInterrupt` and assert no output; not required by plan.

- AC-06 (Unit tests included and passing):
  - `tests/test_counter.py` covers `is_blank` and `count_words` for:
    - empty
    - whitespace-only
    - multiple spaces
    - typical sentence

- AC-07 (README and requirements present):
  - Manual verification: repository contains `README.md` and `requirements.txt` and instructions allow running app and tests.

## 4. Wireframes

Text-only console states.

### 4.1 Initial prompt
```text
$ python app.py
Enter a sentence: |
```

### 4.2 Error state (blank input)
```text
$ python app.py
Enter a sentence:
Error: please enter a sentence.
Enter a sentence: |
```

### 4.3 Success state (valid input)
```text
$ python app.py
Enter a sentence: Hi, there
Word count: 2
```

### 4.4 Ctrl+C exit (quiet)
```text
$ python app.py
Enter a sentence: ^C
$ |
```

## 5. Traceability (AC -> section)  Assumptions  Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3 (`count_words`, exact output)
- AC-02: Sections 2, 3 (`count_words` uses `split()`)
- AC-03: Sections 2, 3 (`is_blank`, exact error)
- AC-04: Sections 2, 3 (`is_blank`, exact error)
- AC-05: Sections 2, 3 (KeyboardInterrupt handling)
- AC-06: Section 3 (test approach)
- AC-07: Sections 1/2/3 (repo artifacts), README/requirements mentioned

### Assumptions
- Prompt text is not specified by acceptance criteria; any prompt text (or none) is acceptable as long as it does not introduce additional required output lines.
- `count_words` uses Python whitespace splitting (`split()`), so tabs/newlines also separate words.
- Exiting quietly on Ctrl+C means no traceback and no additional printed messages; exit code is unspecified.

### Open Questions
- None. Requirements and clarifications are complete for implementation.
