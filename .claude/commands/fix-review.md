Fix the code review findings for Jira story $ARGUMENTS.

1. Find the open PR for branch feature/$ARGUMENTS:
   gh pr view feature/$ARGUMENTS --json number,url,reviews,comments
2. Read the line comments too:
   gh api repos/viveksharma210584/codemie/pulls/<number>/comments
3. List every finding (BLOCKER, MAJOR, MINOR) with its file and line.
4. Fix all BLOCKER and MAJOR findings, and MINOR ones where the fix is
   small and safe. Follow CLAUDE.md and docs/dev-brief/$ARGUMENTS.md.
5. Run the tests and fix failures.
6. Show a table: finding | fix made | file(s). Mark any finding you did
   not fix and say why.
Do not commit or push; the developer reviews and commits.
