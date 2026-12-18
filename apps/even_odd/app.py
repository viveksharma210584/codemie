import re

ERROR_MESSAGE = "Error: please enter a whole number."
EVEN = "Even"
ODD = "Odd"

_WHOLE_NUMBER = re.compile(r"[+-]?[0-9]+")


def parse_whole_number(text: str) -> int | None:
    stripped = text.strip()
    if not _WHOLE_NUMBER.fullmatch(stripped):
        return None
    try:
        return int(stripped)
    except ValueError:
        return None


def even_or_odd(n: int) -> str:
    return EVEN if n % 2 == 0 else ODD


def run_console(input_fn=input, output_fn=print) -> None:
    while True:
        n = parse_whole_number(input_fn())
        if n is None:
            output_fn(ERROR_MESSAGE)
            continue
        output_fn(even_or_odd(n))
        return


def main() -> None:
    run_console()


if __name__ == "__main__":
    main()
