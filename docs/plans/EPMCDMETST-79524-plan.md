# Implementation Plan (EPMCDMETST-79524)

## Inputs & Traceability
- **Jira issue:** EPMCDMETST-79524 — *Python console greeter app with validation, tests, and README*
- **Authoritative requirements source:** Jira Description (Background/Scope/Proposed Repo Structure/Clarifications)
- **Key requirement bullets (trace):**
  - Run via `python app.py` (Scope)
  - Trim whitespace; reject empty-after-trim (Scope)
  - Output exactly `Hello, <name>!` using trimmed name (Scope)
  - Error exactly `Error: name is required.` then re-prompt; no retry limit (Scope)
  - Ctrl+C exits quietly (Scope)
  - Unit tests with pytest for pure functions (Scope)
  - README with run/test steps; requirements.txt contains pytest (Scope)
  - Repo structure: `app.py`, `greeter.py`, `tests/test_greeter.py`, `requirements.txt`, `README.md` (Proposed Repo Structure)

## Scope Summary
- **In scope:** minimal console greeter app + validation, pure functions, pytest tests, README, requirements.txt.
- **Out of scope:** GUI, database, packaging/installer, logging, i18n.

## Assumptions (from Jira)
- Prompt text is flexible and not asserted in unit tests; tests focus on `validate()` / `greet()`.

---

## Work Breakdown Structure (Tasks, Estimates, Dependencies)

> Estimates use **S/M/L** (Small ~0.5 day, Medium ~1 day, Large ~2+ days) to avoid false precision.

| Work Item ID | Description | Depends On | Estimate | Acceptance Criteria | Trace to Jira |
|---|---|---:|---:|---|---|
| T1 | Define module API in `greeter.py`: `validate(name)` and `greet(name)` function signatures and docstrings | — | S | `validate()` and `greet()` exist with clear behavior documented | Scope; Proposed Repo Structure |
| T2 | Implement `validate(name)` trimming + empty-after-trim rejection | T1 | S | Returns trimmed name (or structured result) such that whitespace-only is invalid and non-empty-after-trim is valid | Scope: “trim whitespace; reject empty-after-trim” |
| T3 | Implement `greet(name)` formatting using trimmed name, exact output string | T1, T2 | S | `greet(" Alice ")` -> `Hello, Alice!` exactly | Scope: exact `Hello, <name>!` |
| T4 | Implement `app.py` console loop: prompt, read input, validate, print greeting or error, repeat | T2, T3 | M | Running `python app.py` prompts user; invalid input prints exact error and re-prompts; valid prints exact greeting and exits | Scope: runnable, re-prompt behavior, exact strings |
| T5 | Handle Ctrl+C “quietly” in `app.py` (KeyboardInterrupt) | T4 | S | Ctrl+C exits without stack trace; no additional output beyond terminal behavior | Scope: “Ctrl+C exits quietly” |
| T6 | Create pytest unit tests for `validate()` (valid/invalid cases, trimming) in `tests/test_greeter.py` | T2 | S | Tests cover: empty string, spaces-only, leading/trailing spaces, symbols/digits accepted, returns/behavior consistent | Scope: “Unit tests using pytest for pure functions” |
| T7 | Create pytest unit tests for `greet()` output formatting | T3 | S | Tests assert exact string `Hello, <trimmed>!` | Scope: exact output |
| T8 | Add `requirements.txt` with `pytest` | — | S | `pip install -r requirements.txt` installs pytest | Scope: requirements.txt contains pytest |
| T9 | Add `README.md` with run + test steps (Windows 10/11, Python 3.12+) | T4, T8 | S | README includes: prerequisites, install steps, `python app.py`, `pytest -q` (or equivalent) | Scope: README run/test steps; Q&A Python 3.12+ |
| T10 | Smoke check locally: run app manually; run pytest suite clean | T4, T5, T6, T7, T8 | S | Manual run matches behavior; `pytest` passes | Scope: overall completion |

---

## Dependency Sequencing (Critical Path)
1. **Pure logic first:** T1 → T2 → T3  
2. **Console loop:** T4 → T5  
3. **Tests:** T6 + T7 (after logic)  
4. **Docs & setup:** T8 + T9  
5. **Final verification:** T10

---

## Milestones / Phases
- **Phase 1 (Core logic):** T1–T3
- **Phase 2 (Console app behavior):** T4–T5
- **Phase 3 (Testing + docs):** T6–T9
- **Phase 4 (Verification):** T10

---

## Notes on Acceptance Coverage
- Exact output strings to be asserted:
  - Greeting: `Hello, <name>!` (trimmed)
  - Error: `Error: name is required.`
- Unit tests focus only on **pure functions** per story; console I/O loop validated via smoke check (unless team later chooses to add I/O tests).