# Sum Numbers (EPMCDMETST-80999)

Console app that asks for comma-separated whole numbers and prints their sum.

## Requirements

- Python 3.12+
- pytest (only for running the tests)

## Install

From the repository root:

```
python -m pip install -r requirements.txt
```

## Run

From the repository root:

```
python apps/sum_numbers/app.py
```

The app prompts with `Enter numbers: `, prints `Sum: <n>` for valid input and exits.
Empty or invalid input prints `Error: please enter whole numbers separated by commas.`
and prompts again.

Examples:

```
Enter numbers: 1,2,3
Sum: 6
```

```
Enter numbers:   3, 8  
Sum: 11
```

```
Enter numbers: 1,2.5,3
Error: please enter whole numbers separated by commas.
Enter numbers: -3,+5,10
Sum: 12
```

Rules: whitespace around the input and each item is ignored; signed integers
(`-3`, `+5`) are accepted; empty items (`1,,2`, `1,2,`, `,1`) and non-integers
(`2.5`, `1e3`) are rejected. Ctrl+C / EOF ends the program with default Python behavior.

## Test

From the repository root:

```
python -m pytest apps/sum_numbers -v
```
