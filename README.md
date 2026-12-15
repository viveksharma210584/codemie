# Text reverser console app

A small console program that asks for text and prints it reversed, character by character.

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

1. The program prompts with `Enter text: ` and waits for input.
2. Input that is empty or only whitespace is rejected. The program prints exactly:

   ```
   Error: please enter a word.
   ```

   and prompts again. There is no retry limit.
3. Any other input is reversed character by character and printed as `Reversed: <text>`, then the program exits with code 0. Spaces and symbols inside the text are kept and reversed with everything else.
4. Whitespace is trimmed only to decide whether input is blank. The reversal uses the original input, so `  hi  ` becomes `  ih  `.
5. Ctrl+C at the prompt exits quietly, with no traceback and no extra output (exit code 130). Closed input (end of file) is handled the same way.

Example:

```
Enter text: 
Error: please enter a word.
Enter text: a b!
Reversed: !b a
```

## Manual smoke check (Windows terminal)

1. Run `python app.py`, press Enter on an empty line: the error appears and the prompt returns.
2. Type `hello`: `Reversed: olleh` is printed and the program exits.
3. Run `python app.py` again and press Ctrl+C at the prompt: no traceback is shown.

## Layout

- `app.py` - entry point and input loop
- `reverser.py` - `is_blank()` and `reverse_text()`
- `tests/` - pytest tests
- `conftest.py` - empty file that puts the repo root on the import path for pytest
