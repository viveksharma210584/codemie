import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parent.parent
APP_PATH = APP_DIR / "app.py"

_spec = importlib.util.spec_from_file_location("average_calc_app", APP_PATH)
app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(app)

PROMPT = "Enter numbers: "
ERROR_LINE = "Error: please enter numbers separated by commas.\n"


@pytest.fixture
def feed(monkeypatch):
    """Patch input() to yield the given items (raising exceptions); return the prompt log."""

    def _feed(*items):
        queue = list(items)
        prompts = []

        def fake_input(prompt=""):
            prompts.append(prompt)
            item = queue.pop(0)
            if isinstance(item, BaseException):
                raise item
            return item

        monkeypatch.setattr("builtins.input", fake_input)
        return prompts

    return _feed


# AC-01
def test_ac01_basic_average(feed, capsys):
    prompts = feed("1,2,3")
    assert app.main() == 0
    assert capsys.readouterr().out == "Average: 2.00\n"
    assert prompts == [PROMPT]


# AC-02
@pytest.mark.parametrize("line", ["  1, 2 ,3  ", "1 ,2, 3", "\t1,2,3\t", "1,   2,3"])
def test_ac02_whitespace_is_trimmed(feed, capsys, line):
    feed(line)
    assert app.main() == 0
    assert capsys.readouterr().out == "Average: 2.00\n"


# AC-03
def test_ac03_negatives_and_decimals(feed, capsys):
    feed("-1,2.5,0")
    assert app.main() == 0
    assert capsys.readouterr().out == "Average: 0.50\n"


# AC-04
def test_ac04_single_number(feed, capsys):
    feed("4")
    assert app.main() == 0
    assert capsys.readouterr().out == "Average: 4.00\n"


# AC-05
@pytest.mark.parametrize("bad", ["", "   "])
def test_ac05_empty_input_reprompts(feed, capsys, bad):
    prompts = feed(bad, "1,2")
    assert app.main() == 0
    assert capsys.readouterr().out == ERROR_LINE + "Average: 1.50\n"
    assert prompts == [PROMPT, PROMPT]


# AC-06
@pytest.mark.parametrize("bad", ["1,a,3", "abc", "1,2x", "1;2", "1,2,nan", "1,inf", "1_0,2", "1,2,"])
def test_ac06_non_numeric_reprompts(feed, capsys, bad):
    prompts = feed(bad, "1,2,3")
    assert app.main() == 0
    assert capsys.readouterr().out == ERROR_LINE + "Average: 2.00\n"
    assert prompts == [PROMPT, PROMPT]


# AC-07
@pytest.mark.parametrize("bad", ["3,,5", "3, ,5", ",3", ","])
def test_ac07_empty_value_reprompts(feed, capsys, bad):
    prompts = feed(bad, "3,5")
    assert app.main() == 0
    assert capsys.readouterr().out == ERROR_LINE + "Average: 4.00\n"
    assert prompts == [PROMPT, PROMPT]


def test_multiple_invalid_attempts_then_valid(feed, capsys):
    prompts = feed("", "a", "1,,2", "2,4")
    assert app.main() == 0
    assert capsys.readouterr().out == ERROR_LINE * 3 + "Average: 3.00\n"
    assert len(prompts) == 4


# AC-08
def test_ac08_keyboard_interrupt_exits_quietly(feed, capsys):
    feed(KeyboardInterrupt())
    assert app.main() == 0
    assert capsys.readouterr().out == ""


# AC-09
def test_ac09_eof_exits_quietly(feed, capsys):
    feed(EOFError())
    assert app.main() == 0
    assert capsys.readouterr().out == ""


def test_eof_after_invalid_input_exits_quietly(feed, capsys):
    feed("abc", EOFError())
    assert app.main() == 0
    assert capsys.readouterr().out == ERROR_LINE


# AC-10
def test_ac10_files_live_in_app_folder():
    assert APP_PATH.is_file()
    assert (APP_DIR / "README.md").is_file()
    assert Path(__file__).resolve().parent == APP_DIR / "tests"


def run_script(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=30,
    )


# AC-01, AC-10: runs as `python apps/average_calc/app.py`
def test_script_success_exit_code_and_output():
    result = run_script("1,2,3\n")
    assert result.returncode == 0
    assert result.stdout == PROMPT + "Average: 2.00\n"


# AC-05, AC-09: reprompt in a real process, then EOF
def test_script_reprompts_then_eof_exits_zero():
    result = run_script("abc\n")
    assert result.returncode == 0
    assert result.stdout == PROMPT + ERROR_LINE + PROMPT


# AC-09
def test_script_immediate_eof_prints_only_prompt():
    result = run_script("")
    assert result.returncode == 0
    assert result.stdout == PROMPT
    assert result.stderr == ""


def test_parse_numbers_returns_floats():
    assert app.parse_numbers(" 1, -2.5 ,0 ") == [1.0, -2.5, 0.0]


@pytest.mark.parametrize("bad", ["", "  ", "a", "1,,2", "1, ,2", "1,", ",1", "nan", "inf", "1e999"])
def test_parse_numbers_rejects_invalid(bad):
    with pytest.raises(ValueError):
        app.parse_numbers(bad)


def test_format_average_two_decimals():
    assert app.format_average(2) == "2.00"
    assert app.format_average(0.5) == "0.50"
    assert app.format_average(-1.0) == "-1.00"
    assert app.format_average(1 / 3) == "0.33"
