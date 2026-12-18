import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"

_spec = importlib.util.spec_from_file_location("word_reverser_app", APP_PATH)
word_reverser = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(word_reverser)


def feed_inputs(monkeypatch, values):
    prompts = []
    it = iter(values)

    def fake_input(prompt=""):
        prompts.append(prompt)
        try:
            value = next(it)
        except StopIteration:
            pytest.fail("app asked for more input than the test supplied")
        if isinstance(value, BaseException) or (
            isinstance(value, type) and issubclass(value, BaseException)
        ):
            raise value
        return value

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


def run_cli(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=30,
    )


# AC-01: prompt is exactly "Enter a sentence: "
def test_ac01_prompt_constant_is_exact():
    assert word_reverser.PROMPT == "Enter a sentence: "


def test_ac01_input_called_with_exact_prompt(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["one two"])
    word_reverser.main()
    assert prompts == ["Enter a sentence: "]


def test_ac01_prompt_shown_on_every_attempt(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["", "   ", "a b"])
    word_reverser.main()
    assert prompts == ["Enter a sentence: "] * 3


def test_ac01_prompt_written_to_stdout_in_real_process():
    result = run_cli("a b\n")
    assert result.stdout.startswith("Enter a sentence: ")


# AC-02: split on any whitespace, reverse, join with single spaces, exit 0
def test_ac02_reverse_words_normalizes_whitespace():
    assert word_reverser.reverse_words("hello  big\tworld") == "world big hello"


def test_ac02_single_word_unchanged():
    assert word_reverser.reverse_words("hello") == "hello"


def test_ac02_newlines_treated_as_whitespace():
    assert word_reverser.reverse_words("a\nb\r\nc") == "c b a"


def test_ac02_main_prints_exact_output_and_returns_zero(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["hello  big\tworld"])
    code = word_reverser.main()
    assert code == 0
    assert capsys.readouterr().out == "Reversed: world big hello\n"


def test_ac02_real_process_exit_code_zero():
    result = run_cli("hello  big\tworld\n")
    assert result.returncode == 0
    assert result.stdout == "Enter a sentence: Reversed: world big hello\n"


# AC-03: outer whitespace is trimmed
def test_ac03_reverse_words_trims_outer_whitespace():
    assert word_reverser.reverse_words("  one two  ") == "two one"


def test_ac03_main_output_has_no_extra_spaces(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["  one two  "])
    word_reverser.main()
    assert capsys.readouterr().out == "Reversed: two one\n"


# AC-04: empty / whitespace-only input prints error and re-prompts
@pytest.mark.parametrize("blank", ["", "   ", "\t", " \t  "])
def test_ac04_blank_input_is_invalid(blank):
    assert word_reverser.is_invalid_sentence(blank) is True


def test_ac04_non_blank_input_is_valid():
    assert word_reverser.is_invalid_sentence("  x ") is False


def test_ac04_error_printed_once_then_result(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["   ", "one two"])
    code = word_reverser.main()
    assert code == 0
    assert len(prompts) == 2
    assert capsys.readouterr().out == (
        "Error: please enter a sentence.\nReversed: two one\n"
    )


def test_ac04_repeated_blanks_each_print_error(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["", "  ", "\t", "ok"])
    word_reverser.main()
    out = capsys.readouterr().out
    assert out.count("Error: please enter a sentence.\n") == 3
    assert out.endswith("Reversed: ok\n")
    assert len(prompts) == 4


def test_ac04_real_process_retries_on_empty_line():
    result = run_cli("\n   \nhello world\n")
    assert result.returncode == 0
    assert result.stdout == (
        "Enter a sentence: Error: please enter a sentence.\n"
        "Enter a sentence: Error: please enter a sentence.\n"
        "Enter a sentence: Reversed: world hello\n"
    )


# AC-05: EOF exits quietly with code 0
def test_ac05_eof_returns_zero_with_no_output(monkeypatch, capsys):
    feed_inputs(monkeypatch, [EOFError])
    assert word_reverser.main() == 0
    assert capsys.readouterr().out == ""


def test_ac05_eof_after_invalid_attempt_prints_no_extra_error(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["  ", EOFError])
    assert word_reverser.main() == 0
    assert capsys.readouterr().out == "Error: please enter a sentence.\n"


def test_ac05_real_process_eof_exit_zero_no_traceback():
    result = run_cli("")
    assert result.returncode == 0
    assert result.stdout == "Enter a sentence: "
    assert result.stderr == ""


# AC-06: Ctrl+C exits quietly with code 0
def test_ac06_keyboard_interrupt_returns_zero_with_no_output(monkeypatch, capsys):
    feed_inputs(monkeypatch, [KeyboardInterrupt])
    assert word_reverser.main() == 0
    assert capsys.readouterr().out == ""


def test_ac06_keyboard_interrupt_after_invalid_attempt(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["", KeyboardInterrupt])
    assert word_reverser.main() == 0
    assert capsys.readouterr().out == "Error: please enter a sentence.\n"


# AC-07: pytest tests exist covering the behaviors above
def test_ac07_app_exposes_testable_api():
    assert callable(word_reverser.reverse_words)
    assert callable(word_reverser.is_invalid_sentence)
    assert callable(word_reverser.main)


# AC-08: README exists with purpose, Python 3.12+ and run instructions
def test_ac08_readme_has_required_content():
    readme = (APP_PATH.parent / "README.md").read_text(encoding="utf-8")
    assert "Python 3.12" in readme
    assert "python apps/word_reverser/app.py" in readme
    assert "reverse" in readme.lower()
