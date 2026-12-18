PROMPT = "Enter numbers: "
ERROR_MESSAGE = "Error: please enter whole numbers separated by commas."


def parse_and_sum(raw: str) -> int:
    """Return the sum of comma-separated whole numbers; raise ValueError if invalid."""
    s = raw.strip()
    if s == "":
        raise ValueError("empty input")
    total = 0
    for part in s.split(","):
        token = part.strip()
        if token == "":
            raise ValueError("empty item")
        total += int(token)
    return total


def run() -> None:
    while True:
        raw = input(PROMPT)
        try:
            total = parse_and_sum(raw)
        except ValueError:
            print(ERROR_MESSAGE)
            continue
        print(f"Sum: {total}")
        return


def main() -> None:
    run()


if __name__ == "__main__":
    main()
