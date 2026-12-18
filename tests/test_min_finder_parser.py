import pytest

from min_finder_helper import README_PATH, min_finder

parse_numbers = min_finder.parse_numbers


# AC-01
def test_ac01_valid_list_with_whitespace():
    assert parse_numbers("3, 8 ,1") == [3, 8, 1]


def test_ac01_whitespace_around_whole_input():
    assert parse_numbers("   4,5  \t") == [4, 5]


# AC-02
def test_ac02_single_value():
    assert parse_numbers("7") == [7]


# AC-03
def test_ac03_negatives_and_zero():
    assert parse_numbers("0, -2, 5") == [0, -2, 5]


def test_ac03_leading_plus_accepted():
    assert parse_numbers("+3,-0") == [3, 0]


# AC-04
@pytest.mark.parametrize("raw", ["", "   ", "\t"])
def test_ac04_empty_input_rejected(raw):
    with pytest.raises(ValueError):
        parse_numbers(raw)


# AC-05
@pytest.mark.parametrize(
    "raw", ["1, two, 3", "2.5", "1,2.5", "abc", "1e3", "--1", "+ 1", "1 2", "٣"]
)
def test_ac05_non_integer_token_rejected(raw):
    with pytest.raises(ValueError):
        parse_numbers(raw)


# AC-06
@pytest.mark.parametrize("raw", ["3,,5", "3, ,5", ","])
def test_ac06_empty_value_between_commas_rejected(raw):
    with pytest.raises(ValueError):
        parse_numbers(raw)


# AC-07
@pytest.mark.parametrize("raw", ["1,2,", ",1,2", " 1,2, ", "1,2,,"])
def test_ac07_leading_or_trailing_comma_rejected(raw):
    with pytest.raises(ValueError):
        parse_numbers(raw)


# AC-10
def test_ac10_readme_exists():
    assert README_PATH.is_file()
