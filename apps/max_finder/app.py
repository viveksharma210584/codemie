"""Console app: read comma-separated whole numbers and print the maximum."""
import re

PROMPT = "Enter numbers: "
ERROR_MESSAGE = "Error: please enter whole numbers separated by commas."
SUCCESS_PREFIX = "Max: "

_WHOLE_NUMBER = re.compile(r"-?[0-9]+")


def parse_numbers(raw: str) -> list[int]:
    """Parse comma-separated whole numbers; raise ValueError if invalid."""
    raw = raw.strip()
    if not raw:
        raise ValueError("empty input")
    numbers = []
    for part in raw.split(","):
        token = part.strip()
        if not _WHOLE_NUMBER.fullmatch(token):
            raise ValueError(f"invalid token: {token!r}")
        numbers.append(int(token))
    return numbers


def run(input_fn=input, output_fn=print) -> int:
    """Prompt until valid input is given; return the process exit code."""
    while True:
        try:
            raw = input_fn(PROMPT)
        except (EOFError, KeyboardInterrupt):
            return 0
        try:
            numbers = parse_numbers(raw)
        except ValueError:
            output_fn(ERROR_MESSAGE)
            continue
        output_fn(f"{SUCCESS_PREFIX}{max(numbers)}")
        return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
