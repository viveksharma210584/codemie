import pytest


def test_ac01_sum_of_simple_list(sum_app):
    assert sum_app.parse_and_sum("1,2,3") == 6


def test_ac02_whitespace_around_input_and_items_is_trimmed(sum_app):
    assert sum_app.parse_and_sum("  3, 8  ") == 11
    assert sum_app.parse_and_sum("1,   2,3") == 6


@pytest.mark.parametrize("raw", ["", "   ", "\t"])
def test_ac03_empty_input_is_invalid(sum_app, raw):
    with pytest.raises(ValueError):
        sum_app.parse_and_sum(raw)


@pytest.mark.parametrize("raw", ["1,2.5,3", "1,1e3", "a,b", "1,x"])
def test_ac04_non_integer_values_are_invalid(sum_app, raw):
    with pytest.raises(ValueError):
        sum_app.parse_and_sum(raw)


@pytest.mark.parametrize("raw", ["1,,2", "1,2,", ",1", "1, ,2"])
def test_ac05_empty_items_are_invalid(sum_app, raw):
    with pytest.raises(ValueError):
        sum_app.parse_and_sum(raw)


def test_ac06_signed_integers_are_accepted(sum_app):
    assert sum_app.parse_and_sum("-3,+5,10") == 12
