from pathlib import Path

import pytest

ERROR_LINE = "Error: please enter whole numbers separated by commas."


def run_with_inputs(sum_app, monkeypatch, inputs):
    answers = iter(inputs)
    prompts = []

    def fake_input(prompt=""):
        prompts.append(prompt)
        return next(answers)

    monkeypatch.setattr("builtins.input", fake_input)
    sum_app.run()
    return prompts


def test_ac01_happy_path_prints_sum_and_exits(sum_app, monkeypatch, capsys):
    prompts = run_with_inputs(sum_app, monkeypatch, ["1,2,3"])
    assert capsys.readouterr().out == "Sum: 6\n"
    assert prompts == ["Enter numbers: "]


def test_ac02_whitespace_input_prints_sum(sum_app, monkeypatch, capsys):
    run_with_inputs(sum_app, monkeypatch, ["  3, 8  "])
    assert capsys.readouterr().out == "Sum: 11\n"


def test_ac03_empty_input_reprompts(sum_app, monkeypatch, capsys):
    prompts = run_with_inputs(sum_app, monkeypatch, ["   ", "1,2,3"])
    assert capsys.readouterr().out == f"{ERROR_LINE}\nSum: 6\n"
    assert prompts == ["Enter numbers: ", "Enter numbers: "]


def test_ac04_non_integer_reprompts(sum_app, monkeypatch, capsys):
    prompts = run_with_inputs(sum_app, monkeypatch, ["1,2.5,3", "1,2,3"])
    assert capsys.readouterr().out == f"{ERROR_LINE}\nSum: 6\n"
    assert len(prompts) == 2


@pytest.mark.parametrize("bad", ["1,,2", "1,2,", ",1"])
def test_ac05_empty_item_reprompts(sum_app, monkeypatch, capsys, bad):
    prompts = run_with_inputs(sum_app, monkeypatch, [bad, "4,5"])
    assert capsys.readouterr().out == f"{ERROR_LINE}\nSum: 9\n"
    assert prompts == ["Enter numbers: ", "Enter numbers: "]


def test_ac06_signed_integers_print_sum(sum_app, monkeypatch, capsys):
    run_with_inputs(sum_app, monkeypatch, ["-3,+5,10"])
    assert capsys.readouterr().out == "Sum: 12\n"


def test_multiple_errors_then_success(sum_app, monkeypatch, capsys):
    prompts = run_with_inputs(sum_app, monkeypatch, ["", "x", "1,,2", "7"])
    assert capsys.readouterr().out == f"{ERROR_LINE}\n" * 3 + "Sum: 7\n"
    assert len(prompts) == 4


def test_ac08_readme_documents_run_and_test():
    readme = Path(__file__).resolve().parent.parent / "README.md"
    text = readme.read_text(encoding="utf-8")
    assert "python apps/sum_numbers/app.py" in text
    assert "pytest" in text
