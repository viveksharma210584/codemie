# Title case

A small console program that asks for a sentence and prints it in title case.

## Prerequisites

- Python 3.12 or newer

## Install

The app itself has no dependencies. To run the tests, install pytest:

```
pip install -r apps/title_case/requirements.txt
```

## Run

From the repository root:

```
python apps/title_case/app.py
```

## Test

From the repository root:

```
python -m pytest tests/test_title_case_app.py
```

## Behavior

1. The program prints `Enter a sentence: ` and waits for input.
2. If the input is empty or only whitespace, it prints `Error: please enter a sentence.`
   and asks again, until a non-empty sentence is entered.
3. Otherwise it converts the sentence with Python's `str.title()`, prints
   `Title: <text>` and exits.

Punctuation and numbers are kept as typed; the casing around them follows `str.title()`.

Example:

```
Enter a sentence:
Error: please enter a sentence.
Enter a sentence: hello world
Title: Hello World
```
