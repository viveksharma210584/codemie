# User guide - Uppercase sentence console app

This guide covers every feature of the app. All behavior below comes from `app.py` and `upper.py`
and is checked by the tests in `tests/`.

## What the app does

You type one sentence. The app prints it in upper case and exits.
If you type nothing (or only spaces), it shows an error and waits for you to try again.

## Before you start

You need Windows 10/11 and Python 3.12 or newer. See `README.md` for install steps.
Open PowerShell in the repo root.

## Start the app

```
python app.py
```

If you use the virtual environment from the README:

```
.venv\Scripts\python.exe app.py
```

The app prints no prompt. The cursor waits on an empty line. This is normal: type your sentence and press Enter.

## Feature 1 - Convert a sentence to upper case

Type a sentence and press Enter. The app prints `Upper: ` followed by the sentence in upper case, then exits.

Input and output:

```
hello world
Upper: HELLO WORLD
```

After this the app has finished and your PowerShell prompt returns. Start the app again to convert another sentence.

## Feature 2 - Whitespace is trimmed

Whitespace at the start and end of the line (spaces, tabs and other characters that Python treats as whitespace,
such as a non-breaking space) is removed before the text is converted.

```
   hello world   
Upper: HELLO WORLD
```

There are no extra spaces in the output.

## Feature 3 - Inner spaces, digits and symbols are kept

Only the letters change. Everything else between the first and last character stays as typed.

```
a 1! b
Upper: A 1! B
```

```
a   b
Upper: A   B
```

Letters are converted with Python's standard upper-casing, so some non-English letters can change length.
For example, the German letter that looks like a "B" with a tail (sharp s) becomes `SS`.

## Feature 4 - Empty input shows an error and asks again

If the line is empty, or contains only whitespace (spaces, tabs and similar), the app prints exactly this message:

```
Error: please enter a sentence.
```

It then waits for another line. The app does not exit. There is no limit on the number of attempts.

Example session. The first line you type is three spaces, the second is just Enter:

```
   
Error: please enter a sentence.

Error: please enter a sentence.
hello world
Upper: HELLO WORLD
```

## Feature 5 - Quit with Ctrl+C

Press Ctrl+C at any time while the app is waiting. The app exits quietly:

- no traceback
- no message
- nothing is printed

If you already saw an error message, only that message stays on screen.

## Feature 6 - Closed input

If the input ends (end of file), the app exits quietly, exactly like Ctrl+C.

- In an interactive console on Windows, press Ctrl+Z and then Enter.
- When input is piped from another command and runs out, the app also exits with no output.

Example with piped input. Here a blank line is followed by a sentence:

```
"   `nhello world`n" | python app.py
```

Output:

```
Error: please enter a sentence.
Upper: HELLO WORLD
```

Example with no input at all. Nothing is printed and the exit code is 0.
Use `$null` here: in PowerShell, `"" | python app.py` sends one blank line, so it prints the error message.

```
$null | python app.py
```

## Messages reference

| Situation | What the app prints |
|-----------|---------------------|
| Non-blank sentence | `Upper: <TEXT>` |
| Empty or whitespace-only line | `Error: please enter a sentence.` |
| Ctrl+C or end of input | nothing |

The app ends with exit code 0 in all of these cases.

## Troubleshooting

- **The app seems to hang.** It is waiting for your sentence. It prints no prompt. Type a line and press Enter, or press Ctrl+C to quit.
- **`python` is not recognized.** Install Python 3.12 or newer and make sure it is on `PATH`, or use `.venv\Scripts\python.exe`.
- **`pytest` is not recognized.** Run `pip install -r requirements.txt` first, or use `.venv\Scripts\python.exe -m pytest`.

## Running the tests

```
pytest
```

Expected: `18 passed`.
