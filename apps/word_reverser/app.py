PROMPT = "Enter a sentence: "
ERROR_EMPTY = "Error: please enter a sentence."
OUTPUT_PREFIX = "Reversed: "


def reverse_words(sentence: str) -> str:
    words = sentence.strip().split()
    return " ".join(reversed(words))


def is_invalid_sentence(sentence: str) -> bool:
    return not sentence.strip()


def main() -> int:
    while True:
        try:
            sentence = input(PROMPT)
        except (EOFError, KeyboardInterrupt):
            return 0
        if is_invalid_sentence(sentence):
            print(ERROR_EMPTY)
            continue
        print(f"{OUTPUT_PREFIX}{reverse_words(sentence)}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
