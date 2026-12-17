from upper import is_blank, to_upper


def test_is_blank_empty_string():
    assert is_blank("") is True


def test_is_blank_none():
    assert is_blank(None) is True


def test_is_blank_whitespace_only():
    assert is_blank("   ") is True
    assert is_blank("\t\n") is True


def test_is_blank_non_blank_after_trim():
    assert is_blank("  a ") is False


def test_to_upper_basic():
    assert to_upper("Hello world") == "HELLO WORLD"


def test_to_upper_trimming():
    assert to_upper("  Hello world  ") == "HELLO WORLD"


def test_to_upper_preserves_digits_symbols_and_inner_spaces():
    assert to_upper("a 1! b") == "A 1! B"
    assert to_upper("a   b") == "A   B"
