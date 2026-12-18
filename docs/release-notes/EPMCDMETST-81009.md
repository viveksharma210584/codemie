# Release Notes - EPMCDMETST-81009

## Summary
This change adds a Windows-friendly Python console application that reads a comma-separated list of numbers and prints their average rounded to 2 decimal places.

## Features (per acceptance criterion)
- AC-01: Computes the average for comma-separated numeric input and prints it with 2 decimals in the format:
  - Average: <n>
- AC-02: Trims whitespace around the whole input line and around each comma-separated value.
- AC-03: Accepts negative numbers, zero, integers, and dot-decimal values.
- AC-04: Accepts a single number.
- AC-05: Rejects empty input, prints an error, and reprompts.
- AC-06: Rejects any non-numeric token, prints an error, and reprompts.
- AC-07: Rejects empty values (for example: 3,,5), prints an error, and reprompts.
- AC-08: Ctrl+C (KeyboardInterrupt) exits quietly with exit code 0.
- AC-09: EOF / end-of-input exits quietly with exit code 0.
- AC-10: Includes a README and pytest tests under apps/average_calc.

## How to Install, Run and Test
Prerequisites:
- Windows 10/11
- Python 3.12+

From the repository root:
1) git checkout feature/EPMCDMETST-81009
2) python -m venv .venv
3) .venv\Scripts\python.exe -m pip install -r requirements.txt
4) .venv\Scripts\python.exe -m pytest apps\average_calc
5) .venv\Scripts\python.exe apps\average_calc\app.py

## User Guide (step by step; inputs, outputs, exact error messages)
1) Start the app:
   - python apps/average_calc/app.py

2) At the prompt, enter numbers separated by commas.
   - Prompt (exact):
     - Enter numbers:

3) Examples of valid input:
   - 1,2,3
   -   1, 2 ,3  
   - -1,2.5,0
   - 4

4) Successful output:
   - The app prints exactly:
     - Average: <n>
   - The value is always shown with 2 decimal places (for example, 4 becomes Average: 4.00).

5) Invalid input handling:
   - If the input is empty, contains any non-number, or contains empty values (for example: 3,,5), the app prints exactly:
     - Error: please enter numbers separated by commas.
   - After printing the error, it prompts again.

6) Exiting:
   - Pressing Ctrl+C or sending EOF/end-of-input exits quietly (no extra output) with exit code 0.

## Known Limitations
- Decimal separator must be a dot (.)
- No support for thousand separators.
- No command-line arguments; input is read interactively from stdin.

## Links (Jira, plan PR, design PR, code PR, runbook)
- Jira: https://jiraeu.epam.com/browse/EPMCDMETST-81009
- Plan PR: https://github.com/viveksharma210584/codemie/pull/48
- Design PR: https://github.com/viveksharma210584/codemie/pull/49
- Code PR: https://github.com/viveksharma210584/codemie/pull/50
- Runbook: docs/deploy/EPMCDMETST-81009-runbook.md
