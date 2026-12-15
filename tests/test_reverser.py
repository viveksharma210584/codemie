import pytest

from reverser import is_blank, reverse_text


@pytest.mark.parametrize("text", ["", " ", "   ", "\t", "\n", " \t\n "])
def test_is_blank_true_for_empty_and_whitespace(text):
    assert is_blank(text) is True


def test_is_blank_true_for_none():
    assert is_blank(None) is True


@pytest.mark.parametrize("text", ["a", "hello", "  hi  ", "a b", "!", "0"])
def test_is_blank_false_for_non_blank(text):
    assert is_blank(text) is False


@pytest.mark.parametrize(
    "text, expected",
    [
        ("hello", "olleh"),
        ("a", "a"),
        ("", ""),
        ("abba", "abba"),
        ("a b!", "!b a"),
        ("!@#", "#@!"),
        ("hello world", "dlrow olleh"),
        ("  hi  ", "  ih  "),
    ],
)
def test_reverse_text(text, expected):
    assert reverse_text(text) == expected


def test_reverse_text_does_not_trim():
    assert reverse_text(" ab") == "ba "
