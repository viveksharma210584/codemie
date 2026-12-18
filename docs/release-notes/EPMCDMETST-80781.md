# Release Notes - EPMCDMETST-80781

## Summary
Documentation-only delivery for EPMCDMETST-80781.

A `feature/EPMCDMETST-80781` branch was created from `design/EPMCDMETST-80781` to host release notes. The application code and tests for the vowel counter were not found on this branch at the time of documentation, so behavior, exact runtime messages, and instructions cannot be verified from source.

## Features (per acceptance criterion)
- AC-01..AC-07: Not verifiable from code on `feature/EPMCDMETST-80781`.

Intended behavior per Jira story (not verified from repository source on this branch):
- Prompt user with `Enter a word: `.
- Trim whitespace; if empty after trimming, print `Error: please enter a word.` and prompt again.
- Count vowels a/e/i/o/u (case-insensitive) excluding y; print `Vowels: <n>` and exit 0.
- Ctrl+C or EOF exits quietly with code 0.

## How to Install, Run and Test
Not verifiable from code on `feature/EPMCDMETST-80781`.

Expected run command per story:
- `python apps/vowel_counter/app.py`

Expected test command per story:
- `pytest`

## User Guide
Not verifiable from code on `feature/EPMCDMETST-80781`.

Expected interaction per story (exact strings per requirements, not verified from repository source on this branch):
1) Run: `python apps/vowel_counter/app.py`
2) When prompted, enter a word.
   - Prompt: `Enter a word: `
3) If the input is empty after trimming whitespace:
   - Error: `Error: please enter a word.`
   - The program asks again.
4) If the input is valid:
   - Output: `Vowels: <n>`
   - Program exits with code 0.
5) If Ctrl+C is pressed or EOF is received:
   - Program exits quietly with code 0.

## Known Limitations
- Source code for `apps/vowel_counter/app.py`, tests, and `apps/vowel_counter/README.md` was not found on `feature/EPMCDMETST-80781` during documentation. As a result:
  - Exact error messages and prompt text could not be confirmed from code.
  - Test status could not be confirmed.
  - Installation/run/test instructions could not be confirmed from repository documentation.

## Links
- Jira: https://jiraeu.epam.com/browse/EPMCDMETST-80781
- Plan PR: https://github.com/viveksharma210584/codemie/pull/29
- Design PR: https://github.com/viveksharma210584/codemie/pull/30
- Code PR: Not found (no PR for `feature/EPMCDMETST-80781` at time of documentation)
- Runbook: Not available (no runbook path provided/committed for this story)
