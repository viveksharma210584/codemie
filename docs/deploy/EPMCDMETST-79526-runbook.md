# Local deployment runbook - EPMCDMETST-79526 (Even/Odd console app)

Branch: `feature/EPMCDMETST-79526`

The app is a console program started with `python app.py`. There is no database, GUI or packaging in this story, so "deployment" means creating a local virtual environment, running the tests and starting the app.

## Prerequisites

| Item | Requirement | Verified with |
|------|-------------|---------------|
| OS | Windows 10 or 11 | Windows 11 Enterprise 10.0.26200 |
| Python | 3.12 or newer, on `PATH` as `python` | Python 3.13.14 |
| Git | Any recent version, to check out the branch | - |
| Dependencies | `pytest` only (from `requirements.txt`) | pytest 9.2.0 |
| Network | Access to PyPI for the `pip install` step | - |

Check the Python version first:

```powershell
python --version
```

## Install, test, run

Run every command from the repo root. Nothing here calls `Activate.ps1`, so no execution-policy change is needed. The venv's `python.exe` is called directly.

```powershell
git checkout feature/EPMCDMETST-79526

python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest

.venv\Scripts\python.exe app.py
```

Expected results:

- `pip install` ends with `Successfully installed ... pytest-...`. A "new release of pip" notice is harmless.
- `pytest` ends with `91 passed`. Re-run the count after future test changes; the number will move.
- `app.py` prints `Enter a whole number:` and waits for input.

## Build / package

Not required. Packaging is explicitly out of scope for this story (see `docs/dev-brief/EPMCDMETST-79526.md`). `build/` and `dist/` are not produced.

## Smoke-test checklist

Start the app with `.venv\Scripts\python.exe app.py` for each manual step. After a valid number the app exits by itself, so start it again for the next row. To read the exit code in PowerShell, run `$LASTEXITCODE` straight after the app exits.

| # | Acceptance criterion | Manual check | Expected | Automated test |
|---|----------------------|--------------|----------|----------------|
| 1 | Input `2` prints `Even` and exits | Type `2`, Enter | `Even` on its own line, exit code 0 | `test_two_prints_even_and_exits_zero`, `test_script_two_prints_even_exit_zero` |
| 2 | Input `-3` prints `Odd` and exits | Type `-3`, Enter | `Odd` on its own line, exit code 0 | `test_negative_three_prints_odd`, `test_script_negative_three_prints_odd_exit_zero` |
| 3 | Input `   0  ` is trimmed and prints `Even` | Type three spaces, `0`, two spaces, Enter | `Even`, exit code 0 | `test_padded_zero_is_trimmed_and_even`, `test_script_padded_zero_prints_even_exit_zero`, `test_parse_int_trims_whitespace` |
| 4 | Empty input prints the exact error and prompts again | Press Enter with no text | `Error: please enter a whole number.` then `Enter a whole number:` again | `test_empty_input_prints_error_then_reprompts`, `test_parse_int_rejects_empty`, `test_whitespace_only_input_prints_error_then_reprompts` |
| 5 | `3.5` and `abc` print the exact error and prompt again | Type `3.5`, Enter; then `abc`, Enter; then `4` | Error line after each bad input, prompt shown again, then `Even` | `test_invalid_input_prints_error_then_reprompts`, `test_abc_then_two_prints_one_error_then_even`, `test_parse_int_rejects_decimal`, `test_parse_int_rejects_letters` |
| 6 | Ctrl+C exits without a traceback | At the prompt press Ctrl+C | No traceback and no extra output; `$LASTEXITCODE` is 130 | `test_ctrl_c_exits_quietly`, `test_ctrl_c_after_error_exits_quietly`, `test_ctrl_c_real_process_has_no_traceback_and_no_output_after_prompt` |
| 7 | Repo contains the required files | `dir app.py, parity.py, requirements.txt, README.md, tests\test_parity.py` | All five files listed | `test_repo_contains_required_file` |
| 8 | `pytest` passes and covers `parse_int()` and `parity()` | `.venv\Scripts\python.exe -m pytest` | All tests pass; `tests\test_parity.py` is collected | `tests/test_parity.py` (all), `test_repo_requirements_include_pytest` |

Extra behaviors worth a quick manual look (also covered by tests):

- `+7` is accepted and prints `Odd` (`test_plus_sign_input_is_valid_and_odd`).
- Closed input is handled like Ctrl+C: no traceback, exit code 130. Try `"" | .venv\Scripts\python.exe app.py` (`test_script_closed_stdin_has_no_traceback`).
- No retry limit: keep entering `abc`; the error and prompt repeat (`test_no_retry_limit`).

Piped-input shortcut for a fast check (verified on this branch):

```powershell
"abc`n-3" | .venv\Scripts\python.exe app.py
```

Expected output: `Enter a whole number:`, `Error: please enter a whole number.`, `Enter a whole number:`, `Odd`, exit code 0.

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
- `ModuleNotFoundError: parity` when running pytest: run from the repo root. `pytest.ini` and `conftest.py` put the root on the import path.
