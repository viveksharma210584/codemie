# Even/Odd console app

A small console program that asks for a whole number and tells you whether it is even or odd.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer

## Install

```
pip install -r requirements.txt
```

## Run

```
python app.py
```

## Test

```
pytest
```

## Behavior

1. The program prints `Enter a whole number:` and waits for input.
2. Leading and trailing whitespace is trimmed.
3. Whole numbers are accepted, including negatives, zero and a leading `+` (`+7` is valid).
4. Empty input, decimals such as `3.5`, and text such as `abc` are rejected. The program prints exactly:

   ```
   Error: please enter a whole number.
   ```

   and prompts again. There is no retry limit.
5. For a valid number the program prints exactly `Even` or `Odd` on its own line and exits with code 0.
6. Ctrl+C exits quietly, with no traceback and no extra output (exit code 130). Closed input (end of file) is handled the same way.

Example:

```
Enter a whole number:
abc
Error: please enter a whole number.
Enter a whole number:
-3
Odd
```

## Layout

- `app.py` - entry point and input loop
- `parity.py` - `parse_int()` and `parity()`
- `tests/` - pytest tests
- `conftest.py` - empty file that puts the repo root on the import path for pytest
