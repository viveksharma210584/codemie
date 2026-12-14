# Implementation Plan — EPMCDMETST-79427

## 1. Inputs & Traceability
- Jira issue(s): **EPMCDMETST-79427**
- Source: Jira
- Summary: Desktop calculator (Windows Python) supporting integer addition
- Key scope statements (from Description):
  - Windows desktop app in **Python**
  - Basic UI with buttons **0–9, +, =, C** and display
  - **Exactly two integer operands** addition only
  - No advanced/edge behaviors beyond basic operation
  - Out of scope: other operations, decimals/negatives, keyboard input, chained additions, packaging

## 2. Scope Summary
- **In scope**
  - Build a Windows desktop GUI calculator in Python
  - Input two integers via digit buttons
  - Perform addition with `+` then `=`
  - Clear/reset via `C`
- **Out of scope**
  - Any operation other than addition
  - Decimals, negatives, arbitrary precision handling beyond Python `int`
  - Keyboard input / copy-paste
  - More than two operands (no chaining)
  - Packaging to .exe / installer

## 3. Work Breakdown Structure (WBS)

| Work Item ID | Description | Depends On | Owner/Role | Estimate (S/M/L) | Acceptance Criteria | Trace to Req/Jira |
|---|---|---|---|---|---|---|
| T1 | Define UI layout and interaction states (display behavior, operand1/operand2 entry, operator selected, result shown, clear behavior) aligned to “two integers only” | — | Dev | S | Documented state model: entering first number → press `+` → entering second number → press `=` → show sum; `C` resets to initial | EPMCDMETST-79427 Scope + Clarifications |
| T2 | Create Python GUI skeleton (Tkinter window, display label/entry read-only, button grid placeholders) | T1 | Dev | S | App window launches; display area and button grid visible for digits and operations | EPMCDMETST-79427 UI requirement |
| T3 | Implement digit input handling for integer entry (append digits, handle leading zero simply) | T2 | Dev | S | Clicking 0–9 updates display to build an integer for current operand | EPMCDMETST-79427 “integer” + buttons 0–9 |
| T4 | Implement `+` operator handling (store operand1, set operator, switch input to operand2) | T3 | Dev | S | Pressing `+` after entering first number stores it and prepares for second number entry | EPMCDMETST-79427 “+” and two operands only |
| T5 | Implement `=` evaluation (compute operand1 + operand2 as Python int; display result; reset state for new calculation) | T4 | Dev | S | Pressing `=` after entering second number displays correct integer sum and allows starting a new operation | EPMCDMETST-79427 “=” and addition-only |
| T6 | Implement `C` clear/reset behavior (reset operands/operator/display to initial) | T2 | Dev | S | Pressing `C` at any time returns calculator to initial state (e.g., display `0`) | EPMCDMETST-79427 “C” basic operation |
| T7 | Basic input/flow guards consistent with scope (e.g., ignore `=` if operand2 missing; ignore `+` if operand1 missing) without adding advanced behaviors | T3,T4,T5,T6 | Dev | S | App does not crash on incomplete sequences; behavior remains “basic” (no extra features) | EPMCDMETST-79427 “No special/advanced behaviors” |
| T8 | Add minimal unit tests for core logic (separate pure functions/state transitions from UI where feasible) | T1,T5,T6 | Dev | M | Tests cover: digit entry, plus then equals, clear; all pass locally | Quality support for story |
| T9 | Manual test checklist + lightweight user notes (how to use, limitations per out-of-scope) | T5,T6,T7 | Dev/QA | S | Checklist demonstrates AC coverage; notes explicitly mention only 2-number integer addition | EPMCDMETST-79427 Scope/Out-of-scope |

## 4. Dependencies & Sequencing
- UI/state model must be defined before implementing handlers (T1 → T2/T3/T4/T5).
- `=` depends on `+` flow being implemented (T5 depends on T4).
- Clear can be implemented early but should be validated across states (T6 depends on T2; verified with T7).
- Tests depend on stable core behaviors (T8 after T1/T5/T6).
- Documentation/checklist after functionality is complete (T9).

## 5. Milestones / Phases
- **Phase 1 (Core UX + UI skeleton):** T1, T2
- **Phase 2 (Core calculator behavior):** T3, T4, T5, T6, T7
- **Phase 3 (Quality + validation):** T8, T9

## 6. Estimates (Roll-up)
- Total: **S–M** (mostly small items; testing may push to medium depending on separation of logic from UI)

## 7. Acceptance Criteria Mapping (from Jira description)
- Windows desktop app in Python with basic window UI: **T2**
- Buttons: digits 0–9, `+`, `=`, `C`: **T2 + T3/T4/T5/T6**
- Exactly two integer inputs, addition only: **T3/T4/T5**
- No advanced edge-case behaviors: **T7**
- Out-of-scope items explicitly not implemented (no other ops, decimals, negatives, keyboard, chaining): **T1 + T9**