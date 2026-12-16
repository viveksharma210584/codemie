Write the documentation for Jira story $ARGUMENTS.

Base everything on the actual code on this branch and on
docs/dev-brief/$ARGUMENTS.md. Never describe features that are not in
the code. Use plain ASCII.

1. Update README.md (keep useful existing content): what the app does,
   prerequisites, install, run, test.
2. Create docs/user-guide.md: how to use every feature, with expected
   output and the exact error messages from the code.
3. Create docs/release-notes/$ARGUMENTS.md: summary, what changed,
   known limitations, and links to the Jira story and PRs if known.
4. Show the list of files written.
Do not commit or push; the developer reviews and commits.
