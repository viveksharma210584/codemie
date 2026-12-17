# Uppercase sentence console app

A small console program that reads a sentence and prints it in upper case.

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

1. The program waits for one line of input (no prompt text is printed).
2. Leading and trailing whitespace is trimmed; inner spaces, digits and symbols are kept.
3. If the trimmed input is empty, the program prints exactly:

   ```
   Error: please enter a sentence.
   ```

   and waits for another line. There is no retry limit.
4. For a non-blank sentence the program prints exactly `Upper: <TEXT>` (the trimmed input in upper case) and exits.
5. Ctrl+C exits quietly, with no traceback and no extra output. Closed input (end of file) is handled the same way.

Example:

```
   
Error: please enter a sentence.
hello world
Upper: HELLO WORLD
```

## Layout

- `app.py` - entry point and input loop
- `upper.py` - `is_blank()` and `to_upper()`
- `tests/` - pytest tests
- `conftest.py` - empty file that puts the repo root on the import path for pytest
