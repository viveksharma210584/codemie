# Text reverser console app

A small console program that asks for text and prints it reversed, character by character. It runs in a terminal, reads one line, prints the result and exits.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer, available on `PATH` as `python`
- Access to PyPI to install the test dependency (`pytest`)

## Install

```
pip install -r requirements.txt
```

`requirements.txt` lists one package, `pytest>=8.0`. The app itself uses only the Python standard library.

An optional virtual environment, as used in the deployment runbook:

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run

```
python app.py
```

## Test

```
pytest
```

Run it from the repo root. `pytest.ini` sets `tests` as the test folder and puts the repo root on the import path. The suite currently has 92 tests and runs in about one second.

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

See [docs/user-guide.md](docs/user-guide.md) for more examples and the exit codes.

## Manual smoke check (Windows terminal)

1. Run `python app.py`, press Enter on an empty line: the error appears and the prompt returns.
2. Type `hello`: `Reversed: olleh` is printed and the program exits.
3. Run `python app.py` again and press Ctrl+C at the prompt: no traceback is shown.

## Continuous integration

`.github/workflows/tests.yml` runs `python -m pytest -v -m "not ui"` on Windows with Python 3.12 for every push to a branch other than `main` and for every pull request.

## Layout

- `app.py` - entry point and input loop
- `reverser.py` - `is_blank()` and `reverse_text()`
- `parity.py` - `parse_int()` and `parity()` from an earlier story; `app.py` does not use them, but `tests/test_parity.py` still tests them
- `tests/` - pytest tests
- `conftest.py` - empty file that puts the repo root on the import path for pytest
- `pytest.ini` - pytest settings (test folder, import path, `ui` marker)
- `docs/user-guide.md` - how to use the app
- `docs/release-notes/` - release notes per Jira story
- `docs/deploy/EPMCDMETST-79631-runbook.md` - local deployment runbook
