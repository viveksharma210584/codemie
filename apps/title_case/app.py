PROMPT = "Enter a sentence: "
ERROR_EMPTY = "Error: please enter a sentence."
TITLE_PREFIX = "Title: "


def title_case(sentence: str) -> str:
    return sentence.title()


def is_empty_input(sentence: str) -> bool:
    return sentence.strip() == ""


def main() -> None:
    while True:
        sentence = input(PROMPT)
        if is_empty_input(sentence):
            print(ERROR_EMPTY)
            continue
        print(f"{TITLE_PREFIX}{title_case(sentence)}")
        return


if __name__ == "__main__":
    main()
