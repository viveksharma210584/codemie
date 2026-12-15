# Agentic SDLC workflow: what to do at each approval pause

Type ONLY the story key when a VS Code task asks (e.g. EPMCDMETST-79526).
Ctrl+Shift+P > "Tasks: Run Task" opens the task list.

| Pause before | Check | If it went wrong |
|---|---|---|
| analysis | Answer the questions in the output | - |
| planning | Jira story looks right (key only in output) | Fix the story in Jira |
| design | Plan PR plan/<KEY> exists | Fix the plan file in the PR on GitHub |
| development | Design PR design/<KEY> exists; plugin client running | Fix the design file in the PR |
| code-review | Code PR from feature/<KEY> is open | If development said NOT DONE: tasks 1 > 2 > 3 > 4 |
| testing | Review comments on the PR; Actions run finished | CHANGES_NEEDED: tasks 1 > 5 > 3 > 7; failing tests: 1 > 6 > 3 > 7 |
| deployment | STATUS: PASSED | Fix (tasks 5/6 > 3 > 7), wait for green |
| documentation | Run the runbook locally: task 10, smoke test | Fix and push (task 7) |
| (end) | Release notes on the branch; Jira summary comment | Edit on GitHub / Jira |

After the run ends, merge the code PR (and the plan/design PRs) on GitHub.
If a step crashes, finish the remaining phases with the tasks above.
