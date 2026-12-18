# Min finder console app

Asks for comma-separated whole numbers and prints the smallest one.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer

## Install

From the repository root:

```
pip install -r requirements.txt
```

The only dependency is `pytest` (used for tests). The app itself uses the standard library only.

## Run

From the repository root:

```
python apps/min_finder/app.py
```

## Test

From the repository root:

```
python -m pytest tests/test_min_finder_parser.py tests/test_min_finder_cli.py
```

or run everything with `pytest`.

## Behavior

1. The program prints the prompt `Enter numbers: ` and reads one line.
2. Whitespace around the whole input and around each value is ignored.
3. Whole numbers are accepted, including negatives, zero and a leading `+`. A single number is valid.
4. Empty input, decimals (`2.5`), text (`two`), and any empty value (`3,,5`, `1,2,`, `,1,2`) are rejected. The program prints exactly:

   ```
   Error: please enter whole numbers separated by commas.
   ```

   and prompts again. There is no retry limit.
5. For valid input the program prints `Min: <n>` and exits with code 0.
6. Ctrl+C or end of input (Ctrl+Z then Enter on Windows) exits quietly with code 0 and no extra output.

Example:

```
Enter numbers: 3,,5
Error: please enter whole numbers separated by commas.
Enter numbers: 3, 8 ,1
Min: 1
```

## Layout

- `apps/min_finder/app.py` - `parse_numbers()` and the `main()` input loop
- `tests/test_min_finder_parser.py` - parser unit tests
- `tests/test_min_finder_cli.py` - input loop and process tests
- `tests/min_finder_helper.py` - loads `app.py` by path (the repo root also has an `app.py`)
