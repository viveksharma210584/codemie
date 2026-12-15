from parity import parity, parse_int

PROMPT = "Enter a whole number:"
ERROR_MESSAGE = "Error: please enter a whole number."


def main() -> int:
    try:
        while True:
            print(PROMPT)
            try:
                n = parse_int(input())
            except ValueError:
                print(ERROR_MESSAGE)
                continue
            print(parity(n))
            return 0
    except (KeyboardInterrupt, EOFError):
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
