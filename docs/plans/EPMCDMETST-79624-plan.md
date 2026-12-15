# Implementation Plan - EPMCDMETST-79624

## 1. Inputs & Traceability (Jira key, summary)
- Jira: EPMCDMETST-79624
- Summary: Python console app to count words in a user-entered sentence (with pytest + README)
- Source of truth: Jira description, acceptance criteria (AC-01..AC-07), clarifications (Q-001..Q-005), assumptions (A1..A3).

## 2. Scope Summary (in scope / out of scope)
In scope:
- Python 3.12+ console app runnable on Windows 10/11 using `python app.py`. (Req)
- Prompt for sentence on stdin; validate non-empty and not whitespace-only; on invalid print exact error and re-prompt with no retry limit. (AC-03, AC-04)
- Word counting by splitting on any whitespace (multiple spaces treated as one separator). (AC-01, AC-02)
- Print exactly `Word count: <n>` then exit. (AC-01, AC-02)
- Ctrl+C exits quietly (no traceback / no additional messages). (AC-05)
- Repo structure and artifacts: `app.py`, `counter.py`, `tests/test_counter.py`, `requirements.txt` (pytest), `README.md`. (AC-06, AC-07)

Out of scope:
- GUI, database, packaging/distribution, file-based input, languages without spaces. (Req)

## 3. Decisions (from Clarifications) and Assumptions
Decisions from clarifications:
- Python version: Windows 10/11, Python 3.12+. (Q-001)
- Word rule: split on any whitespace; multiple spaces count as one separator; punctuation is not removed (e.g., `Hi, there` = 2). (Q-002)
- Output: exactly `Word count: <n>` then exit after valid input. (Clarification)
- Error: exactly `Error: please enter a sentence.` then ask again; no retry limit; Ctrl+C exits quietly. (Clarification)
- Tests focus on `count_words` and `is_blank` behaviors in `tests/test_counter.py`. (Q-005)
- Prompt text: not specified; only error and final output strings are specified. (Q-004)

Assumptions (from Jira):
- A1: Prompt text can be any value (or omitted) as long as it does not alter required exact error and final output lines.
- A2: Implement `count_words` using Python whitespace split semantics (e.g., `text.split()`), meaning tabs/newlines are separators.
- A3: "Ctrl+C exits quietly" means no traceback is printed; non-zero exit code is acceptable.

## 4. Work Breakdown Structure
| ID | Task | Depends On | Estimate (S/M/L) | Covers AC |
|----|------|------------|------------------|-----------|
| T-01 | Create `counter.py` with `is_blank(text)` and `count_words(text)` using whitespace splitting; keep behavior deterministic and documented | None | S | AC-01, AC-02, AC-03, AC-04 |
| T-02 | Create `app.py` interactive loop: prompt, validate via `is_blank`, print exact error and re-prompt, print exact `Word count: <n>` and exit; handle KeyboardInterrupt to exit quietly | T-01 | M | AC-01, AC-02, AC-03, AC-04, AC-05 |
| T-03 | Add pytest unit tests in `tests/test_counter.py` covering: typical sentence, punctuation preserved, multiple spaces, tabs/newlines, empty string, whitespace-only; ensure tests assert exact counts and blank detection | T-01 | M | AC-06 (and supports AC-01..AC-04) |
| T-04 | Add `requirements.txt` with pytest version pin/range compatible with Python 3.12 | None | S | AC-07 |
| T-05 | Write `README.md` with setup and run instructions: create venv (optional), install requirements, run app and pytest; include examples and expected exact output strings | T-02, T-03, T-04 | S | AC-07 |
| T-06 | Verify locally/CI: `python app.py` manual smoke test (valid/invalid/Ctrl+C) and `pytest` green; ensure output strings match exactly | T-02, T-03 | S | AC-01..AC-06 |

## 5. Build Order
1. T-01 counter utilities (core logic).
2. T-03 unit tests for core logic.
3. T-02 console app loop (uses core logic).
4. T-04 requirements.txt.
5. T-05 README.
6. T-06 final verification.

## 6. Quality & Definition of Done (tests per AC, review, CI green)
- AC-01/AC-02: Unit tests assert `count_words("Hi, there") == 2` and `count_words("a   b") == 2`; manual run prints exactly `Word count: <n>`.
- AC-03/AC-04: Unit tests assert `is_blank("")` and `is_blank("   ")` are true; manual run confirms exact error line and re-prompt.
- AC-05: Manual test: while waiting for input, Ctrl+C causes clean termination without traceback and without extra output.
- AC-06: `pytest` passes; tests cover both `count_words` and `is_blank` for empty, whitespace-only, and typical sentences.
- AC-07: `README.md` and `requirements.txt` present and accurate; following README yields successful `python app.py` and `pytest`.
- Definition of done: code review completed; CI (if configured) is green; no changes outside specified files; deterministic output strings maintained.

## 7. Risks & Mitigations
- Risk: Output string mismatch (extra whitespace/newlines/prompt text captured in tests).
  - Mitigation: Keep error and result output in dedicated `print()` calls matching exact strings; avoid printing additional lines.
- Risk: Word splitting differences if using `split(" ")` vs `split()`.
  - Mitigation: Use `split()` to satisfy "any whitespace" requirement and multiple-space collapsing.
- Risk: Ctrl+C behavior prints traceback by default.
  - Mitigation: Wrap input loop in `try/except KeyboardInterrupt` and exit immediately without printing.
- Risk: Windows console newline differences.
  - Mitigation: Rely on Python `print()` default newline; tests target pure functions; avoid asserting console line endings.

## 8. Handoff to Design/Development (what to build, key decisions, open questions, recommended order)
What to build:
- `counter.py`: implement `is_blank(text)` (true for None? if not needed, handle strings only) and `count_words(text)` using `text.split()`.
- `app.py`: loop until non-blank input; on blank print exactly `Error: please enter a sentence.` and continue; on valid input compute count and print exactly `Word count: <n>` then exit; catch KeyboardInterrupt and terminate quietly.
- `tests/test_counter.py`: pytest tests for `is_blank` and `count_words` for empty/whitespace-only and typical cases including multiple spaces and punctuation.
- `requirements.txt`: include pytest.
- `README.md`: instructions for install/run/test.

Key decisions to follow:
- Split on any whitespace via `split()`; punctuation is not removed.
- Do not add extra output beyond the required error and final result line; prompt text is allowed but should be minimal.

Open questions:
- None (prompt text is intentionally unspecified; choose a simple prompt).

Recommended order:
- Implement counter utilities first, then tests, then console loop, then docs, then final verification.
