# Average calculator (console)

A small console program that asks for comma-separated numbers and prints their average with two decimals.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer

## Install

From the repository root:

```
pip install -r requirements.txt
```

The app itself uses only the standard library; `pytest` is needed only for the tests.

## Run

From the repository root:

```
python apps/average_calc/app.py
```

## Test

From the repository root:

```
pytest apps/average_calc
```

## Behavior

1. The program prints the prompt `Enter numbers: ` (with a trailing space) and reads one line.
2. Whitespace around the whole line and around each value is ignored.
3. Integers, decimals written with a dot, negatives and zero are accepted. A single number is allowed.
4. Empty input, empty values (such as `3,,5`) and anything that is not a number are rejected. The program prints exactly:

   ```
   Error: please enter numbers separated by commas.
   ```

   and prompts again. There is no retry limit.
5. For valid input the program prints `Average: <n>` with exactly two decimals (for example `Average: 2.00`) and exits with code 0.
6. Ctrl+C or end of input (Ctrl+Z then Enter on Windows) ends the program quietly with exit code 0.

`nan`, `inf` and numbers with underscores such as `1_000` are treated as invalid.
