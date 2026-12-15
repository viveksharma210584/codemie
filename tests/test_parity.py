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


# --- additional edge cases ---

@pytest.mark.parametrize(
    "text, expected",
    [("\t5\n", 5), ("  -12  ", -12), ("+0", 0), ("-0", 0), ("007", 7), ("2\n", 2)],
)
def test_parse_int_edge_valid(text, expected):
    assert parse_int(text) == expected


@pytest.mark.parametrize("text", ["1\n2", "0x10", "1.0", ".5", "5.", "NaN", "inf", "３"])
def test_parse_int_edge_invalid(text):
    with pytest.raises(ValueError):
        parse_int(text)


@pytest.mark.parametrize("value", [None, 3, 3.5, b"3"])
def test_parse_int_rejects_non_string(value):
    with pytest.raises(ValueError):
        parse_int(value)


def test_parse_int_returns_int_type():
    assert type(parse_int(" 12 ")) is int


@pytest.mark.parametrize("n, expected", [(10**30, "Even"), (10**30 + 1, "Odd"), (-(10**30) - 1, "Odd")])
def test_parity_very_large_numbers(n, expected):
    assert parity(n) == expected


def test_parity_returns_exact_strings_only():
    assert {parity(n) for n in range(-5, 6)} == {"Even", "Odd"}
