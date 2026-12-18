import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parent.parent / "apps" / "even_odd"
APP_PATH = APP_DIR / "app.py"
README_PATH = APP_DIR / "README.md"

_spec = importlib.util.spec_from_file_location("even_odd_app", APP_PATH)
even_odd_app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(even_odd_app)

ERROR = "Error: please enter a whole number."


def drive(inputs):
    """Run the console loop with scripted inputs; return (outputs, reads)."""
    remaining = list(inputs)
    outputs = []
    reads = []

    def fake_input():
        if not remaining:
            pytest.fail("app asked for more input than the test supplied")
        value = remaining.pop(0)
        reads.append(value)
        return value

    even_odd_app.run_console(input_fn=fake_input, output_fn=outputs.append)
    return outputs, reads


# AC-01: even number prints Even
def test_even_or_odd_returns_even_for_2():
    assert even_odd_app.even_or_odd(2) == "Even"


@pytest.mark.parametrize("n", [0, -4, 100])
def test_even_or_odd_returns_even_for_other_even_numbers(n):
    assert even_odd_app.even_or_odd(n) == "Even"


def test_console_prints_even_for_2():
    outputs, _ = drive(["2"])
    assert outputs == ["Even"]


def test_console_zero_is_even():
    outputs, _ = drive(["0"])
    assert outputs == ["Even"]


# AC-02: odd number prints Odd
def test_even_or_odd_returns_odd_for_3():
    assert even_odd_app.even_or_odd(3) == "Odd"


@pytest.mark.parametrize("n", [1, -3, 101])
def test_even_or_odd_returns_odd_for_other_odd_numbers(n):
    assert even_odd_app.even_or_odd(n) == "Odd"


def test_console_prints_odd_for_3():
    outputs, _ = drive(["3"])
    assert outputs == ["Odd"]


@pytest.mark.parametrize(
    "text, expected",
    [("  2  ", "Even"), ("+3", "Odd"), ("-4", "Even"), ("007", "Odd")],
)
def test_console_accepts_whitespace_sign_and_leading_zeros(text, expected):
    outputs, _ = drive([text])
    assert outputs == [expected]


@pytest.mark.parametrize(
    "text, expected",
    [("2", 2), ("  2  ", 2), ("+3", 3), ("-4", -4), ("007", 7), ("0", 0)],
)
def test_parse_whole_number_accepts_valid_text(text, expected):
    assert even_odd_app.parse_whole_number(text) == expected


# AC-03: empty input gives the error and re-prompts
@pytest.mark.parametrize("text", ["", "   ", "\t"])
def test_parse_whole_number_rejects_empty_text(text):
    assert even_odd_app.parse_whole_number(text) is None


def test_empty_input_prints_error_then_reprompts():
    outputs, reads = drive(["", "2"])
    assert outputs == [ERROR, "Even"]
    assert reads == ["", "2"]


def test_whitespace_only_input_prints_error_then_reprompts():
    outputs, _ = drive(["   ", "2"])
    assert outputs == [ERROR, "Even"]


# AC-04: invalid input gives the error and re-prompts
@pytest.mark.parametrize(
    "text", ["3.0", "1e3", "abc", "1 2", "--1", "+-1", "+", "-", "0x10", "٣"]
)
def test_parse_whole_number_rejects_invalid_text(text):
    assert even_odd_app.parse_whole_number(text) is None


def test_decimal_and_text_inputs_each_print_the_error():
    outputs, _ = drive(["3.0", "abc", "3"])
    assert outputs == [ERROR, ERROR, "Odd"]


def test_scientific_notation_is_rejected_by_console():
    outputs, _ = drive(["1e3", "4"])
    assert outputs == [ERROR, "Even"]


def test_overlong_digit_string_is_rejected_not_crashing():
    outputs, _ = drive(["9" * 5000, "2"])
    assert outputs == [ERROR, "Even"]


# AC-05: loops until valid, then stops
def test_one_error_per_invalid_input_then_result():
    outputs, _ = drive(["", "x", "1.5", "7"])
    assert outputs == [ERROR, ERROR, ERROR, "Odd"]


def test_stops_reading_after_valid_input():
    outputs, reads = drive(["bad", "8", "9", "10"])
    assert outputs == [ERROR, "Even"]
    assert reads == ["bad", "8"]


def test_valid_first_input_reads_exactly_once():
    _, reads = drive(["5", "6"])
    assert reads == ["5"]


# AC-06: app.py is runnable and reads stdin
def test_app_runs_as_script_with_stdin():
    result = subprocess.run(
        [sys.executable, str(APP_PATH)],
        input="3.0\nabc\n4\n",
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0
    assert result.stdout.splitlines() == [ERROR, ERROR, "Even"]


def test_main_uses_builtin_input_and_print(monkeypatch, capsys):
    values = iter(["x", "5"])
    monkeypatch.setattr("builtins.input", lambda *a: next(values))
    even_odd_app.main()
    assert capsys.readouterr().out.splitlines() == [ERROR, "Odd"]


# AC-07: tests are discoverable and pass from the repo root
def test_tests_are_discoverable_by_pytest_naming():
    assert Path(__file__).name.startswith("test_")
    assert Path(__file__).parent.name == "tests"


# AC-08: README exists with run and test instructions
def test_readme_exists():
    assert README_PATH.is_file()


def test_readme_has_run_and_test_commands():
    text = README_PATH.read_text(encoding="utf-8")
    assert "python apps/even_odd/app.py" in text
    assert "pytest" in text
