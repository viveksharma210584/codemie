import importlib.util
from pathlib import Path

import pytest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


@pytest.fixture(scope="session")
def max_finder():
    # Loaded by path: other apps in the repo also have a top-level "app" module.
    spec = importlib.util.spec_from_file_location("max_finder_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
