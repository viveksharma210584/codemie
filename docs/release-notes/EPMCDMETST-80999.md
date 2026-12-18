# Release Notes - EPMCDMETST-80999
## Summary
Adds a small Python console app at `apps/sum_numbers` that prompts for comma-separated whole numbers, validates input, and prints the total.

## Features (per acceptance criteria)
- Ask for a list of whole numbers separated by commas with the exact prompt: `Enter numbers: `.
- Trim whitespace around the whole input and around each value (e.g., `3, 8`).
- Compute the sum of the valid numbers and print exactly: `Sum: <n>`.
- On invalid input (empty input, non-integer tokens, or empty items such as `1,,2` or `1,2,`), print exactly and re-prompt:
  - `Error: please enter whole numbers separated by commas.`

## How to Install, Run and Test
Requirements: Windows 10/11, Python 3.12+

From the repo root:
1) Create and activate a virtual env (optional but recommended):
   - `python -m venv .venv`
   - `.venv\Scripts\activate`
2) Install dependencies:
   - `.venv\Scripts\python.exe -m pip install -r requirements.txt`
3) Run tests:
   - `.venv\Scripts\python.exe -m pytest apps/sum_numbers -v`
4) Run the app:
   - `python apps/sum_numbers/app.py`

## User Guide (step by step; inputs, outputs, exact error messages)
1) Start the program:
   - `python apps/sum_numbers/app.py`
2) When prompted, type a comma-separated list of whole numbers.
   - Prompt (exact): `Enter numbers: `
3) Examples:
   - Input: `1,2,3`
     Output: `Sum: 6`
   - Input: `  3, 8  `
     Output: `Sum: 11`
4) If the input is empty, contains any value that is not a whole number, or contains an empty item, the app prints the exact error message and asks again:
   - `Error: please enter whole numbers separated by commas.`

## Known Limitations
- Input must be comma-separated integer tokens; any empty token (end-comma, double comma, leading comma) is treated as invalid.
- Accepts only whole numbers (integers); decimals/fractions and non-numeric values are rejected.

## Links (Jira, plan PR, design PR, code PR, runbook path)
- Jira: https://jiraeu.epam.com/browse/EPMCDMETST-80999
- Plan PR: https://github.com/viveksharma210584/codemie/pull/45
- Design PR: https://github.com/viveksharma210584/codemie/pull/46
- Code PR: https://github.com/viveksharma210584/codemie/pull/47
- Runbook: docs/deploy/EPMCDMETST-80999-runbook.md
