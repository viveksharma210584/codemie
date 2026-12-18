import pytest


# AC-02
def test_whitespace_around_input_and_tokens_is_ignored(max_finder):
    assert max_finder.parse_numbers("  3, 8 ,1  ") == [3, 8, 1]


# AC-03
def test_single_number(max_finder):
    assert max_finder.parse_numbers("42") == [42]


# AC-04
def test_negatives_and_zero(max_finder):
    assert max_finder.parse_numbers("-5, 0, -2") == [-5, 0, -2]


# AC-05
@pytest.mark.parametrize(
    "raw",
    ["", "   ", "3,,5", ",3", "3,", "1.2,3", "a,2", "+1", "1e3", "1 2,3", "-", "--1"],
)
def test_invalid_input_raises_value_error(max_finder, raw):
    with pytest.raises(ValueError):
        max_finder.parse_numbers(raw)
