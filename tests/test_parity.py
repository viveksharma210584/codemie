import pytest

from parity import parity, parse_int


# --- parity() ---

def test_parity_positive_even():
    assert parity(2) == "Even"


def test_parity_positive_odd():
    assert parity(7) == "Odd"


def test_parity_zero_is_even():
    assert parity(0) == "Even"


def test_parity_negative_even():
    assert parity(-4) == "Even"


def test_parity_negative_odd():
    assert parity(-3) == "Odd"


# --- parse_int() valid ---

def test_parse_int_plain():
    assert parse_int("2") == 2


def test_parse_int_trims_whitespace():
    assert parse_int("   0  ") == 0


def test_parse_int_negative():
    assert parse_int("-3") == -3


def test_parse_int_plus_sign():
    assert parse_int("+7") == 7


# --- parse_int() invalid ---

@pytest.mark.parametrize(
    "text",
    ["", "   ", "3.5", "abc", "1e3", "1_000", "--3", "+-3", "+", "-", "3 4", "٣"],
)
def test_parse_int_rejects_invalid(text):
    with pytest.raises(ValueError):
        parse_int(text)


def test_parse_int_rejects_empty():
    with pytest.raises(ValueError):
        parse_int("")


def test_parse_int_rejects_whitespace_only():
    with pytest.raises(ValueError):
        parse_int("   ")


def test_parse_int_rejects_decimal():
    with pytest.raises(ValueError):
        parse_int("3.5")


def test_parse_int_rejects_letters():
    with pytest.raises(ValueError):
        parse_int("abc")
