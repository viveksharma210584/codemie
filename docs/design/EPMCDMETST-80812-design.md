# Technical Design - EPMCDMETST-80812

## 1. Architecture

### Context
A small Windows console application that prompts the user for a sentence and prints the number of non-whitespace characters (excluding spaces and tabs). The app repeats prompting until it receives valid input (non-empty after trimming). On Ctrl+C or EOF it exits quietly with status code 0.

### Components
- Console UI (stdin/stdout): prompt, read, print error/result.
- Domain logic: character counting excluding spaces and tabs; validation via trimming.
- Tests: pytest unit tests for counting logic and subprocess/integration tests for interactive behavior.

### Stack
- Language/runtime: Python 3.12+
- UI: Standard console I/O (built-in `input()` / `sys.stdin` / `print()`)
- Test framework: pytest

### Component diagram
```mermaid
flowchart LR
  user([User]) -->|types sentence| console[Console stdin]
  console --> app[apps/char_counter/app.py]
  app -->|prints prompt, errors, result| stdout[Console stdout]

  subgraph app_internals[App internals]
    main[main()] --> validate[validate_input(text)->bool]
    main --> count[count_non_whitespace(text)->int]
  end

  subgraph tests[Pytest]
    unit[Unit tests] --> count
    integ[Subprocess tests] --> app
  end
```

### Key decisions
- Prompt and messages are fixed (verbatim) by acceptance criteria; do not change punctuation/casing/spacing.
- Validation uses trimming: `text.strip()`; if empty then invalid and re-prompt.
- Counting excludes only spaces and tabs (as clarified): remove occurrences of `' '` and `'\t'` anywhere in the input before counting.
- Ctrl+C (KeyboardInterrupt) and EOF must exit with code 0 and no output.

## 2. High-Level Design

### Main user flow
- Start app from repo root: `python apps/char_counter/app.py`
- App prompts with exact prompt.
- User enters input.
  - If EOF or Ctrl+C: app exits immediately (no output), code 0.
  - Else app trims for validation.
    - If empty after trimming: print exact error line and prompt again.
    - Else compute count excluding spaces/tabs, print exact result line, exit 0.

### Sequence diagram
```mermaid
sequenceDiagram
  participant U as User
  participant A as app.py

  A->>U: print("Enter a sentence: ")
  U->>A: provides input line OR EOF OR Ctrl+C

  alt EOF
    A-->>U: (no output)
    A-->>U: exit(0)
  else Ctrl+C
    A-->>U: (no output)
    A-->>U: exit(0)
  else Input received
    A->>A: trimmed = text.strip()
    alt trimmed == ""
      A-->>U: print("Error: please enter a sentence.")
      A->>U: print("Enter a sentence: ")
    else valid
      A->>A: n = count_non_whitespace(text)
      A-->>U: print(f"Characters: {n}")
      A-->>U: exit(0)
    end
  end
```

### Components affected
- New or updated: `apps/char_counter/app.py`
- New tests: `apps/char_counter/tests/...`
- New docs: `apps/char_counter/README.md`

## 3. Low-Level Design

### File layout (all under `apps/char_counter`)
- `apps/char_counter/app.py` (entrypoint)
- `apps/char_counter/README.md`
- `apps/char_counter/tests/test_counting.py` (unit tests)
- `apps/char_counter/tests/test_app_subprocess.py` (integration/subprocess tests)

### app.py API and behavior

#### Constants
- `PROMPT = "Enter a sentence: "`
- `ERROR_EMPTY = "Error: please enter a sentence."`
- `RESULT_PREFIX = "Characters: "`

#### Functions (with signatures)
- `def count_non_whitespace(text: str) -> int:`
  - Returns the number of characters in `text` excluding space and tab characters.
  - Counting rule: exclude `' '` and `'\t'` only.

- `def is_valid_sentence(text: str) -> bool:`
  - Validation rule: `text.strip() != ""`.

- `def main() -> int:`
  - Runs the prompt loop.
  - Returns process exit code (always 0 per requirements).

- `if __name__ == "__main__": raise SystemExit(main())`

#### Input loop pseudocode
- Loop forever:
  - Write prompt and flush (avoid buffering issues for subprocess tests):
    - `print(PROMPT, end="", flush=True)`
  - Read a line:
    - Use `sys.stdin.readline()` to detect EOF reliably:
      - If returns `""`: return 0 (quiet).
    - Strip only trailing newline characters for processing (not trimming for validation):
      - `raw = raw.rstrip("\r\n")`
  - Validate:
    - If `not is_valid_sentence(raw)`: print error line and continue.
  - Compute:
    - `n = count_non_whitespace(raw)`
  - Print success:
    - `print(f"Characters: {n}")`
  - Return 0.
- Surround loop with try/except:
  - `except KeyboardInterrupt: return 0` (no output)

### Validation rules and exact user-facing messages (verbatim)
- Prompt (printed with no newline until user enters input):
  - `Enter a sentence: `
- Error (printed with newline):
  - `Error: please enter a sentence.`
- Success (printed with newline):
  - `Characters: <n>`

### Edge cases
- Input is empty string (user presses Enter): invalid -> print error -> re-prompt.
- Input is whitespace-only after trimming, e.g., "   ", "\t\t": invalid -> print error -> re-prompt.
- Input includes internal spaces/tabs: these are not counted.
  - Example: "a b\tc" -> count = 3.
- Leading/trailing whitespace is permitted for a valid sentence if there is at least one non-whitespace character after trimming.
  - Example: "   hello  " is valid; count excludes spaces/tabs.
- EOF (Ctrl+Z then Enter on Windows; closed stdin in tests): immediate quiet exit 0.
- Ctrl+C: immediate quiet exit 0.

### Test approach (mapped to acceptance criteria)

#### AC-01 (Prompt text)
- Subprocess test runs `python apps/char_counter/app.py` with stdin providing a valid line.
- Assert stdout begins with exactly `Enter a sentence: `.

#### AC-02 (Reject empty/whitespace-only input)
- Subprocess test provides two lines: first invalid (e.g., whitespace-only), second valid.
- Assert output contains:
  - Prompt, then error line, then prompt again.
  - Error text must match exactly `Error: please enter a sentence.`.

#### AC-03 (Counting excludes whitespace)
- Unit tests for `count_non_whitespace` with representative strings containing spaces and tabs.
- Integration test for an input containing both spaces and tabs.

#### AC-04 (Exit after successful count)
- Subprocess test provides one valid line; assert process exits with code 0.
- Assert output includes exactly one result line `Characters: <n>` and no further prompts after it.

#### AC-05 (Ctrl+C and EOF behavior)
- EOF: subprocess test starts process with stdin closed (or `input=b""` and close) and asserts:
  - exit code 0
  - stdout/stderr empty (quiet exit)
- Ctrl+C: prefer unit-level simulation:
  - call `main()` with a mocked stdin reader that raises `KeyboardInterrupt` and assert return code 0 and no prints captured.
  - If a subprocess SIGINT test is included, guard it for platform reliability (Windows differences), but runtime behavior is still implemented.

#### AC-06 (Tests and README present)
- Repository asserts via file existence in code review; tests cover scenarios above.

## 4. Wireframes

### Initial prompt
```
Enter a sentence: _
```

### Error then re-prompt (after empty/whitespace-only input)
```
Enter a sentence: 
Error: please enter a sentence.
Enter a sentence: _
```

### Successful result
```
Enter a sentence: Hello world
Characters: 10
```

### EOF / Ctrl+C
```
Enter a sentence: _
[process exits with no further output]
```

## 5. Traceability (AC -> section) · Assumptions · Open Questions

### Traceability
- AC-01: Sections 2 (flow), 3 (messages, tests)
- AC-02: Sections 2 (flow), 3 (validation, messages, tests), 4 (wireframe)
- AC-03: Sections 1 (decisions), 2 (flow), 3 (counting rules, edge cases, tests)
- AC-04: Sections 2 (flow), 3 (main() behavior, tests)
- AC-05: Sections 2 (flow), 3 (exception/EOF handling, tests), 4 (wireframe)
- AC-06: Sections 3 (file layout, tests), README (implementation artifact)

### Assumptions
- None.

### Open Questions
- None.
