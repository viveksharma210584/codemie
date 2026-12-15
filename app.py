from reverser import is_blank, reverse_text

PROMPT = "Enter text: "
ERROR_MESSAGE = "Error: please enter a word."


def main() -> int:
    try:
        while True:
            text = input(PROMPT)
            if is_blank(text):
                print(ERROR_MESSAGE)
                continue
            print(f"Reversed: {reverse_text(text)}")
            return 0
    except (KeyboardInterrupt, EOFError):
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
