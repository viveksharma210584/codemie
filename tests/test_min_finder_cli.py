import subprocess
import sys

import pytest

from min_finder_helper import APP_PATH, min_finder

ERROR_LINE = "Error: please enter whole numbers separated by commas.\n"


def feed(monkeypatch, values):
    """Replace input() with a scripted one that records the prompts it saw."""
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


def run(monkeypatch, capsys, values):
    prompts = feed(monkeypatch, values)
    code = min_finder.main()
    return code, capsys.readouterr().out, prompts


# AC-01
def test_ac01_prints_min_of_list(monkeypatch, capsys):
    code, out, prompts = run(monkeypatch, capsys, ["3, 8 ,1"])
    assert (code, out) == (0, "Min: 1\n")
    assert prompts == ["Enter numbers: "]


# AC-02
def test_ac02_single_value(monkeypatch, capsys):
    code, out, _ = run(monkeypatch, capsys, ["7"])
    assert (code, out) == (0, "Min: 7\n")


# AC-03
def test_ac03_negatives_and_zero(monkeypatch, capsys):
    code, out, _ = run(monkeypatch, capsys, ["0, -2, 5"])
    assert (code, out) == (0, "Min: -2\n")


# AC-04
def test_ac04_empty_line_errors_then_reprompts(monkeypatch, capsys):
    code, out, prompts = run(monkeypatch, capsys, ["", "1"])
    assert (code, out) == (0, ERROR_LINE + "Min: 1\n")
    assert prompts == ["Enter numbers: "] * 2


# AC-05
def test_ac05_non_integer_errors_once_then_succeeds(monkeypatch, capsys):
    code, out, prompts = run(monkeypatch, capsys, ["1, two, 3", "1,2,3"])
    assert (code, out) == (0, ERROR_LINE + "Min: 1\n")
    assert len(prompts) == 2


def test_ac05_decimal_errors(monkeypatch, capsys):
    _, out, _ = run(monkeypatch, capsys, ["2.5", "4"])
    assert out == ERROR_LINE + "Min: 4\n"


# AC-06
def test_ac06_double_comma_errors_then_succeeds(monkeypatch, capsys):
    code, out, prompts = run(monkeypatch, capsys, ["3,,5", "3,5"])
    assert (code, out) == (0, ERROR_LINE + "Min: 3\n")
    assert len(prompts) == 2


# AC-07
@pytest.mark.parametrize("bad", ["1,2,", ",1,2"])
def test_ac07_leading_trailing_comma_errors_then_succeeds(monkeypatch, capsys, bad):
    code, out, _ = run(monkeypatch, capsys, [bad, "1,2"])
    assert (code, out) == (0, ERROR_LINE + "Min: 1\n")


def test_multiple_errors_in_a_row_have_no_retry_limit(monkeypatch, capsys):
    _, out, prompts = run(monkeypatch, capsys, ["a", "", "1,", "9"])
    assert out == ERROR_LINE * 3 + "Min: 9\n"
    assert len(prompts) == 4


# AC-08
def test_ac08_ctrl_c_exits_quietly(monkeypatch, capsys):
    code, out, _ = run(monkeypatch, capsys, [KeyboardInterrupt()])
    assert (code, out) == (0, "")


def test_ac08_ctrl_c_after_error_adds_no_output(monkeypatch, capsys):
    code, out, _ = run(monkeypatch, capsys, ["x", KeyboardInterrupt()])
    assert (code, out) == (0, ERROR_LINE)


# AC-09
def test_ac09_eof_exits_quietly(monkeypatch, capsys):
    code, out, _ = run(monkeypatch, capsys, [EOFError()])
    assert (code, out) == (0, "")


# End-to-end through a real process: exact stdout, exit code 0
def _run_process(stdin_text):
    return subprocess.run(
        [sys.executable, str(APP_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=30,
    )


def test_process_success_output_and_exit_code():
    result = _run_process("3, 8 ,1\n")
    assert result.returncode == 0
    assert result.stdout == "Enter numbers: Min: 1\n"
    assert result.stderr == ""


def test_process_retry_after_error():
    result = _run_process("3,,5\n3,5\n")
    assert result.returncode == 0
    assert result.stdout == "Enter numbers: " + ERROR_LINE + "Enter numbers: Min: 3\n"


def test_process_eof_exits_zero_without_traceback():
    result = _run_process("")
    assert result.returncode == 0
    assert result.stdout == "Enter numbers: "
    assert result.stderr == ""
