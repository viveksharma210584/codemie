# Release Notes - EPMCDMETST-80839

## Summary
Adds a Python console app that asks for a sentence and prints it in title case.

## Features (per acceptance criterion)
- Prompt is exactly `Enter a sentence: `.
- If the input is empty (including whitespace-only), prints `Error: please enter a sentence.` and asks again.
- For valid input, prints `Title: <text>` where `<text>` is the title-cased sentence.
- Entry point is `apps/title_case/app.py`.
- Pytest tests are included for the console behavior.
- A README is included under `apps/title_case/`.

## How to Install, Run and Test
Windows 10/11, Python 3.12+

From repo root:

```bat
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest
.venv\Scripts\python.exe apps\title_case\app.py
```

## User Guide (step by step; inputs, outputs, exact error messages)
1. Start the app:

   ```bat
   python apps/title_case/app.py
   ```

2. When prompted with `Enter a sentence: `, type a sentence and press Enter.

3. If you press Enter on an empty line (or only spaces), the app prints:

   ```
   Error: please enter a sentence.
   ```

   Then it prompts again with `Enter a sentence: `.

4. For a valid sentence, the app prints the title-cased result:

   ```
   Title: <text>
   ```

## Known Limitations
- Title-casing follows Python string title-casing behavior and may not match style-guide title case rules for articles/prepositions.
- Interactive single-line console input only.

## Links (Jira, plan PR, design PR, code PR, runbook)
- Jira: https://jiraeu.epam.com/browse/EPMCDMETST-80839
- Plan PR: https://github.com/viveksharma210584/codemie/pull/35
- Design PR: https://github.com/viveksharma210584/codemie/pull/36
- Code PR: N/A (changes committed directly to `feature/EPMCDMETST-80839`)
- Runbook: docs/deploy/EPMCDMETST-80839-runbook.md
