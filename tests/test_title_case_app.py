import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parent.parent / "apps" / "title_case"
APP_PATH = APP_DIR / "app.py"
README_PATH = APP_DIR / "README.md"

_spec = importlib.util.spec_from_file_location("title_case_app", APP_PATH)
title_case_app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(title_case_app)

PROMPT = "Enter a sentence: "
ERROR = "Error: please enter a sentence."


def feed_inputs(monkeypatch, values):
    prompts = []
    it = iter(values)

    def fake_input(prompt=""):
        prompts.append(prompt)
        try:
            return next(it)
        except StopIteration:
            pytest.fail("app asked for more input than the test supplied")

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


def output_lines(capsys):
    return capsys.readouterr().out.splitlines()


# AC-01: prompt text exact
def test_prompt_is_exact(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["hello"])
    title_case_app.main()
    assert prompts == [PROMPT]


def test_prompt_is_exact_on_every_reprompt(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["", "hello"])
    title_case_app.main()
    assert prompts == [PROMPT, PROMPT]


# AC-02: empty input validation loop
def test_empty_and_whitespace_input_reprompt_until_valid(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["", "   ", "hello world"])
    title_case_app.main()
    lines = output_lines(capsys)
    assert lines == [ERROR, ERROR, "Title: Hello World"]
    assert len(prompts) == 3


def test_tab_only_input_is_treated_as_empty(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["\t \t", "ok"])
    title_case_app.main()
    assert output_lines(capsys) == [ERROR, "Title: Ok"]


def test_is_empty_input():
    assert title_case_app.is_empty_input("")
    assert title_case_app.is_empty_input("   ")
    assert not title_case_app.is_empty_input(" a ")


def test_app_exits_after_first_valid_input(monkeypatch, capsys):
    prompts = feed_inputs(monkeypatch, ["first", "second"])
    title_case_app.main()
    assert len(prompts) == 1
    assert output_lines(capsys) == ["Title: First"]


# AC-03: title case output format
@pytest.mark.parametrize(
    "text, expected",
    [
        ("hello world", "Hello World"),
        ("mIxEd CaSe", "Mixed Case"),
        ("hELLo", "Hello"),
        ("hello, world! 123 abc", "Hello, World! 123 Abc"),
        ("well-known fact", "Well-Known Fact"),
    ],
)
def test_title_case_matches_str_title(text, expected):
    assert title_case_app.title_case(text) == expected
    assert title_case_app.title_case(text) == text.title()


def test_output_line_has_exact_title_prefix(monkeypatch, capsys):
    feed_inputs(monkeypatch, ["the quick brown fox"])
    title_case_app.main()
    lines = output_lines(capsys)
    assert lines[-1].startswith("Title: ")
    assert lines[-1] == "Title: The Quick Brown Fox"


# AC-04: app folder + entrypoint
def test_entrypoint_exists_and_exposes_main():
    assert APP_PATH.is_file()
    assert callable(title_case_app.main)


def test_runs_as_script_with_piped_input():
    result = subprocess.run(
        [sys.executable, str(APP_PATH)],
        input="\n  \nhello world\n",
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0
    assert result.stdout == f"{PROMPT}{ERROR}\n{PROMPT}{ERROR}\n{PROMPT}Title: Hello World\n"


# AC-05: tests present and runnable
def test_tests_are_discoverable_by_pytest():
    assert Path(__file__).name.startswith("test_")
    assert Path(__file__).parent.name == "tests"


# AC-06: README present
def test_readme_exists_with_run_and_test_instructions():
    assert README_PATH.is_file()
    text = README_PATH.read_text(encoding="utf-8")
    assert "python apps/title_case/app.py" in text
    assert "pytest" in text
