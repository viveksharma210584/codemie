# Local Deployment Runbook - EPMCDMETST-81009

## 1. Prerequisites (OS, Python version, tools)

- OS: Windows 10 or Windows 11
- Python: 3.12+ (verify with: python --version)
- Tools: Git (to fetch the branch), Windows Command Prompt or PowerShell
- Network: Access to PyPI to install test dependency (pytest)

Repo entry point for this story:
- App: apps/average_calc/app.py
- App README: apps/average_calc/README.md

## 2. Deploy (numbered commands)

Run the following commands from the repository root folder.

1. Checkout the story branch:

   git checkout feature/EPMCDMETST-81009

2. Create a virtual environment:

   python -m venv .venv

3. Install dependencies (pytest only):

   .venv\Scripts\python.exe -m pip install -r requirements.txt

4. (Optional but recommended) Run tests:

   .venv\Scripts\python.exe -m pytest apps\average_calc

5. Start the console app:

   .venv\Scripts\python.exe apps\average_calc\app.py

## 3. Smoke Test (| AC | Input | Expected |)

Perform these manual checks after starting the app with:

  .venv\Scripts\python.exe apps\average_calc\app.py

Notes:
- The prompt must be exactly: Enter numbers:  (with a trailing space).
- On error, the program must print the error line and then prompt again.
- On success, the program must print the Average line and exit with code 0.

| AC | Input | Expected |
|---|---|---|
| AC-01 Happy path average with formatting | At prompt, enter: 1,2,3 then press Enter | Prints exactly: Average: 2.00 then exits (process return code 0) |
| AC-02 Whitespace trimming | At prompt, enter:  1,  2 ,3   then Enter | Prints exactly: Average: 2.00 then exits |
| AC-03 Supports negatives and decimals | At prompt, enter: -1, 2.5, 0 then Enter | Average is (-1 + 2.5 + 0)/3 = 0.50. Prints: Average: 0.50 then exits |
| AC-04 Single number valid | At prompt, enter: 4 then Enter | Prints exactly: Average: 4.00 then exits |
| AC-05 Empty input invalid -> error and reprompt | At prompt, just press Enter | Prints exactly: Error: please enter numbers separated by commas. then shows prompt Enter numbers:  again |
| AC-06 Non-numeric token invalid -> error and reprompt | At prompt, enter: 1,a,3 then Enter | Prints error line exactly, then reprompts |
| AC-07 Empty value invalid -> error and reprompt | At prompt, enter: 3,,5 then Enter | Prints error line exactly, then reprompts |
| AC-08 Ctrl+C exits quietly with code 0 | Start the app and press Ctrl+C at the prompt | Program exits with no additional output/traceback (return code 0) |
| AC-09 EOF exits quietly with code 0 | Start the app, press Ctrl+Z then Enter at the prompt | Program exits with no additional output/traceback (return code 0) |
| AC-10 Tests + README inside apps/average_calc | In a separate shell, run: dir apps\average_calc and dir apps\average_calc\tests | apps\average_calc\README.md exists; tests exist under apps\average_calc\tests; pytest command in Deploy step 4 runs |

## 4. Rollback

This is a local-only deployment. To rollback:

1. Stop the running app (Ctrl+C).
2. Remove the virtual environment folder:

   rmdir /s /q .venv

3. Discard local changes (if any):

   git reset --hard

4. (Optional) Return to the previous branch:

   git checkout -

## 5. Troubleshooting (top 3 likely issues)

1. "python is not recognized" or wrong Python version
   - Ensure Python 3.12+ is installed and on PATH.
   - Verify: python --version

2. pip install fails (proxy / SSL / network)
   - Retry on a network that can reach pypi.org.
   - If you must use a proxy, configure it for pip in your environment.

3. Tests fail due to wrong working directory
   - Run commands from the repository root.
   - Use the exact test command: .venv\Scripts\python.exe -m pytest apps\average_calc
