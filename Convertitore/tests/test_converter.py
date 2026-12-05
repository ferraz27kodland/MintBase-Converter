
import pytest

from converter import (
    ConversionError,
    convert_number,
    parse_number,
    format_number,
)


def test_decimal_to_all_bases():
    result = convert_number("255", 10)

    assert result["binary"] == "11111111"
    assert result["octal"] == "377"
    assert result["decimal"] == "255"
    assert result["hexadecimal"] == "FF"


def test_binary_to_all_bases():
    result = convert_number("11111111", 2)

    assert result["decimal"] == "255"
    assert result["hexadecimal"] == "FF"


def test_octal_conversion():
    result = convert_number("377", 8)

    assert result["decimal"] == "255"
    assert result["binary"] == "11111111"


def test_hexadecimal_conversion():
    result = convert_number("FF", 16)

    assert result["decimal"] == "255"
    assert result["binary"] == "11111111"


def test_prefixed_input():
    assert parse_number("0b1010", 2) == 10
    assert parse_number("0o12", 8) == 10
    assert parse_number("0xA", 16) == 10


def test_negative_numbers():
    result = convert_number("-10", 10)

    assert result["binary"] == "-1010"
    assert result["decimal"] == "-10"
    assert result["hexadecimal"] == "-A"


def test_zero():
    result = convert_number("0", 10)

    assert result["binary"] == "0"
    assert result["octal"] == "0"
    assert result["hexadecimal"] == "0"


def test_invalid_binary():
    with pytest.raises(ConversionError):
        parse_number("102", 2)


def test_invalid_octal():
    with pytest.raises(ConversionError):
        parse_number("89", 8)


def test_invalid_hexadecimal():
    with pytest.raises(ConversionError):
        parse_number("XYZ", 16)


def test_empty_input():
    with pytest.raises(ConversionError):
        parse_number("", 10)


def test_invalid_base():
    with pytest.raises(ConversionError):
        parse_number("123", 5)


def test_input_too_long():
    with pytest.raises(ConversionError):
        parse_number("1" * 4097, 2)


def test_invalid_type():
    with pytest.raises(ConversionError):
        parse_number(123, 10)


def test_format_number():
    assert format_number(255, 16) == "FF"
    assert format_number(255, 8) == "377"
    assert format_number(255, 2) == "11111111"


def test_round_trip():
    for number in [0, 1, 10, 255, 1024, -12345]:
        decimal = format_number(number, 10)

        assert parse_number(decimal, 10) == number


def test_prefix_for_wrong_base():
    with pytest.raises(ConversionError):
        parse_number("0xFF", 10)


def test_invalid_prefix_only():
    with pytest.raises(ConversionError):
        parse_number("0x", 16)
