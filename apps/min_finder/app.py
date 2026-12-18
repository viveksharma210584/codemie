import re

PROMPT = "Enter numbers: "
ERROR_MESSAGE = "Error: please enter whole numbers separated by commas."

_WHOLE_NUMBER = re.compile(r"[+-]?[0-9]+")


def parse_numbers(raw: str) -> list[int]:
    """Parse comma-separated whole numbers; raise ValueError if invalid."""
    stripped = raw.strip()
    if not stripped:
        raise ValueError("empty input")
    numbers = []
    for token in stripped.split(","):
        token = token.strip()
        if not _WHOLE_NUMBER.fullmatch(token):
            raise ValueError(f"not a whole number: {token!r}")
        numbers.append(int(token))
    return numbers


def main() -> int:
    while True:
        try:
            raw = input(PROMPT)
        except (KeyboardInterrupt, EOFError):
            return 0
        try:
            numbers = parse_numbers(raw)
        except ValueError:
            print(ERROR_MESSAGE)
            continue
        print(f"Min: {min(numbers)}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
