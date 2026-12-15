# User guide - Text reverser console app

The app asks for one line of text, prints it reversed and exits. This guide covers every behavior the app has. For installation, see the README.

## Start the app

Open a terminal in the repo folder and run:

```
python app.py
```

The app prints this prompt and waits for you to type:

```
Enter text: 
```

The app has no command-line options and no settings.

## Reverse some text

Type any text that contains at least one non-space character and press Enter. The app prints the text reversed, character by character, and exits with code 0.

```
Enter text: hello
Reversed: olleh
```

The app takes the whole line as typed. Spaces and symbols inside the text are reversed like any other character:

```
Enter text: a b!
Reversed: !b a
```

```
Enter text: hello world
Reversed: dlrow olleh
```

A single character is printed unchanged, and a word that reads the same both ways (a palindrome) comes back the same:

```
Enter text: abba
Reversed: abba
```

After the `Reversed:` line the app exits. To reverse more text, start it again.

## Spaces at the start or end

Spaces at the start and end of your text are kept and are reversed too. The app trims whitespace only to decide whether the input is blank (see the next section); it does not trim the text it reverses.

Typing two spaces, `hi`, and two spaces gives:

```
Enter text:   hi  
Reversed:   ih  
```

Here `Reversed: ` is followed by two spaces, then `ih`, then two more spaces. The trailing spaces are easy to miss on screen, so watch the gap after `Reversed:`.

## Empty or blank input

If you press Enter on an empty line, or type only spaces or tabs, the app prints this error and asks again:

```
Error: please enter a word.
```

Example session:

```
Enter text: 
Error: please enter a word.
Enter text:    
Error: please enter a word.
Enter text: ok
Reversed: ko
```

There is no limit on how many times you can enter blank input. The app asks again until you type real text, or until you quit with Ctrl+C.

## Quit without reversing

At the prompt, press Ctrl+C. The app exits right away with no error message, no traceback and no extra output.

```
Enter text: ^C
```

(The `^C` is your terminal echoing the key press. The app itself prints nothing.)

The app handles closed input (end of file) the same way: no message, no traceback, exit code 130. This happens, for example, when the input is piped from an empty source (see "Piped input" below).

## Piped input

You can feed the app from another command. Each input line answers one prompt. The prompt text is still printed, but because piped input is not echoed, the prompt and the result appear on the same line.

PowerShell, with two blank lines before the real text:

```
"`n   `nhello" | python app.py
```

Output:

```
Enter text: Error: please enter a word.
Enter text: Error: please enter a word.
Enter text: Reversed: olleh
```

If the piped input ends before any non-blank line is read, the app exits quietly with code 130:

```
"" | python app.py
```

Output (one empty line is sent, so the app prints the error once, then reaches the end of the input):

```
Enter text: Error: please enter a word.
Enter text: 
```

## Messages

These are the only texts the app prints.

| Text | When |
|------|------|
| `Enter text: ` | Every time it waits for input. It has a trailing space and no newline. |
| `Error: please enter a word.` | The input was empty or only whitespace. |
| `Reversed: <text>` | The input had real text. `<text>` is the original line, reversed. |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Text was reversed and printed. |
| 130 | You pressed Ctrl+C at the prompt, or the input was closed. Nothing was printed for this. |

In PowerShell, read the code with `$LASTEXITCODE` right after the app exits. In cmd, use `echo %ERRORLEVEL%`.

## Things to know

- The app reverses one Unicode character (code point) at a time. Text that is built from several code points, such as an accented letter written as a base letter plus a combining accent, or some emoji, can look wrong after reversal because the parts are separated.
- Only one line is handled per run.
