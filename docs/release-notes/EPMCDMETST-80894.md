# Release Notes - EPMCDMETST-80894

## Summary
Adds a small Python console application that repeatedly prompts for a whole number and prints whether it is Even or Odd. Invalid input (empty or not a whole number) prints an error message and re-prompts.

## Features (per acceptance criterion)
- Prompt for a whole number and print `Even` when the number is even.
- Prompt for a whole number and print `Odd` when the number is odd.
- On empty input, print `Error: please enter a whole number.` and prompt again.
- On non-whole-number input, print `Error: please enter a whole number.` and prompt again.
- Continue prompting until a valid whole number is entered; then print the result and exit.
- Runs as a console program via `python apps/even_odd/app.py`.
- Includes pytest tests for parsing/validation and console behavior.
- Includes a README under `apps/even_odd` with run and test instructions.

## How to Install, Run and Test
Windows 10/11, Python 3.12+

From the repository root:

1) Create and activate a virtual environment (PowerShell):

- `python -m venv .venv`

2) Install dependencies:

- `.venv\Scripts\python.exe -m pip install --upgrade pip`
- `.venv\Scripts\python.exe -m pip install -r requirements.txt`

3) Run tests:

- `.venv\Scripts\python.exe -m pytest`

4) Run the app:

- `.venv\Scripts\python.exe apps\even_odd\app.py`

## User Guide
1) Start the program:

- `python apps/even_odd/app.py`

2) When prompted, enter a whole number (example inputs: `2`, `3`, `0`, `-7`).

3) Output:
- If the entered number is even, the program prints:
  - `Even`
- If the entered number is odd, the program prints:
  - `Odd`

4) Error handling (the program asks again):
- If you press Enter on an empty line, or enter a value that is not a whole number (for example `3.5` or `abc`), the program prints the exact message:
  - `Error: please enter a whole number.`

## Known Limitations
- The app is interactive and reads from standard input; it is designed for console usage.
- Only whole numbers are accepted; decimals and non-numeric text are rejected.

## Links
- Jira: EPMCDMETST-80894
- Plan PR: https://github.com/viveksharma210584/codemie/pull/37
- Design PR: https://github.com/viveksharma210584/codemie/pull/38
- Code PR: (none found for branch feature/EPMCDMETST-80894)
- Runbook: docs/deploy/EPMCDMETST-80894-runbook.md
