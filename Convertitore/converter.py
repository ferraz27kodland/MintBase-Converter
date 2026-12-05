
import re

BASES = {
    2: "Binary",
    8: "Octal",
    10: "Decimal",
    16: "Hexadecimal",
}

DIGITS = {
    2: "01",
    8: "01234567",
    10: "0123456789",
    16: "0123456789ABCDEF",
}

MAX_INPUT_LENGTH = 4096

PREFIXES = {
    2: "0b",
    8: "0o",
    16: "0x",
}


class ConversionError(ValueError):
    """Raised when a number cannot be converted."""


def parse_number(value: str, base: int) -> int:
    if base not in BASES:
        raise ConversionError("Unsupported number base.")

    if not isinstance(value, str):
        raise ConversionError("Input must be a string.")

    value = value.strip().upper()

    if not value:
        raise ConversionError("Please enter a number.")

    if len(value) > MAX_INPUT_LENGTH:
        raise ConversionError("Input is too long.")

    sign = ""

    if value[0] in "+-":
        sign = value[0]
        value = value[1:]

    prefix = PREFIXES.get(base, "")

    if prefix and value.lower().startswith(prefix):
        value = value[2:]

    if not value:
        raise ConversionError("Invalid number.")

    allowed = DIGITS[base]

    if any(char not in allowed for char in value):
        raise ConversionError(
            f"Invalid digit for base {base}."
        )

    try:
        return int(sign + value, base)
    except ValueError as exc:
        raise ConversionError("Invalid number.") from exc


def format_number(number: int, base: int) -> str:
    if base not in BASES:
        raise ConversionError("Unsupported number base.")

    if number == 0:
        return "0"

    sign = "-" if number < 0 else ""
    number = abs(number)

    digits = DIGITS[base]
    result = []

    while number:
        number, remainder = divmod(number, base)
        result.append(digits[remainder])

    return sign + "".join(reversed(result))


def convert_number(value: str, source_base: int) -> dict:
    """
    Convert an input number into binary, octal,
    decimal and hexadecimal representations.
    """

    number = parse_number(value, source_base)

    return {
        "binary": format_number(number, 2),
        "octal": format_number(number, 8),
        "decimal": format_number(number, 10),
        "hexadecimal": format_number(number, 16),
        "source_base": source_base,
        "success": True,
    }
