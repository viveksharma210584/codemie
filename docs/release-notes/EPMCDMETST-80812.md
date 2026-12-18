# Release Notes - EPMCDMETST-80812
## Summary
Release notes could not be produced from the feature code because no implementation for this story exists on branch feature/EPMCDMETST-80812 at the time of documentation.

This file is a placeholder created to satisfy the delivery pipeline requirement to commit release notes on the feature branch.

## Features (per acceptance criterion)
The following features are described in the Jira requirement but are not verifiable in code on this branch:
- Prompt for a sentence with: Enter a sentence: 
- If input is empty after trimming whitespace, print: Error: please enter a sentence. and ask again.
- Count and print number of characters excluding whitespace (spaces, tabs) as: Characters: <n>
- Exit code 0 after successful output.
- Ctrl+C (KeyboardInterrupt) or end of input (EOF) exits quietly with code 0.
- Tests (pytest) and README under apps/char_counter.

## How to Install, Run and Test
No runnable application or tests were found/verified on this branch.

Target execution command per requirement:
- python apps/char_counter/app.py

## User Guide (step by step; inputs, outputs, exact error messages)
No user guide can be generated from code because the console app implementation was not found on this branch.

Expected strings per requirement (not verified from code):
1) Prompt:
   - Enter a sentence: 
2) Empty/whitespace-only input:
   - Error: please enter a sentence.
   - Re-prompts for input.
3) Valid input:
   - Characters: <n>

## Known Limitations
- Implementation not present on branch feature/EPMCDMETST-80812, so behavior is not verifiable from code.

## Links (Jira, plan PR, design PR, code PR, runbook)
- Jira: EPMCDMETST-80812
- Plan PR: https://github.com/viveksharma210584/codemie/pull/33
- Design PR: https://github.com/viveksharma210584/codemie/pull/34
- Code PR: Not found (no code PR / implementation branch was not available)
- Runbook: Not created (no verified app to document)
