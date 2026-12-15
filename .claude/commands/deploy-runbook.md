Write the local deployment runbook for Jira story $ARGUMENTS.

1. Read the README, requirements and entry point on this branch.
2. Create docs/deploy/$ARGUMENTS-runbook.md with:
   - Prerequisites and versions (Windows 10/11, Python version)
   - Exact commands for Windows from the repo root, without running
     Activate.ps1: python -m venv .venv;
     .venv\Scripts\python.exe -m pip install -r requirements.txt;
     .venv\Scripts\python.exe -m pytest; then start the app
   - Build/package steps only if the story requires packaging
   - Smoke-test checklist mapped to each acceptance criterion
   - Rollback: delete .venv and build output, git checkout main
3. Run the install and test commands to confirm they work.
4. Show the runbook path and the smoke-test checklist.
Do not commit or push; the developer reviews and commits.
