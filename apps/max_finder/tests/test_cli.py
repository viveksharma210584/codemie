import subprocess
import sys
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parent.parent


def drive(max_finder, inputs):
    """Run the loop with scripted inputs; return (exit_code, prompts, outputs)."""
    prompts, outputs = [], []
    queue = iter(inputs)

    def input_fn(prompt):
        prompts.append(prompt)
        item = next(queue)
        if isinstance(item, type) and issubclass(item, BaseException):
            raise item
        return item

    code = max_finder.run(input_fn=input_fn, output_fn=outputs.append)
    return code, prompts, outputs


# AC-01
def test_prompt_text_is_exact(max_finder):
    _, prompts, _ = drive(max_finder, ["1"])
    assert prompts == ["Enter numbers: "]


# AC-02
def test_prints_max_for_numbers_with_whitespace(max_finder):
    code, _, outputs = drive(max_finder, ["3, 8 ,1"])
    assert outputs == ["Max: 8"]
    assert code == 0


# AC-03
def test_single_number_prints_itself(max_finder):
    code, _, outputs = drive(max_finder, ["42"])
    assert outputs == ["Max: 42"]
    assert code == 0


# AC-04
def test_negatives_and_zero(max_finder):
    code, _, outputs = drive(max_finder, ["-5, 0, -2"])
    assert outputs == ["Max: 0"]
    assert code == 0


def test_all_negative_numbers(max_finder):
    _, _, outputs = drive(max_finder, ["-5,-2"])
    assert outputs == ["Max: -2"]


# AC-05
def test_invalid_input_prints_error_and_reprompts(max_finder):
    code, prompts, outputs = drive(max_finder, ["", "3,4"])
    assert outputs == [
        "Error: please enter whole numbers separated by commas.",
        "Max: 4",
    ]
    assert prompts == ["Enter numbers: "] * 2
    assert code == 0


@pytest.mark.parametrize("bad", ["3,,5", "1.2", "a,2"])
def test_each_kind_of_invalid_input_reprompts(max_finder, bad):
    _, prompts, outputs = drive(max_finder, [bad, "7"])
    assert outputs == [max_finder.ERROR_MESSAGE, "Max: 7"]
    assert len(prompts) == 2


# AC-06
@pytest.mark.parametrize("exc", [EOFError, KeyboardInterrupt])
def test_eof_and_ctrl_c_exit_quietly_with_zero(max_finder, exc):
    code, _, outputs = drive(max_finder, [exc])
    assert outputs == []
    assert code == 0


@pytest.mark.parametrize("exc", [EOFError, KeyboardInterrupt])
def test_exit_quietly_after_an_error(max_finder, exc):
    code, _, outputs = drive(max_finder, ["x", exc])
    assert outputs == [max_finder.ERROR_MESSAGE]
    assert code == 0


def test_process_exits_zero_on_eof_with_no_output_besides_prompt():
    result = subprocess.run(
        [sys.executable, str(APP_DIR / "app.py")],
        input="",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout == "Enter numbers: "
    assert result.stderr == ""


def test_process_prints_max_and_exits_zero():
    result = subprocess.run(
        [sys.executable, str(APP_DIR / "app.py")],
        input="3, 8 ,1\n",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.endswith("Max: 8\n")


# AC-07
def test_artifacts_live_in_app_folder():
    assert (APP_DIR / "app.py").is_file()
    assert (APP_DIR / "README.md").is_file()
    assert (APP_DIR / "tests" / "test_parser.py").is_file()
    assert (APP_DIR / "tests" / "test_cli.py").is_file()


def test_app_is_self_contained(max_finder):
    source = (APP_DIR / "app.py").read_text(encoding="utf-8")
    assert "import src" not in source and "from src" not in source
    assert callable(max_finder.run) and callable(max_finder.parse_numbers)
