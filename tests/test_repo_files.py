from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize(
    "relative_path",
    [
        "app.py",
        "reverser.py",
        "requirements.txt",
        "README.md",
        "tests/test_reverser.py",
    ],
)
def test_repo_contains_required_file(relative_path):
    assert (ROOT / relative_path).is_file()


def test_requirements_include_pytest():
    lines = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    names = [line.split("==")[0].split(">=")[0].strip().lower() for line in lines]
    assert "pytest" in names


@pytest.mark.parametrize(
    "command", ["pip install -r requirements.txt", "python app.py", "pytest"]
)
def test_readme_documents_command(command):
    assert command in (ROOT / "README.md").read_text(encoding="utf-8")
