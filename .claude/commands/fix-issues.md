Fix problems for a Jira story.

Arguments: $ARGUMENTS
(first word = Jira story key, second = path to a text file with the
problems to fix: code review findings and/or failing test output)

1. Read the problems file given in the arguments.
2. Read the design for context:
   git fetch origin
   git show origin/design/<KEY>:docs/design/<KEY>-design.md
3. Follow CLAUDE.md. Fix every BLOCKER and MAJOR finding and every
   failing test. Fix MINOR findings only if the change is small and safe.
   Do not add features.
4. Run all tests and make them pass.
5. Show a table: problem | fix made | file(s). Mark anything not fixed
   and say why.
Do not commit or push; the developer reviews and commits.
Never modify the problems file itself.
