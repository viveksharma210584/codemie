# Release Notes - EPMCDMETST-80900

## Summary
This delivery adds a simple Python console app at repo root (`app.py`) that prompts for a single whole number and prints whether it is even or odd.

Note: this does not implement the Jira story's described `apps/max_finder` comma-separated max-finder behavior. See "Known Limitations" below.

## Features (per acceptance criterion)
- AC-01 (Valid input prints max): NOT Implemented. The app accepts a single whole number, not a comma-separated list, nor does it print `Max: <n>`.
- AC-02 (Whitespace handling): PARTIALLY Implemented. Input is stripped of leading/trailing whitespace before validation.
- AC-03 (Empty input re-prompts): IMPLEMENTED. On empty input, the app prints exactly:
`Error: please enter a whole number.`
And then reprompts.
- AC-04 (Invalid token re-prompts): IMPLEMENTED. On non-integer input, the app prints exactly:
`Error: please enter a whole number.`
And then reprompts.
- AC-05 (Empty token re-prompts): Not applicable (no comma-separated parsing implemented)
-
- AC-06 (Pytest coverage): PASS, ... for the current app's even/odd behavior. Tests do not cover an apps/max_finder implementation.
  - See `tests/test_app.py`.
- AC-07 (README): NOT Implemented for `apps/max_finder`. There is only the repo-root README.

## How to Install, Run and Test
Windows 10/11, Python 3.12+

From repo root:
1) Create venv:
   - `python -m venv .venv`
2) Install dependencies:
   - `.venv\Scripts\python.exe -m pip install --upgrade pip`
   - `.venv\Scripts\python.exe -m pip install -r requirements.txt`
3) Run tests:
   - `.venv\Scripts\python.exe -m pytest`
4) Run app:
   - `.venv\Scripts\python.exe app.py`

## User Guide
1) Start the app:
   - `.venv\Scripts\python.exe app.py`
2) When prompted, enter a whole number.
   - Output: prints `Even` when the number is even; prints `Odd` when the number is odd.
3) Error handling:
   - If the input line is empty, the app prints exactly:
     - `Error: please enter a whole number.`
     Then prompts again.
   - If the input cannot be parsed as an integer, the app prints exactly:
     - `Error: please enter a whole number.`
     Then prompts again.

## Known Limitations
- The implemented console app does not match the Jira story requirements:
  - No `apps/max_finder` folder entrypoint.
  - No comma-separated list parsing.
  - No output format `Max: <n>`.
  - No error message `Error: please enter whole numbers separated by commas.`
- Tests validate only the even/odd behavior in `app.py`, not the requested max-finder behavior.

## Links
- Jira: https://jiraeu.epam.com/browse/EPMCDMETST-80900
- Plan PR: https://github.com/viveksharma210584/codemie/pull/39
- Design PR: https://github.com/viveksharma210584/codemie/pull/40
- Code PR: N/A (release notes committed directly to feature/EPMCDMETST-80900)
- Runbook: docs/deploy/EPMCDMETST-80900-runbook.md
