# Local Deployment Runbook - EPMCDMETST-80958

## 1. Prerequisites (OS, Python version, tools)

- OS: Windows 10/11
- Python: 3.12+
- Tools: Git (to get the repo), PowerShell or CMD
- Network access to install Python packages from PyPI

## 2. Deploy (numbered commands)

Run all commands from the repository root folder.

1. Create a virtual environment:

   python -m venv .venv

2. Install dependencies:

   .venv\Scripts\python.exe -m pip install -r requirements.txt

3. Run unit tests:

   .venv\Scripts\python.exe -m pytest

4. Start the app (Min Finder):

   .venv\Scripts\python.exe apps\min_finder\app.py

## 3. Smoke Test (| AC | Input | Expected |)

Perform these tests in the running app started in step 2.4.

| AC | Input | Expected |
|---|---|---|
| AC-01 Valid list prints minimum; prompt exact | At prompt `Enter numbers: ` type: `3, 8 ,1` then Enter | Output exactly `Min: 1` then process exits (code 0). Prompt text is exactly `Enter numbers: ` (note trailing space). |
| AC-02 Single number is valid | Run app again. Input: `7` then Enter | Output exactly `Min: 7` then exit 0. |
| AC-03 Negative numbers and zero allowed | Run app again. Input: `0, -2, 5` then Enter | Output exactly `Min: -2` then exit 0. |
| AC-04 Empty input rejected and reprompts | Run app again. Press Enter on empty line | Output exactly `Error: please enter whole numbers separated by commas.` then prompt `Enter numbers: ` appears again. |
| AC-05 Non-whole-number rejected and reprompts | At the reprompt, input: `2.5` then Enter | Output exactly `Error: please enter whole numbers separated by commas.` then reprompt again. |
| AC-06 Empty value (double comma) rejected | At the reprompt, input: `3,,5` then Enter | Output exactly `Error: please enter whole numbers separated by commas.` then reprompt again. |
| AC-07 Leading or trailing comma rejected | At the reprompt, input: `1,2,` then Enter (or `,1,2`) | Output exactly `Error: please enter whole numbers separated by commas.` then reprompt again. |
| AC-08 Ctrl+C exits quietly code 0 | While waiting at `Enter numbers: ` press Ctrl+C | Program exits with no additional output (no traceback) and exit code 0. |
| AC-09 EOF exits quietly code 0 | Run app again. At prompt press Ctrl+Z then Enter | Program exits with no additional output (no traceback) and exit code 0. |
| AC-10 README and tests included | Verify file exists: `apps/min_finder/README.md`. Run tests: `.venv\Scripts\python.exe -m pytest` | README present; pytest completes successfully (exit code 0). |

## 4. Rollback

Rollback is simply removing the local virtual environment and any generated caches.

From the repository root:

1. Stop the app if it is running (Ctrl+C).
2. Delete the virtual environment folder:

   rmdir /s /q .venv

3. (Optional) Remove pytest caches:

   rmdir /s /q .pytest_cache
   for /d %D in (__pycache__) do @rmdir /s /q "%D"

No system-level changes are required beyond having Python installed.

## 5. Troubleshooting (top 3 likely issues)

1. `'.venv\Scripts\python.exe' is not recognized`:
   - The venv was not created, or you are not in the repo root.
   - Re-run: `python -m venv .venv` from the repo root.

2. `pip`/install failures (proxy/SSL/firewall):
   - Ensure you have network access to PyPI.
   - Try upgrading pip inside the venv: `.venv\Scripts\python.exe -m pip install -U pip` then reinstall requirements.

3. Tests fail because a different `app.py` is imported:
   - Always run tests from the repo root as shown.
   - The min_finder tests load `apps/min_finder/app.py` by path to avoid name conflicts.
