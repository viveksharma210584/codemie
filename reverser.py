def is_blank(text: str | None) -> bool:
    return text is None or text.strip() == ""


def reverse_text(text: str) -> str:
    return text[::-1]
