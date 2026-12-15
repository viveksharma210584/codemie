# Implementation Plan — EPMCDMETST-79522

## 1. Inputs & Traceability
- **Jira issue:** EPMCDMETST-79522 — “Windows Tkinter temperature converter (C↔F) with validation, tests, README”
- **Requirements source:** Jira description (Scope / Out of scope / Implementation notes / Clarifications)

## 2. Scope Summary
### In scope
- Python **3.12+** Tkinter GUI app for **Windows 10/11 (64-bit)**
- Input supports **negative** and **decimal** values; **trim spaces** before parsing
- Conversion direction selection: **Celsius → Fahrenheit** or **Fahrenheit → Celsius**
- Convert button produces **rounded (2 decimals)** result
- **Robust validation**: empty or non-numeric input must show **clear inline error** and must not crash
- Inline messaging: result label under Convert; errors shown in same label **in red**
- No database
- **pytest unit tests** for the conversion logic
- README with **install / run / test** steps
- Suggested structure: `app.py`, `converter.py`, `tests/test_converter.py`, `requirements.txt` (pytest only), `README.md`

### Out of scope
- Packaging/distribution (e.g., PyInstaller)
- Database/storage

## 3. Work Breakdown Structure (WBS)

> Estimates are **S/M/L** (Small ~0.5 day, Medium ~1 day, Large ~2+ days) to avoid false precision.

| Work Item ID | Description | Depends On | Owner/Role | Estimate (S/M/L) | Acceptance Criteria | Trace to Req/Jira |
|---|---|---|---|---|---|---|
| T1 | Define conversion API in `converter.py`: `c_to_f(c)`, `f_to_c(f)` returning floats; ensure correct formulas | — | Dev | S | Functions implement F = C*9/5 + 32 and C = (F-32)*5/9 | Scope: “conversion logic”, unit tests |
| T2 | Implement parsing/validation helper in `converter.py` (e.g., `parse_temperature(text) -> float`): trim spaces; reject empty; reject commas; reject non-numeric; raise/return structured error | — | Dev | S | `" 36.6 "` parses; `""`, `"abc"`, `"12,3"` are invalid and produce a clear error path | Scope: “Trim spaces”, “comma invalid”, “robust validation” |
| T3 | Create Tkinter UI in `app.py`: input Entry, direction selector (radio buttons), Convert button, output label below button | T1, T2 | Dev | M | UI shows expected controls; initial state sensible (e.g., default direction) | Scope: Tkinter GUI; inline label location |
| T4 | Wire UI behavior: on Convert click, read input, validate, compute, and render result with **2 decimal rounding** and correct unit symbol; update same label with error in **red** without crashing | T3 | Dev | M | Valid input shows e.g. `Result: 98.60 °F` or `Result: 37.00 °C`; invalid input shows `Please enter a number.` (or equivalent) in red; app remains responsive | Scope: rounding; inline errors; must not crash |
| T5 | Add basic UX polish (optional but within scope): clear error color back to normal on success; handle Enter key to trigger Convert; set window title | T4 | Dev | S | After success, label is non-red; Enter triggers conversion | Supports usability; still within UI scope |
| T6 | Write pytest unit tests in `tests/test_converter.py` for conversion functions and parsing/validation | T1, T2 | Dev | M | Tests cover: typical values (0C→32F), negative (-40C↔-40F), decimals, rounding strategy (if applied in UI only), invalid parsing (`""`, `"abc"`, `"12,3"`) | Scope: “Unit tests using pytest for conversion logic”; validation rules |
| T7 | Add `requirements.txt` with `pytest` only; ensure `pytest` invocation works | T6 | Dev | S | `pip install -r requirements.txt` installs pytest; `pytest` runs | Implementation notes |
| T8 | Create `README.md` with install/run/test steps (Windows-focused, Python 3.12+) | T3, T6, T7 | Dev | S | README includes: prerequisites, venv setup, `python app.py`, `pytest` | Scope: README required |
| T9 | Smoke test on Windows assumptions: run app, verify invalid inputs do not crash; verify direction switching | T4, T6, T8 | Dev/QA | S | Manual checklist passes for the acceptance behaviors | “Must not crash”; full workflow |

## 4. Dependencies / Sequencing
1. **Core logic first:** T1 + T2  
2. **UI scaffold:** T3  
3. **Behavior wiring & formatting:** T4 → T5  
4. **Tests & tooling:** T6 → T7  
5. **Docs:** T8  
6. **Final smoke:** T9

## 5. Milestones / Phases
- **Phase 1 — Core logic ready:** T1–T2
- **Phase 2 — Functional UI:** T3–T4 (converter usable end-to-end)
- **Phase 3 — Quality & docs:** T5–T8
- **Phase 4 — Verification:** T9

## 6. Quality & DoD Alignment
- **Testing:** pytest unit tests for conversion + parsing/validation (including edge cases: negative, decimals, invalid strings, comma)
- **Stability:** UI event handler must catch validation errors and render message; no uncaught exceptions on Convert
- **Style:** PEP 8 conformance (per Jira notes)
- **Observability:** Not required (simple desktop utility); optional basic logging is not requested
- **Rollback/Recovery:** Not applicable (no persistence, no deployment packaging)

## 7. Risks & Mitigations
- **R1: Ambiguity in rounding responsibility (logic vs UI).**  
  *Mitigation:* Keep conversion functions returning raw floats; apply 2-decimal formatting at UI output layer (still unit-test the numeric outputs; optionally test formatting separately if implemented as a helper).
- **R2: Tkinter input parsing edge cases (spaces, locale commas).**  
  *Mitigation:* Centralize parsing in `parse_temperature` and explicitly reject comma-containing inputs per Jira clarification.