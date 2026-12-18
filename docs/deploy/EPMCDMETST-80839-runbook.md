# Local Deployment Runbook - EPMCDMETST-80839

## 1. Prerequisites (OS, Python version, tools)

- OS: Windows 10/11
- Python: 3.12+ (python available on PATH)
- Tools: Git, and optional curl/PowerShell for HTTP smoke checks
- Repo: cloned locally; run all commands from the repository root folder

## 2. Deploy (numbered commands)

1. Create and use a virtual environment:

   python -m venv .venv

2. Install dependencies:

   .venv\Scripts\python.exe -m pip install -r requirements.txt

3. Run automated tests:

   .venv\Scripts\python.exe -m pytest

4. Start the app (console):

   .venv\Scripts\python.exe apps\title_case\app.py

## 3. Smoke Test (| AC | Input | Expected |)

| AC | Input | Expected |
|---|---|---|
| AC-01 Prompt text is exact | Run: .venv\Scripts\python.exe apps\title_case\app.py | First line shown is exactly: `Enter a sentence: ` (note the trailing space). |
| AC-02 Empty input prints error and asks again | At the prompt, press Enter on an empty line | Program prints exactly: `Error: please enter a sentence.` then shows the prompt `Enter a sentence: ` again. |
| AC-02 Whitespace-only input is treated as empty | At the prompt, enter: `   ` then press Enter | Same as above: prints `Error: please enter a sentence.` and re-prompts. |
| AC-03 Title-case conversion and output format | At the prompt, enter: `hello world` | Program prints exactly: `Title: Hello World` and then exits (returns to the shell). |
| AC-03 Punctuation/numbers preserved while title-casing | At the prompt, enter: `version 2.0 is here!` | Program prints: `Title: Version 2.0 Is Here!` (title-cased words, punctuation/numbers preserved) and exits. |
| AC-04 Entry point location | Run: .venv\Scripts\python.exe apps\title_case\app.py | App runs without import errors and accepts input from the console. |
| AC-05 Tests runnable | Run: .venv\Scripts\python.exe -m pytest | All tests pass with exit code 0. |
| AC-06 Folder README present | Open: apps\title_case\README.md | Contains run command `python apps/title_case/app.py` and test command using pytest. |

## 4. Rollback

Local rollback (no shared environment):

1. Stop the running app (Ctrl+C if needed).
2. Remove the virtual environment:

   rmdir /s /q .venv

3. Discard local code changes:

   git restore .

4. Return to the previous revision/branch if needed:

   git switch -

## 5. Troubleshooting (top 3 likely issues)

1. Error: ".venv\Scripts\python.exe: No such file or directory"
   - Cause: venv not created.
   - Fix: run `python -m venv .venv` again, then re-run install.

2. pytest not found / import errors during tests
   - Cause: dependencies not installed into the venv.
   - Fix: run `.venv\Scripts\python.exe -m pip install -r requirements.txt`.

3. App cannot start (file not found) at apps\title_case\app.py
   - Cause: feature code not present on your local checkout.
   - Fix: ensure you are on branch `feature/EPMCDMETST-80839` and `git pull` before running.
