# Local Deployment Runbook - EPMCDMETST-80894

## 1. Prerequisites (OS, Python version, tools)
- OS: Windows 10/11
- Python: 3.12+
- Tools: Git, Command Prompt or PowerShell
- Repo: checked out to branch feature/EPMCDMETST-80894

## 2. Deploy (numbered commands)
Run these commands from the repo root folder:

1) Create a virtual environment

python -m venv .venv

2) Install dependencies

.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

3) Run unit tests

.venv\Scripts\python.exe -m pytest

4) Start the app (console)

.venv\Scripts\python.exe apps\even_odd\app.py

## 3. Smoke Test (| AC | Input | Expected |)
Perform these manual checks after starting the app via step 4.

| AC | Input | Expected |
|---|---|---|
| AC-01 Valid even input prints Even | At prompt, enter: 2 سپس press Enter | Output line is exactly: Even |
| AC-02 Valid odd input prints Odd | At prompt, enter: 3 then press Enter | Output line is exactly: Odd |
| AC-03 Empty input prints error and asks again | Press Enter on an empty line | Output line is exactly: Error: please enter a whole number. then the prompt appears again |
| AC-04 Not a whole number prints error and asks again | Enter: 3.5 then press Enter | Output line is exactly: Error: please enter a whole number. then the prompt appears again |
| AC-05 Keeps prompting until valid input | Enter: abc then Enter; then enter: 4 then Enter | After abc: prints the exact Error message and re-prompts; after 4: prints exactly Even and exits |
| AC-06 Runs via python apps/even_odd/app.py | Start command: .venv\Scripts\python.exe apps\even_odd\app.py | App displays prompt and accepts input as above |

Notes:
- The prompt text may appear as `Enter a whole number:`.

## 4. Rollback
All deployment changes are local-only.

1) Stop the running app (Ctrl+C).
2) Remove the virtual environment folder:

rmdir /s /q .venv

3) If you installed anything globally by mistake, uninstall it from your global Python environment (not recommended; prefer the venv).

## 5. Troubleshooting (top 3 likely issues)
1) "Python was not found" or wrong Python version
   - Run: python --version
   - Ensure Python 3.12+ is installed and on PATH.

2) Pip install fails
   - Run: .venv\Scripts\python.exe -m pip install --upgrade pip
   - Re-run: .venv\Scripts\python.exe -m pip install -r requirements.txt

3) Tests fail due to running from the wrong folder
   - Ensure you are in the repo root when running pytest.
   - Run: .venv\Scripts\python.exe -m pytest
