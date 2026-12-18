import importlib.util
from pathlib import Path

APP_PATH = Path(__file__).resolve().parent.parent / "apps" / "min_finder" / "app.py"
README_PATH = APP_PATH.parent / "README.md"

_spec = importlib.util.spec_from_file_location("min_finder_app", APP_PATH)
min_finder = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(min_finder)
