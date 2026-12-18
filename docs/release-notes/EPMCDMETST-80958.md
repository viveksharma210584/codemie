# Release Notes - EPMCDMETST-80958

## Summary
Adds a small Python console app (apps/min_finder) that prompts for comma-separated whole numbers and prints the smallest value.

## Features (per acceptance criterion)
- Prompts on stdin with exactly: `Enter numbers: `
- Accepts a single whole number or a comma-separated list of whole numbers.
- Trims whitespace around the whole input and around each comma-separated value.
- Supports negative numbers and zero.
- On valid input, prints the minimum and exits with code 0:
  - Output format: `Min: <n>`
- On invalid input, prints an error and re-prompts until valid input is provided:
  - Error text (exact): `Error: please enter whole numbers separated by commas.`
- Exits quietly (no output) with code 0 on Ctrl+C (KeyboardInterrupt) or end of input (EOF).
- Includes pytest tests for parsing/validation and CLI behavior.

## How to Install, Run and Test
Requirements: Windows 10/11, Python 3.12+

From the repository root:
1. Create a virtual environment:
   - `python -m venv .venv`
2. Install dependencies:
   - `.venv\Scripts\python.exe -m pip install -r requirements.txt`
3. Run tests:
   - `.venv\Scripts\python.exe -m pytest`
4. Run the app:
   - `.venv\Scripts\python.exe apps\min_finder\app.py`

## User Guide
1. Start the program:
   - `python apps/min_finder/app.py`
2. When prompted, enter whole numbers separated by commas:
   - Prompt (exact): `Enter numbers: `
   - Valid examples:
     - `3, 8 ,1`
     - `7`
     - `0, -2, 5`
3. The program prints the minimum value and exits:
   - Example output: `Min: 1`

### Validation and error handling
- If the input is empty, contains a non-whole-number token (e.g., `2.5`, `two`), or contains an empty value (e.g., `3,,5`, `,1,2`, `1,2,`), the program prints the following line and prompts again:
  - `Error: please enter whole numbers separated by commas.`
- Press Ctrl+C or send EOF (Ctrl+Z then Enter on Windows) to exit quietly with code 0.

## Known Limitations
- Input must be provided on a single line; the app does not support multi-line entry.
- Only comma separators are supported.

## Links
- Jira: EPMCDMETST-80958
- Plan PR: https://github.com/viveksharma210584/codemie/pull/43
- Design PR: https://github.com/viveksharma210584/codemie/pull/44
- Code PR: (not found)
- Runbook: docs/deploy/EPMCDMETST-80958-runbook.md
