Implement Jira story $ARGUMENTS.

1. Run: git fetch origin
2. Read the plan and the design from their branches:
   git show origin/plan/$ARGUMENTS:docs/plans/$ARGUMENTS-plan.md
   git show origin/design/$ARGUMENTS:docs/design/$ARGUMENTS-design.md
3. Follow CLAUDE.md and use exactly the stack stated in the design.
4. Implement every task in the plan: project skeleton, core logic with
   validation, user interface, and unit tests for every acceptance
   criterion (tests in tests/).
5. Add requirements.txt (or the stack's equivalent) and a README.md
   with install, run and test steps.
6. Run the tests and fix failures.
7. Show a table: acceptance criterion | file(s) | test(s).
Do not commit or push; the developer reviews and commits.
