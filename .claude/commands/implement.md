Implement Jira story $ARGUMENTS.

1. Read docs/dev-brief/$ARGUMENTS.md. It contains the stack, the files
   to create and PROMPT 1 to PROMPT 4.
2. Follow CLAUDE.md.
3. Carry out PROMPT 1, then PROMPT 2, then PROMPT 3, then PROMPT 4, in
   order. Finish each one fully before starting the next.
4. After each prompt, run the tests and fix failures before moving on.
5. At the end, show a table: acceptance criterion | file(s) | test(s).
Do not commit or push; the developer reviews and commits.
