import subprocess
import sys
from pathlib import Path

import pytest

import app

ERROR = "Error: please enter a word."
APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def feed_inputs(monkeypatch, values):
    it = iter(values)
    prompts = []

    def fake_input(prompt=""):
        prompts.append(prompt)
        try:
            value = next(it)
        except StopIteration:
            pytest.fail("app asked for more input than the test supplied")
        if isinstance(value, BaseException):
            raise value
        return value

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


def output_lines(capsys):
    return capsys.readouterr().out.splitlines()


def test_valid_input_prints_reversed_and_exits_zero(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["hello"])
    assert app.main() == 0
    assert output_lines(capsys) == ["Reversed: olleh"]
    assert len(prompts) == 1


def test_valid_input_keeps_internal_spaces_and_symbols(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["a b!"])
    assert app.main() == 0
    assert output_lines(capsys) == ["Reversed: !b a"]


def test_reversal_uses_original_untrimmed_input(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["  hi  "])
    assert app.main() == 0
    assert output_lines(capsys) == ["Reversed:   ih  "]


@pytest.mark.parametrize("blank", ["", "   ", "\t"])
def test_blank_input_prints_exact_error_then_reprompts(monkeypatch, capsys, blank):
    prompts = feed_inputs(monkeypatch, [blank, "abc"])
    assert app.main() == 0
    assert output_lines(capsys) == [ERROR, "Reversed: cba"]
    assert len(prompts) == 2


def test_retries_without_limit(monkeypatch, capsys):
    feed_inputs(monkeypatch, [""] * 50 + ["ok"])
    assert app.main() == 0
    assert output_lines(capsys) == [ERROR] * 50 + ["Reversed: ko"]


def test_ctrl_c_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, [KeyboardInterrupt()])
    assert app.main() == 130
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_ctrl_c_after_error_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["", KeyboardInterrupt()])
    assert app.main() == 130
    assert output_lines(capsys) == [ERROR]


def test_end_of_input_exits_quietly(monkeypatch, capsys):
    feed_inputs(monkeypatch, [EOFError()])
    assert app.main() == 130
    assert capsys.readouterr().out == ""


def run_app(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=30,
    )


def test_script_valid_input_exits_zero():
    result = run_app("hello\n")
    assert result.returncode == 0
    assert result.stdout.splitlines()[-1].endswith("Reversed: olleh")
    assert result.stderr == ""


def test_script_blank_then_valid():
    result = run_app("\n   \nabc\n")
    assert result.returncode == 0
    assert result.stdout.count(ERROR) == 2
    assert result.stdout.rstrip().endswith("Reversed: cba")


def test_script_closed_input_has_no_traceback():
    result = run_app("")
    assert result.returncode == 130
    assert "Traceback" not in result.stderr
