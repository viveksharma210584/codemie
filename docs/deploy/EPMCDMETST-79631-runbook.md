# Local deployment runbook - EPMCDMETST-79631 (Text reverser console app)

Branch: `feature/EPMCDMETST-79631`

The app is a console program started with `python app.py`. It asks for text and prints it reversed. There is no database, GUI or packaging in this story, so "deployment" means creating a local virtual environment, running the tests and starting the app.

## Prerequisites

| Item | Requirement | Verified with |
|------|-------------|---------------|
| OS | Windows 10 or 11 | Windows 11 Enterprise 10.0.26200 |
| Python | 3.12 or newer, on `PATH` as `python` (CI uses 3.12) | Python 3.13.14 |
| Git | Any recent version, to check out the branch | - |
| Dependencies | `pytest>=8.0` only (from `requirements.txt`) | pytest 9.2.0 |
| Network | Access to PyPI for the `pip install` step | - |

Check the Python version first:

```powershell
python --version
```

## Install, test, run

Run every command from the repo root. Nothing here calls `Activate.ps1`, so no execution-policy change is needed. The venv's `python.exe` is called directly.

```powershell
git checkout feature/EPMCDMETST-79631

python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest

.venv\Scripts\python.exe app.py
```

Expected results:

- `pip install` ends with `Successfully installed ... pytest-...`. If `.venv` already exists, pip prints `Requirement already satisfied` lines instead. A "new release of pip" notice is harmless.
- `pytest` ends with `92 passed`. The count includes `tests/test_parity.py`, which is left over from the previous story. Re-check the number after future test changes.
- `app.py` prints `Enter text: ` and waits for input.

CI runs `python -m pytest -v -m "not ui"` on Windows with Python 3.12 (`.github/workflows/tests.yml`). No tests carry the `ui` marker today, so the local run and the CI run cover the same tests.

## Build / package

Not required. This story ships a plain Python script. `build/` and `dist/` are not produced.

## Smoke-test checklist

The Jira acceptance criteria are not stored in the repo. The criteria below are taken from the "Behavior" section of `README.md` and from what the tests assert. Compare them with the Jira story before sign-off.

Start the app with `.venv\Scripts\python.exe app.py` for each manual step. After valid text the app exits by itself, so start it again for the next row. To read the exit code in PowerShell, run `$LASTEXITCODE` straight after the app exits.

| # | Acceptance criterion | Manual check | Expected | Automated test |
|---|----------------------|--------------|----------|----------------|
| 1 | The app prompts with `Enter text: ` and waits for input | Start the app | `Enter text: ` is shown and the cursor waits | No test asserts the prompt text; `test_valid_input_prints_reversed_and_exits_zero` checks that exactly one prompt is issued |
| 2 | Valid text is reversed, printed as `Reversed: <text>`, and the app exits with code 0 | Type `hello`, Enter | `Reversed: olleh`, exit code 0 | `test_valid_input_prints_reversed_and_exits_zero`, `test_script_valid_input_exits_zero`, `test_reverse_text` |
| 3 | Spaces and symbols inside the text are kept and reversed | Type `a b!`, Enter | `Reversed: !b a`, exit code 0 | `test_valid_input_keeps_internal_spaces_and_symbols`, `test_reverse_text` |
| 4 | Empty or whitespace-only input prints exactly `Error: please enter a word.` and prompts again | Press Enter on an empty line; then type three spaces, Enter | Error line after each, `Enter text: ` shown again | `test_blank_input_prints_exact_error_then_reprompts`, `test_script_blank_then_valid`, `test_is_blank_true_for_empty_and_whitespace`, `test_is_blank_true_for_none` |
| 5 | There is no retry limit | Press Enter on an empty line several times, then type `ok` | Error and prompt repeat every time; finally `Reversed: ko` | `test_retries_without_limit` (50 blank lines) |
| 6 | Whitespace is trimmed only to decide if input is blank; the reversal uses the original input | Type two spaces, `hi`, two spaces, Enter | `Reversed:   ih  ` (two spaces on each side of `ih`), exit code 0 | `test_reversal_uses_original_untrimmed_input`, `test_reverse_text_does_not_trim`, `test_is_blank_false_for_non_blank` |
| 7 | Ctrl+C at the prompt exits quietly: no traceback, no extra output, exit code 130 | At the prompt press Ctrl+C | No traceback and no extra output; `$LASTEXITCODE` is 130 | `test_ctrl_c_exits_quietly`, `test_ctrl_c_after_error_exits_quietly` (a real Ctrl+C is not automated; this row is manual) |
| 8 | Closed input (end of file) is handled like Ctrl+C | `"" \| .venv\Scripts\python.exe app.py` (see note below) | No traceback, exit code 130 | `test_end_of_input_exits_quietly`, `test_script_closed_input_has_no_traceback` |
| 9 | Repo contains the required files | `dir app.py, reverser.py, requirements.txt, README.md, tests\test_reverser.py` | All five files listed | `test_repo_contains_required_file` |
| 10 | `requirements.txt` lists pytest and the README documents the install, run and test commands | Open `requirements.txt` and `README.md` | `pytest` is listed; the three commands appear in the README | `test_requirements_include_pytest`, `test_readme_documents_command` |
| 11 | `pytest` passes and covers `is_blank()` and `reverse_text()` | `.venv\Scripts\python.exe -m pytest` | All tests pass; `tests\test_reverser.py` is collected | `tests/test_reverser.py` (all) |

Note on row 8: in PowerShell, `""` piped to a program sends one empty line, not an empty stream. The app prints the prompt, the error line, the prompt again, then hits end of file and exits with 130. That is the expected output.

Piped-input shortcut for a fast check (verified on this branch):

```powershell
"`n   `nhello" | .venv\Scripts\python.exe app.py
```

Expected output: two `Enter text: Error: please enter a word.` lines, then `Enter text: Reversed: olleh`, exit code 0. The prompt and the answer share a line because piped input is not echoed.

## Rollback

Commit or stash any work you want to keep before switching branches.

```powershell
Remove-Item -Recurse -Force .venv
Remove-Item -Recurse -Force build, dist -ErrorAction SilentlyContinue
git checkout main
```

`build/` and `dist/` are not created by this story, so the second line normally does nothing. Nothing outside the repo folder is changed by the install, so there is no other cleanup.

## Troubleshooting

- `python` is not recognized: install Python 3.12+ and tick "Add python.exe to PATH", or use `py -3.12 -m venv .venv`.
- `pip install` fails on a corporate network: set the proxy or the internal index with `--index-url`, then re-run the same command.
- `ModuleNotFoundError: reverser` when running pytest: run from the repo root. `pytest.ini` and `conftest.py` put the root on the import path.
