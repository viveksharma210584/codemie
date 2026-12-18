# Local Deployment Runbook - EPMCDMETST-80901

## 1. Prerequisites (OS, Python version, tools)

- OS: Windows 10/11
- Python: 3.12+ (verify with: python --version)
- Git (to get the repo) and access to this repository
- No packaging required

## 2. Deploy (numbered commands)

Run all commands from the repository root folder.

1. Create a virtual environment:

   python -m venv .venv

2. Install dependencies:

   .venv\Scripts\python.exe -m pip install -r requirements.txt

3. Run automated tests (repo-wide):

   .venv\Scripts\python.exe -m pytest

   Optional (only max_finder tests):

   .venv\Scripts\python.exe -m pytest apps\max_finder

4. Start the app (interactive):

   .venv\Scripts\python.exe apps\max_finder\app.py

## 3. Smoke Test (| AC | Input | Expected |)

Perform these manually in the console after starting the app with:

.venv\Scripts\python.exe apps\max_finder\app.py

| AC | Input | Expected |
| --- | --- | --- |
| AC-01 Prompt is exactly `Enter numbers: ` | Observe the program prompt immediately after start. | Prompt shown is exactly `Enter numbers: ` (including the trailing space). |
| AC-02 Comma-separated whole numbers; trim whitespace; prints largest | At prompt, enter: `3, 8 ,1` then press Enter. | Output is exactly `Max: 8` then the program exits (process returns to shell). |
| AC-03 Single number is valid | Start the app again. Enter: `42` | Output is exactly `Max: 42` then exit. |
| AC-04 Negative numbers and zero are allowed | Start the app again. Enter: `-5, 0, -2` | Output is exactly `Max: 0` then exit. |
| AC-05 Invalid input prints exact error and reprompts (no exit) | Start the app. Enter: (a) empty line, (b) `3,,5`, (c) `1.2,3`, (d) `a,2` (try any order). After each invalid entry, provide a valid entry like `1,2`. | For each invalid entry, output is exactly `Error: please enter whole numbers separated by commas.` and the app shows the prompt `Enter numbers: ` again. After the final valid entry, it prints `Max: 2` and exits. |
| AC-06 Ctrl+C / EOF exits quietly with code 0 | Start the app. At the prompt, press Ctrl+C. Separately, start again and send EOF (Ctrl+Z then Enter on Windows). | No output is printed; the process exits back to the shell. (Exit code should be 0.) |
| AC-07 All artifacts live inside apps/max_finder | In the repo, verify these paths exist: `apps\max_finder\app.py`, `apps\max_finder\README.md`, `apps\max_finder\tests\` | Files are present only under `apps\max_finder` for this app.

## 4. Rollback

Rollback is a local operation.

Option A (discard local changes and return to a known branch):

1. Switch back to the previous branch:

   git switch -

2. Remove the virtual environment folder if desired:

   rmdir /s /q .venv

Option B (remove only this runbook commit):

1. Find the commit:

   git log --oneline

2. Revert it:

   git revert <commit_sha>

## 5. Troubleshooting (top 3 likely issues)

1. Error: ".venv\Scripts\python.exe: No such file or directory"
   - Cause: venv was not created or you are not in the repo root.
   - Fix: run `python -m venv .venv` from the repo root.

2. Tests fail due to missing dependencies
   - Cause: requirements not installed into the venv.
   - Fix: run `.venv\Scripts\python.exe -m pip install -r requirements.txt`.

3. The app does not exit on invalid input
   - Expected: it should reprompt after printing the exact error message.
   - Fix: ensure you are running `apps\max_finder\app.py` and not another app in the repo.
