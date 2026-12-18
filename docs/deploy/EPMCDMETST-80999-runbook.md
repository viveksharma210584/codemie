# Local Deployment Runbook - EPMCDMETST-80999
## 1. Prerequisites (OS, Python version, tools)
- OS: Windows 10/11
- Python: 3.12+ (python.exe on PATH)
- Tools: Git (to get the repo), venv (ships with Python), Internet access to install pip deps

## 2. Deploy (numbered commands)
Run all commands from the repository root folder.

1. Create a virtual environment:
   python -m venv .venv

2. Install dependencies:
   .venv\Scripts\python.exe -m pip install -r requirements.txt

3. Run automated tests:
   .venv\Scripts\python.exe -m pytest

4. Start the app (Sum Numbers):
   .venv\Scripts\python.exe apps\sum_numbers\app.py

## 3. Smoke Test (| AC | Input | Expected |)
Perform these manual checks after starting the app with:
.venv\Scripts\python.exe apps\sum_numbers\app.py

| AC | Input | Expected |
| --- | --- | --- |
| AC-01 Happy path sum | At prompt `Enter numbers: ` type: `1,2,3` then press Enter | Prints `Sum: 6` on its own line and exits. |
| AC-02 Whitespace handling | At prompt type: `  3, 8  ` then press Enter | Prints `Sum: 11` and exits. |
| AC-03 Empty input re-prompt | At prompt press Enter on an empty line | Prints `Error: please enter whole numbers separated by commas.` then re-prompts with `Enter numbers: `. |
| AC-04 Non-integer value re-prompt | At prompt type: `1,2.5,3` then press Enter | Prints the exact error line, then re-prompts. |
| AC-05 Empty item re-prompt | At prompt type: `1,,2` then press Enter (also validate `1,2,`) | Prints the exact error line, then re-prompts. |
| AC-06 Signed integers accepted | At prompt type: `-3,+5,10` then press Enter | Prints `Sum: 12` and exits. |
| AC-07 Pytest tests included | Run: `.venv\Scripts\python.exe -m pytest apps\sum_numbers -v` | Tests pass (exit code 0). |
| AC-08 README present | Open `apps\sum_numbers\README.md` | File exists and documents: run command `python apps/sum_numbers/app.py` and test command `python -m pytest apps/sum_numbers -v`. |

## 4. Rollback
If deployment fails or you want to undo local changes:
1. Stop the running app (Ctrl+C).
2. Remove the virtual environment folder:
   rmdir /S /Q .venv
3. Remove pytest cache artifacts (optional):
   rmdir /S /Q .pytest_cache
4. If you pulled updates and need to return to a previous revision, use Git to checkout the earlier commit/branch.

## 5. Troubleshooting (top 3 likely issues)
1. Problem: `'python' is not recognized` or wrong Python version.
   Fix: Install Python 3.12+ and ensure it is on PATH; verify with `python --version`.

2. Problem: pip install fails due to SSL/proxy/corporate network restrictions.
   Fix: Configure proxy for pip (environment variables) or use an approved network; retry install.

3. Problem: Tests fail or app crashes on startup.
   Fix: Ensure you ran commands from the repo root, recreated `.venv`, reinstalled requirements, then rerun:
   `.venv\Scripts\python.exe -m pytest -q`.
