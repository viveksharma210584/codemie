# Word reverser

A small console program that asks for a sentence and prints its words in reverse order.

## Prerequisites

- Windows 10/11
- Python 3.12 or newer

## Install

```
pip install -r apps/word_reverser/requirements.txt
```

## Run

From the repository root:

```
python apps/word_reverser/app.py
```

## Test

From the repository root:

```
python -m pytest apps/word_reverser/tests
```

## Behavior

1. The program prints `Enter a sentence: ` and waits for input.
2. Leading and trailing whitespace is trimmed. If nothing is left, it prints
   `Error: please enter a sentence.` and asks again.
3. Otherwise the text is split on any whitespace (spaces, tabs), the words are reversed and
   joined with single spaces, and the program prints `Reversed: <text>` and exits with code 0.
4. End of input (Ctrl+Z then Enter on Windows, Ctrl+D elsewhere) or Ctrl+C exits quietly with
   code 0 and no extra output.

Example:

```
Enter a sentence:   hello  big   world
Reversed: world big hello
```

No command-line arguments are supported.
