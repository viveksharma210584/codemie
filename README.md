# Uppercase sentence console app

A small console program that reads one sentence from the keyboard and prints it in upper case.
It has no GUI, no database and no installer. It runs directly from source.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer (check with `python --version`)
- Network access to PyPI for the first `pip install`

The app itself uses only the Python standard library. `requirements.txt` lists `pytest`, which is needed to run the tests.

## Install

From the repo root:

```
pip install -r requirements.txt
```

Optional: use a virtual environment so nothing is installed globally.

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If you use the virtual environment, run the commands below as `.venv\Scripts\python.exe ...`
instead of `python ...`.

## Run

```
python app.py
```

The app prints no prompt. It waits for one line of input. See `docs/user-guide.md` for details.

## Test

```
pytest
```

Expected result: `18 passed` (11 in `tests/test_app.py`, 7 in `tests/test_upper.py`).
The same tests run in GitHub Actions (`.github/workflows/tests.yml`) on Windows with Python 3.12.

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
- `requirements.txt` - lists `pytest` (the app itself needs no packages)
- `conftest.py` - empty file that puts the repo root on the import path for pytest
- `docs/user-guide.md` - how to use the app, with expected output and error messages
- `docs/release-notes/` - release notes per Jira story
- `docs/deploy/` - local deployment runbook
- `.github/workflows/tests.yml` - CI that runs pytest on push and pull request
