Write automated tests and CI for Jira story $ARGUMENTS.

1. Read docs/dev-brief/$ARGUMENTS.md and the code on this branch to
   find the stack and every acceptance criterion.
2. Choose the framework that fits the stack:
   - Python: pytest (desktop UI smoke tests may use pywinauto, marked
     @pytest.mark.ui)
   - Web front end: Playwright
   - Java: JUnit 5 (or TestNG if the repo already uses it), Selenium
     for web UI
3. Write tests in tests/ so every acceptance criterion has at least
   one test, plus negative and edge cases. Name tests after the
   criterion they cover.
4. Create .github/workflows/tests.yml that runs on push and
   pull_request, on windows-latest for Windows desktop apps, installs
   dependencies and runs the tests. For Python use
   actions/setup-python with python-version "3.12". Skip tests marked
   "ui" in CI.
5. Run the tests locally and fix failures in the tests (do not change
   application code unless a test reveals a real bug; then list it).
6. Show a table: acceptance criterion | test name | file.
Do not commit or push; the developer reviews and commits.
