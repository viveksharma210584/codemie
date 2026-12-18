import subprocess
import sys
from pathlib import Path

import pytest

import app

ERROR = "Error: please enter a sentence."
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


def test_success_prints_upper_line_and_exits(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["hello world"])
    app.main()
    assert output_lines(capsys) == ["Upper: HELLO WORLD"]


def test_input_is_trimmed(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["   hello world   "])
    app.main()
    assert output_lines(capsys) == ["Upper: HELLO WORLD"]


def test_digits_symbols_and_inner_spaces_are_kept(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["a 1! b"])
    app.main()
    assert output_lines(capsys) == ["Upper: A 1! B"]


@pytest.mark.parametrize("blank", ["", "   ", "\t"])
def test_blank_input_prints_error_then_reprompts(monkeypatch, capsys, blank):
    feed_inputs(monkeypatch, [blank, "ok"])
    app.main()
    assert output_lines(capsys) == [ERROR, "Upper: OK"]


def test_no_retry_limit(monkeypatch, capsys):
    feed_inputs(monkeypatch, [""] * 50 + ["done"])
    app.main()
    assert output_lines(capsys) == [ERROR] * 50 + ["Upper: DONE"]


def test_ctrl_c_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, [KeyboardInterrupt()])
    app.main()
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_ctrl_c_after_error_prints_nothing_more(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["  ", KeyboardInterrupt()])
    app.main()
    assert output_lines(capsys) == [ERROR]


def run_script(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=10,
    )


def test_script_end_to_end():
    proc = run_script("   \nhello world\n")
    assert proc.returncode == 0
    assert proc.stdout.splitlines() == [ERROR, "Upper: HELLO WORLD"]
    assert proc.stderr == ""


def test_script_closed_stdin_has_no_traceback():
    proc = run_script("")
    assert proc.stderr == ""
    assert proc.stdout == ""
