# Release notes - EPMCDMETST-79631: Text reverser console app

## Summary

The console app now asks for text and prints it reversed. It replaces the Even/Odd number checker that was on `main`. Run it with `python app.py` on Windows 10/11 with Python 3.12 or newer.

## Links

- Jira story: EPMCDMETST-79631 (the Jira base URL is not stored in the repo, so no link is given here)
- Branch: https://github.com/viveksharma210584/codemie/tree/feature/EPMCDMETST-79631
- Pull request: not known when these notes were written. Add the link when the PR is opened. The previous story was merged as PR #7 (EPMCDMETST-79526).

## Behavior change

Anyone who used the app on `main` will notice a different program:

| | Before (`main`) | After (this story) |
|---|-----------------|--------------------|
| Prompt | `Enter a whole number:` | `Enter text: ` |
| Task | Tells you if a whole number is even or odd | Reverses the text you type |
| Error text | `Error: please enter a whole number.` | `Error: please enter a word.` |
| Result | `Even` or `Odd` | `Reversed: <text>` |

## What changed

New behavior:

- Blank input (empty or only whitespace) prints `Error: please enter a word.` and prompts again, with no retry limit.
- Any other input is reversed character by character and printed as `Reversed: <text>`. The app then exits with code 0.
- Spaces and symbols inside the text are kept and reversed. Leading and trailing spaces are kept too: `  hi  ` becomes `  ih  `. Whitespace is trimmed only to decide whether the input is blank.
- Ctrl+C at the prompt exits with no traceback and no output, with exit code 130. Closed input (end of file) does the same.

Code and project files:

- `reverser.py` (new): `is_blank()` and `reverse_text()`.
- `app.py`: now uses `reverser.py` instead of `parity.py`.
- `requirements.txt`: `pytest` is now `pytest>=8.0`.
- `pytest.ini` (new): test folder, import path and the `ui` marker.
- `.github/workflows/tests.yml` (new): runs the tests on Windows with Python 3.12 for pushes to non-`main` branches and for pull requests.
- Tests: `tests/test_app.py` rewritten for the new app; `tests/test_reverser.py` and `tests/test_repo_files.py` added; `tests/test_parity.py` extended (it still tests the old helper). The suite has 92 tests, all passing on this branch.
- Documentation: `README.md` updated, `docs/user-guide.md` and these release notes added, `docs/deploy/EPMCDMETST-79631-runbook.md` added.
- Developer tooling: updated `.vscode/tasks.json`, `VSCODE-MANUAL-SDLC.md` and the `implement` and `write-docs` command files in `.claude/commands/`. These do not affect the app.

## Known limitations

- `parity.py` is no longer used by the app. It is still in the repo and still tested. Nothing in the app can reach it.
- Reversal works on one Unicode code point at a time. Text made of several code points per visible character (a base letter plus a combining accent, some emoji) comes out with those parts separated or reordered. For example, `e` plus a combining acute accent followed by `a` comes back as `a`, the accent, then `e`, so the accent lands on the wrong letter.
- One line is processed per run; the app exits after the first reversed result.
- The Jira acceptance criteria are not stored in the repo and the dev brief for this story (`docs/dev-brief/EPMCDMETST-79631.md`) is not on this branch. These notes were written from the code, the tests, and the plan and design documents on the `plan/EPMCDMETST-79631` and `design/EPMCDMETST-79631` branches. Check them against the Jira story before release.
- Ctrl+C behavior is verified by tests that simulate the key press, not by a real key press. A manual check is listed in the runbook.
- Only Windows 10/11 is documented. CI runs on Windows with Python 3.12 only.
