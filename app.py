from upper import is_blank, to_upper

ERROR_MESSAGE = "Error: please enter a sentence."


def main() -> None:
    while True:
        try:
            line = input()
        except (KeyboardInterrupt, EOFError):
            return
        if is_blank(line):
            print(ERROR_MESSAGE)
            continue
        print(f"Upper: {to_upper(line)}")
        return


if __name__ == "__main__":
    main()
