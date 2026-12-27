import pytest
from string_utils import StringUtils

string_utils = StringUtils()


@pytest.mark.capitalize
@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("hello", "Hello"),
    ("good night", "Good night"),
    ("all-inclusive", "All-inclusive")
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.capitalize
@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123", "123"),
    (" ", " "),
    ("!akh", "!akh"),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.trim
@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    (" hello", "hello"),
    (" good night", "good night"),
    ("happy", "happy"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.trim
@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    (" ", ""),
    ("", ""),
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.contains
@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("hello", "h", True),
    ("good night", "n", True),
    ("happy", "p", True),
    ("icecream", "m", True),
])
def test_contains_positive(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


@pytest.mark.contains
@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("hello", "", False),
    ("good night", "a", False),
    (" ", "p", False),
])
def test_contains_negative(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


@pytest.mark.delete_symbol
@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("hello", "h", "ello"),
    ("good night", "n", "good ight"),
    ("happy", "p", "hay"),
    ("icecream", "ice", "cream"),
])
def test_delete_symbol_positive(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected


@pytest.mark.delete_symbol
@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("hello", " ", "hello"),
    ("good night", "a", "good night"),
    ("happy", "happy", ""),
])
def test_delete_symbol_negative(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected
