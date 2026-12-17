def is_blank(text: str | None) -> bool:
    return text is None or text.strip() == ""


def to_upper(text: str) -> str:
    return text.strip().upper()
