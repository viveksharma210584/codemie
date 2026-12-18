# Even / Odd

A small console program that reads a whole number and prints `Even` or `Odd`.

## Prerequisites

- Python 3.12 or newer (Windows 10/11)

## Install

The app itself has no dependencies. To run the tests, install pytest:

```
pip install -r apps/even_odd/requirements.txt
```

## Run

From the repository root:

```
python apps/even_odd/app.py
```

## Test

From the repository root:

```
python -m pytest tests/test_even_odd.py
```

Running `pytest` with no arguments from the repository root also picks these tests up.

## Behavior

1. The program waits for a line of input (it shows no prompt text).
2. If the input is empty, whitespace only, or not a whole number, it prints
   `Error: please enter a whole number.` and waits again.
3. For a valid whole number it prints `Even` or `Odd` on its own line and exits.

Accepted input: optional surrounding whitespace, an optional leading `+` or `-`, then
one or more digits (`2`, `  2  `, `+3`, `-4`, `007`). `0` is Even.

Rejected input: empty text, decimals (`3.0`), scientific notation (`1e3`), text (`abc`),
embedded spaces (`1 2`) and repeated signs (`--1`, `+-1`).

Example:

```
3.0
Error: please enter a whole number.
abc
Error: please enter a whole number.
3
Odd
```
