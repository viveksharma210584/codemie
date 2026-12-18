# Local Deployment Runbook - EPMCDMETST-80900

## 1. Prerequisites (OS, Python version, tools)

- OS: Windows 10/11
- Python: 3.12+ (verify with `python --version`)
- Git: optional (only needed to clone the repo)
- Network access to download Python packages from PyPI

Notes:
- This branch currently contains an Even/Odd console app at repo root (`app.py`).
- The story mentions `apps/max_finder`, but that folder is not present on this branch. This runbook deploys what exists in the branch.

## 2. Deploy (numbered commands)

Run all commands from the repo root folder (the folder that contains `requirements.txt`).

1. Create virtual environment:

   python -m venv .venv

2. Install dependencies:

   .venv\Scripts\python.exe -m pip install --upgrade pip
   .venv\Scripts\python.exe -m pip install -r requirements.txt

3. Run automated tests:

   .venv\Scripts\python.exe -m pytest

4. Start the console app:

   .venv\Scripts\python.exe app.py

## 3. Smoke Test (| AC | Input | Expected |)

Manual smoke tests (run step 2.4 to start the app; type the inputs and press Enter).

| AC | Input | Expected |
|---|---|---|
| AC-01 Valid input prints max | Not available on this branch (no `apps/max_finder` app). Use input `2` for current app. | App prints prompt `Enter a whole number:` then prints `Even` and exits. |
| AC-02 Whitespace handling | Not available on this branch (no `apps/max_finder` app). Use input `  3  ` for current app. | Prints `Odd` and exits. |
| AC-03 Empty input re-prompts with specified error | Press Enter on an empty line | Prints `Error: please enter a whole number.` then re-prompts `Enter a whole number:` |
| AC-04 Invalid token re-prompts with specified error | `abc` | Prints `Error: please enter a whole number.` then re-prompts `Enter a whole number:` |
| AC-05 Empty token re-prompts with specified error | Not applicable (comma-separated tokens not implemented in current app). | N/A |
| AC-06 Pytest coverage for max_finder cases | Run: `.venv\Scripts\python.exe -m pytest` | Pytest completes with exit code 0. |
| AC-07 README in apps/max_finder | Not available on this branch. | N/A |

## 4. Rollback

To rollback this local deployment:

1. Stop the running app (Ctrl+C in the console window).
2. Remove the virtual environment:

   rmdir /s /q .venv

3. Remove any Python bytecode caches created during execution/tests (optional):

   for /d /r . %d in (__pycache__) do @if exist "%d" rmdir /s /q "%d"

## 5. Troubleshooting (top 3 likely issues)

1. `The system cannot find the path specified: .venv\Scripts\python.exe`
   - Ensure you ran `python -m venv .venv` successfully and you are in the repo root.

2. `pip` fails to install packages (proxy/SSL/corporate network)
   - Configure pip proxy/certs per your environment, then re-run:
     `.venv\Scripts\python.exe -m pip install -r requirements.txt`

3. `pytest` fails due to import errors
   - Ensure you are running pytest from the repo root and using the venv Python:
     `.venv\Scripts\python.exe -m pytest`
