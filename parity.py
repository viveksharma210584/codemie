import re

_WHOLE_NUMBER = re.compile(r"[+-]?[0-9]+")


def parse_int(text) -> int:
    if not isinstance(text, str):
        raise ValueError("input must be a string")
    stripped = text.strip()
    if not _WHOLE_NUMBER.fullmatch(stripped):
        raise ValueError(f"not a whole number: {text!r}")
    return int(stripped)


def parity(n: int) -> str:
    return "Even" if n % 2 == 0 else "Odd"
