"""Console app: average of comma-separated numbers."""
import math
import sys

PROMPT = "Enter numbers: "
SUCCESS_PREFIX = "Average: "
ERROR_MESSAGE = "Error: please enter numbers separated by commas."


def parse_numbers(line: str) -> list[float]:
    """Parse a comma-separated line into floats; raise ValueError if invalid."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("empty input")
    values = []
    for token in stripped.split(","):
        token = token.strip()
        if not token:
            raise ValueError("empty value")
        if "_" in token:
            raise ValueError(f"not a number: {token!r}")
        value = float(token)
        if not math.isfinite(value):
            raise ValueError(f"not a finite number: {token!r}")
        values.append(value)
    return values


def compute_average(values: list[float]) -> float:
    """Return the arithmetic mean. Precondition: values is non-empty."""
    return sum(values) / len(values)


def format_average(avg: float) -> str:
    """Format the average with exactly two decimals."""
    return f"{avg:.2f}"


def main() -> int:
    """Prompt until valid input is given. Always returns exit code 0."""
    while True:
        try:
            line = input(PROMPT)
        except (EOFError, KeyboardInterrupt):
            return 0
        try:
            values = parse_numbers(line)
        except ValueError:
            print(ERROR_MESSAGE)
            continue
        print(f"{SUCCESS_PREFIX}{format_average(compute_average(values))}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
