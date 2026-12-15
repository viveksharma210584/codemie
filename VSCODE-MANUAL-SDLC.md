# Manual SDLC in VS Code (development to deployment)

Use this when the CodeMie workflow lands on a manual step
(manual-development, manual-code-review, fix-code,
manual-test-automation, fix-tests, manual-deployment).

Open the repo folder in VS Code, then press Ctrl+Shift+P, choose
"Tasks: Run Task", and pick a task. Each task asks for the Jira story key.

| Workflow manual step | Run these tasks in order |
|---|---|
| manual-save-brief | Save the brief by hand (see the fallback runbook), then continue |
| manual-development | 1 Start story > 2 Implement > 3 Run tests > 4 Commit, push and open PR |
| fix-code / manual-code-review | 1 Start story > 5 Fix review comments > 3 Run tests > 7 Commit and push |
| manual-test-automation | 1 Start story > 6 Write tests and CI > 3 Run tests > 7 Commit and push > 8 Watch CI |
| fix-tests | 1 Start story > 5 or 6 (fix) > 3 Run tests > 7 Commit and push > 8 Watch CI |
| manual-deployment | 1 Start story > 9 Write deployment runbook > 10 Deploy locally > 7 Commit and push |

When the tasks for that step are done, go back to CodeMie and click Continue.

Tasks 2, 5, 6 and 9 open Claude Code (via CodeMie) with a custom
command from .claude/commands. Answer its permission questions, check
the result, and type /exit when it's done.
