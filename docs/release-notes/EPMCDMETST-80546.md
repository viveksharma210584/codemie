# Release notes - EPMCDMETST-80546

Console app: uppercase a sentence with validation, tests, and README.

## Summary

The app now reads one sentence from the keyboard and prints it in upper case as `Upper: <TEXT>`.
Blank input prints `Error: please enter a sentence.` and the app waits for another line.
Ctrl+C and closed input exit quietly.

This story replaces the even/odd number checker from EPMCDMETST-79526 on this branch.

## What changed

- `app.py` now reads a line with no prompt text and handles three cases:
  - blank line: prints `Error: please enter a sentence.` and reads again, with no retry limit
  - non-blank line: prints `Upper: <TEXT>` and exits
  - Ctrl+C or end of input: exits quietly, with no traceback and no output
- `upper.py` is new. It holds `is_blank(text)` and `to_upper(text)`.
  - `is_blank` is true for `None`, an empty string, or whitespace only.
  - `to_upper` trims leading and trailing whitespace, then upper-cases the text.
  - Inner spaces, digits and symbols are kept.
- `tests/test_upper.py` is new (7 tests). `tests/test_app.py` was rewritten for the new behavior (11 tests).
  The suite runs 18 tests in total.
- `parity.py` and `tests/test_parity.py` were removed.
- `README.md` was updated: what the app does, prerequisites, install, run, test, behavior and layout.
- `docs/user-guide.md` is new. It covers every feature with expected output and the exact error message.
- `docs/deploy/EPMCDMETST-80546-runbook.md` is new. It is the local deployment runbook with a smoke-test checklist.
- CI: `.github/workflows/tests.yml` runs pytest on Windows with Python 3.12 on every push to a branch other than `main`, and on pull requests.

## Behavior changes compared with EPMCDMETST-79526

- The even/odd checker is gone. The app no longer accepts numbers or prints `Even` or `Odd`.
- The old error `Error: please enter a whole number.` is gone. The new error is `Error: please enter a sentence.`
- The old app printed the prompt `Enter a whole number:`. The new app prints no prompt.
- The old app exited with code 130 on Ctrl+C or end of input. The new app exits with code 0 in every case.

## Known limitations

- The app handles one sentence per run. After a successful conversion it exits; start it again for the next sentence.
- The app prints no prompt, so a new user may think it has hung. It is waiting for input.
- Upper-casing uses Python's standard rules, so some letters change length.
  For example, the German sharp s becomes `SS`.
- Only the first non-blank line is converted. If several lines are piped in, lines after it are not read.
- Supported and tested on Windows 10/11 with Python 3.12 or newer. Other platforms are not covered by the docs or CI.
- There is no installer, executable or package. The app runs from source with `python app.py`.

## How to verify

```
pytest
```

Expected: `18 passed`. The smoke-test checklist is in `docs/deploy/EPMCDMETST-80546-runbook.md`.

## Links

- Jira story: EPMCDMETST-80546. The Jira base URL is not in the repo, so no link is given here.
- Branch: https://github.com/viveksharma210584/codemie/tree/feature/EPMCDMETST-80546
- Pull request: not known at the time of writing. Add the PR link here after it is opened.
- Earlier story that this one replaces: EPMCDMETST-79526 (merged as PR #7).
