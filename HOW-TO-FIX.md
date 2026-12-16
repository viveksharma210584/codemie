# How to fix code in VS Code (review findings or failing tests)

1. Open VS Code > File > Open Folder > C:\Users\VivekSharma5\repos\codemie
2. Ctrl+Shift+P > Run Task > SDLC 1: Start story > type the key
   (e.g. EPMCDMETST-79951). It switches to feature/<KEY> and pulls.
   Check the bottom-left shows feature/<KEY>.
3. Copy what needs fixing:
   - review: the `findings` from the CodeMie code-review output, or
   - tests: the red error lines from the failed GitHub Actions run (PR > Checks)
4. Ctrl+Shift+P > Run Task > SDLC 12: Fix problems with Claude Code > key.
   Notepad opens: paste what you copied, save (Ctrl+S) and close Notepad.
5. Claude Code starts and fixes the problems. Answer Yes to permission
   questions. Type /diff to review the changes (/rewind undoes them).
   Type /exit when done.
6. Run Task > SDLC 3: Run tests. All must pass (else repeat steps 4-5
   with the failing lines).
7. Run Task > SDLC 7: Commit and push changes > key > message
   "fix review findings" (or "fix failing tests").
8. On GitHub, the PR updates by itself (no new PR). Wait for a green check.
9. In CodeMie, click Continue on the paused step.
