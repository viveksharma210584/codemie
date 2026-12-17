# EPMCDMETST-80546 - Local deployment runbook

Uppercase sentence console app. It reads one line and prints `Upper: <TEXT>`.
All commands run from the repo root in PowerShell. `Activate.ps1` is never used,
so the execution policy does not matter.

## Prerequisites

| Item | Version |
|------|---------|
| OS | Windows 10 or 11 |
| Python | 3.12 or newer (checked with 3.13.14) |
| Git | any recent version, on `PATH` |
| Network | access to PyPI for the first `pip install` |

Check Python: `python --version`

Dependencies come from `requirements.txt`. Today that is `pytest` only. The app itself uses the standard library.

## Install

```powershell
git checkout feature/EPMCDMETST-80546
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Running `python -m venv .venv` on an existing `.venv` is safe.

## Test

```powershell
.venv\Scripts\python.exe -m pytest
```

Expected: `18 passed` (11 in `tests/test_app.py`, 7 in `tests/test_upper.py`), exit code 0.
Do not start the app if any test fails.

## Start the app

```powershell
.venv\Scripts\python.exe app.py
```

The app prints no prompt. It waits for one line of input.

## Build / package

Not required. The story delivers a console script run directly from source.
There is no installer, `.exe` or wheel, so there is nothing to put in `build/` or `dist/`.

## Smoke-test checklist

The story's acceptance criteria are taken from the README "Behavior" section.
Check them against the Jira story before sign-off.
Run `.venv\Scripts\python.exe app.py` for each step.

| # | Acceptance criterion | Steps | Expected result | Automated test |
|---|----------------------|-------|-----------------|----------------|
| AC1 | The app waits for one line of input and prints no prompt | Start the app | Cursor waits on an empty line, nothing printed | `test_script_closed_stdin_has_no_traceback` |
| AC2 | A non-blank sentence prints `Upper: <TEXT>` and the app exits | Type `hello world`, Enter | `Upper: HELLO WORLD`, app exits, prompt returns | `test_success_prints_upper_line_and_exits`, `test_to_upper_basic` |
| AC3 | Leading and trailing whitespace is trimmed | Type `   hello world   `, Enter | `Upper: HELLO WORLD` with no extra spaces | `test_input_is_trimmed`, `test_to_upper_trimming` |
| AC4 | Inner spaces, digits and symbols are kept | Type `a 1! b`, Enter | `Upper: A 1! B` | `test_digits_symbols_and_inner_spaces_are_kept`, `test_to_upper_preserves_digits_symbols_and_inner_spaces` |
| AC5 | Blank input prints the exact error and waits again | Press Enter on an empty line, then type spaces and Enter | `Error: please enter a sentence.` each time, app keeps waiting | `test_blank_input_prints_error_then_reprompts`, `test_is_blank_*` |
| AC6 | There is no retry limit | Press Enter on an empty line 10 or more times, then type `done` | Error each time, then `Upper: DONE` | `test_no_retry_limit` |
| AC7 | Ctrl+C exits quietly, with no traceback or extra output | Start the app, press Ctrl+C | App exits, no traceback, no output | `test_ctrl_c_exits_quietly`, `test_ctrl_c_after_error_prints_nothing_more` |
| AC8 | Closed input (EOF) is handled like Ctrl+C | Start the app, press Ctrl+Z then Enter | App exits quietly, no traceback | `test_script_closed_stdin_has_no_traceback` |
| AC9 | End-to-end script run | Run `"   `nhello world`n" \| .venv\Scripts\python.exe app.py` | Two lines: the error, then `Upper: HELLO WORLD`. Exit code 0 | `test_script_end_to_end` |

Example session for AC2 and AC5:

```
   
Error: please enter a sentence.
hello world
Upper: HELLO WORLD
```

## Rollback

Run from the repo root.

```powershell
Remove-Item -Recurse -Force .venv
Remove-Item -Recurse -Force build, dist -ErrorAction SilentlyContinue
git checkout main
```

`build/` and `dist/` are not produced by this story, so the second command usually does nothing.
Uncommitted changes can block `git checkout main`. Run `git status` first and commit or stash them.
Never commit `.venv`, `__pycache__`, `build/`, `dist/` or secrets.

## Verification log

Run on 2026-12-17, Windows 11, Python 3.13.14:

- `python -m venv .venv` exit 0
- `pip install -r requirements.txt` exit 0 (pytest 9.2.0)
- `python -m pytest` 18 passed, exit 0
- Piped smoke run printed `Error: please enter a sentence.` then `Upper: HELLO WORLD 1!`, exit 0
- Run with empty stdin exited 0 with no output
