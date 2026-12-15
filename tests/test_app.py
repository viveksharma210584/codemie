import subprocess
import sys
from pathlib import Path

import pytest

import app

ERROR = "Error: please enter a whole number."
APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def feed_inputs(monkeypatch, values):
    it = iter(values)

    def fake_input(*_args):
        try:
            value = next(it)
        except StopIteration:
            pytest.fail("app asked for more input than the test supplied")
        if isinstance(value, BaseException):
            raise value
        return value

    monkeypatch.setattr("builtins.input", fake_input)


def output_lines(capsys):
    return capsys.readouterr().out.splitlines()


def result_lines(capsys):
    return [line for line in output_lines(capsys) if line != app.PROMPT]


def test_two_prints_even_and_exits_zero(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["2"])
    assert app.main() == 0
    assert result_lines(capsys) == ["Even"]


def test_negative_three_prints_odd(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["-3"])
    assert app.main() == 0
    assert result_lines(capsys) == ["Odd"]


def test_padded_zero_is_trimmed_and_even(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["   0  "])
    assert app.main() == 0
    assert result_lines(capsys) == ["Even"]


def test_empty_input_prints_error_then_reprompts(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["", "4"])
    assert app.main() == 0
    lines = output_lines(capsys)
    assert lines == [app.PROMPT, ERROR, app.PROMPT, "Even"]


@pytest.mark.parametrize("bad", ["3.5", "abc"])
def test_invalid_input_prints_error_then_reprompts(monkeypatch, capsys, bad):
    feed_inputs(monkeypatch, [bad, "7"])
    assert app.main() == 0
    assert result_lines(capsys) == [ERROR, "Odd"]


def test_abc_then_two_prints_one_error_then_even(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["abc", "2"])
    assert app.main() == 0
    assert result_lines(capsys) == [ERROR, "Even"]


def test_no_retry_limit(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["x"] * 50 + ["8"])
    assert app.main() == 0
    assert result_lines(capsys) == [ERROR] * 50 + ["Even"]


def test_ctrl_c_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, [KeyboardInterrupt()])
    assert app.main() == 130
    assert result_lines(capsys) == []
    assert capsys.readouterr().err == ""


def test_ctrl_c_after_error_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["abc", KeyboardInterrupt()])
    assert app.main() == 130
    assert result_lines(capsys) == [ERROR]


def run_script(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=10,
    )


def test_script_end_to_end_exit_code_zero():
    proc = run_script("abc\n\n3.5\n10\n")
    assert proc.returncode == 0
    assert proc.stdout.splitlines() == [
        app.PROMPT, ERROR, app.PROMPT, ERROR, app.PROMPT, ERROR, app.PROMPT, "Even",
    ]
    assert proc.stderr == ""


def test_script_closed_stdin_has_no_traceback():
    proc = run_script("")
    assert "Traceback" not in proc.stderr
    assert proc.stderr == ""
