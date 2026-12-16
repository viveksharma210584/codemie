# Agentic SDLC workflow: what to do at each approval pause

Type ONLY the story key when a VS Code task asks (e.g. EPMCDMETST-79951).
Ctrl+Shift+P > "Tasks: Run Task" opens the task list.

| Pause before | Check | If it went wrong |
|---|---|---|
| analysis | Answer the questions under ANSWERS: | - |
| planning | Jira story looks right | Fix the story in Jira |
| design | Plan PR plan/<KEY> is open | Edit the plan file in the PR on GitHub |
| development | Design PR design/<KEY> is open | Plugin not connected: run tasks 1 > 2 > 3 > 4 now |
| code-review | Code PR from feature/<KEY> is open | Create it on GitHub if task 4 only opened the browser |
| testing | Review findings | CHANGES_NEEDED: see HOW-TO-FIX.md (tasks 1 > 12 > 3 > 7) |
| deployment | test_status PASSED (green Actions run) | Failing tests: HOW-TO-FIX.md |
| documentation | Run task 10 (deploy locally) and smoke test | Fix (task 12 > 3 > 7) |
| (end) | Release notes on the branch, Jira summary posted | Then merge the PRs on GitHub |

Tasks
1 Start story (checkout + pull)   2 Implement (/implement)   3 Run tests
4 Commit, push, open PR           5 Fix review (needs gh CLI) 6 Write tests and CI
7 Commit and push                 8 Watch CI (needs gh CLI)   9 Write runbook
10 Deploy locally                 11 Write docs               12 Fix problems (paste)

Before each new story: git checkout main, git pull, git status = clean.
