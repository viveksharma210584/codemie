import importlib.util
from pathlib import Path

import pytest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


@pytest.fixture(scope="session")
def sum_app():
    # Loaded by path: several apps in this repo each have an app.py.
    spec = importlib.util.spec_from_file_location("sum_numbers_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
