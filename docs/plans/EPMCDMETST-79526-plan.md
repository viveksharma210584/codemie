# Implementation Plan (EPMCDMETST-79526)

## 1. Inputs & Traceability
- Jira issue(s): **EPMCDMETST-79526**
- Story source: **JIRA**
- References: Jira description section **Behavior**, **Structure**, **Out of scope**, **Acceptance Criteria**, and embedded **Clarifications (Q&A)**.

## 2. Scope Summary
- In scope:
  - Python 3.12+ Windows console program (`python app.py`) that:
    - prompts for input, trims whitespace
    - accepts whole numbers (negative integers + zero)
    - rejects empty input, decimals, non-numeric text
    - prints exactly `Error: please enter a whole number.` and retries forever on invalid input
    - prints exactly `Even` or `Odd` on its own line and exits on valid input
    - exits quietly on Ctrl+C (no traceback)
  - Modules/files: `app.py`, `parity.py` with `parse_int(text)` and `parity(n)`, `tests/test_parity.py` (pytest), `requirements.txt` (pytest), `README.md` (run/test steps)
- Out of scope:
  - GUI, database, packaging, logging, and any checks beyond parity

## 3. Decisions & Q&A Summary
- From Jira Clarifications:
  - App ends after printing result; errors retry with no limit; Ctrl+C exits quietly.
  - Accept negatives and zero; trim spaces; invalid: empty, decimals, non-numeric.
  - Output/error strings must match exactly.
  - Python 3.12+, run with `python app.py`, include `requirements.txt` with `pytest`.
- Jira-stated assumption:
  - Leading `+` will be treated as valid after trimming (since `int()` accepts it).

## 4. Work Breakdown Structure (WBS)

| Work Item ID | Description | Depends On | Owner/Role | Estimate (S/M/L) | Acceptance Criteria | Trace to Req/Jira |
|---|---|---|---|---|---|---|
| W1 | Confirm project skeleton / file layout: create `app.py`, `parity.py`, `tests/`, `requirements.txt`, `README.md` | — | Dev | S | Repo contains required files/paths | Structure section + AC “repository contains …” |
| W2 | Implement `parity.py`: `parity(n)` returns `"Even"`/`"Odd"` for integer n (including negatives, zero) | W1 | Dev | S | `parity(2)=="Even"`, `parity(-3)=="Odd"`, `parity(0)=="Even"` | Behavior + AC examples |
| W3 | Implement `parity.py`: `parse_int(text)` that trims whitespace and validates whole-number input (reject empty, decimals, non-numeric); returns int or raises/returns sentinel | W1 | Dev | M | `"   0  "` parses to 0; `""`, `"3.5"`, `"abc"` are invalid; optionally `"+7"` valid per Jira assumption | Behavior + AC invalid cases + assumption |
| W4 | Implement `app.py` loop: prompt (any wording), call `parse_int`, on invalid print exact error and retry, on valid print exact parity and exit | W2, W3 | Dev | M | Produces exact output lines per AC; terminates after valid input | Behavior + AC success/invalid flows |
| W5 | Handle Ctrl+C: catch `KeyboardInterrupt` and exit quietly (no traceback) | W4 | Dev | S | Ctrl+C causes clean termination without stack trace | Behavior + AC Ctrl+C |
| W6 | Unit tests for `parity(n)` (positive, negative, zero) | W2 | Dev | S | `pytest` passes; covers even/odd/zero/negative | AC requires tests cover parity() |
| W7 | Unit tests for `parse_int(text)` (trim, valid ints, invalid empty/decimal/non-numeric, optional `+` case) | W3 | Dev | M | `pytest` passes; covers validation rules and trimming | AC requires tests cover parse_int() |
| W8 | Console behavior tests (optional but recommended): test main loop by simulating stdin/stdout (e.g., `monkeypatch` + `capsys`) for invalid→retry→valid, and validate exact printed strings | W4, W5 | Dev | M | Demonstrates exact output and retry behavior; no traceback on Ctrl+C | Behavior + AC end-to-end behaviors |
| W9 | Add `requirements.txt` with `pytest` | W1 | Dev | S | `pip install -r requirements.txt` installs pytest | Structure + AC dependencies |
| W10 | Write `README.md`: prerequisites (Python 3.12+), install deps, run (`python app.py`), test (`pytest`) | W1, W9 | Dev | S | Clear steps to run and test; matches story constraints | Structure + AC README requirement |

**Estimate scale:** S (~0.5–1h), M (~1–3h), L (~3–6h). No L items expected.

## 5. Milestones / Phases
- Phase 1 — Core logic (W1–W3)
- Phase 2 — CLI behavior + Ctrl+C handling (W4–W5)
- Phase 3 — Tests (W6–W8)
- Phase 4 — Documentation + dependency file (W9–W10)

## 6. Quality & DoD Alignment
- Testing:
  - `pytest` unit tests for `parse_int()` and `parity()` (required)
  - Recommended: one or more CLI-loop tests to ensure exact stdout and retry loop
- Security:
  - N/A (no external I/O besides stdin/stdout; no network/files)
- Observability:
  - No logging per out-of-scope; rely on exact stdout strings only
- Rollback/Recovery readiness:
  - N/A (no persistent state)

## 7. Risks & Mitigations
- R1: Output string mismatch (extra whitespace/newline, different casing) breaks acceptance.
  - Mitigation: assert exact stdout lines in tests; keep output constants centralized.
- R2: Ambiguity around leading `+` handling.
  - Mitigation: follow Jira assumption (treat `+7` as valid); include a unit test reflecting this.

## 8. PR Plan
- Not applicable (per instruction: do not use Git).
