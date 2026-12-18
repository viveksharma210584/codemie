# Max Finder

Console app that reads comma-separated whole numbers and prints the largest one.

Requires Python 3.12+ (Windows 10/11). The app itself uses only the standard
library; `pytest` is needed only to run the tests.

## Install

```
pip install -r requirements.txt
```

`requirements.txt` is in the repository root (it contains `pytest`).

## Run

From the repository root:

```
python apps/max_finder/app.py
```

## Input rules

- Prompt: `Enter numbers: `
- Whole numbers separated by commas; whitespace around the input and around each
  value is ignored.
- Negative numbers and zero are allowed; a single number is allowed.
- Empty input, empty values (`3,,5`, `,3`, `3,`), decimals (`1.2`), a plus sign
  (`+1`), scientific notation (`1e3`) and letters are invalid.

On valid input the app prints `Max: <n>` and exits with code 0.
On invalid input it prints
`Error: please enter whole numbers separated by commas.` and asks again.
Ctrl+C or end of input (Ctrl+Z then Enter on Windows) exits quietly with code 0.

## Examples

```
Enter numbers: 3, 8 ,1
Max: 8
```

```
Enter numbers: 3,,5
Error: please enter whole numbers separated by commas.
Enter numbers: -5, 0, -2
Max: 0
```

## Test

From the repository root:

```
pytest apps/max_finder
```
