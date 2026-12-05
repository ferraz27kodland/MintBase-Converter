
# MintBase Converter

A modern number-base conversion web application.

## Features

- Binary conversion (base 2)
- Octal conversion (base 8)
- Decimal conversion (base 10)
- Hexadecimal conversion (base 16)
- Negative number support
- Input validation
- Copy-to-clipboard functionality
- Responsive mint-green interface
- Automated tests

## Requirements

- Python 3.10+
- pip

## Installation

Clone or download the project.

Navigate to the project folder:

    cd MintBase-Converter

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Activate it on macOS/Linux:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Run the application

    python app.py

Open your browser:

    http://127.0.0.1:5000

## Run tests

    pytest -v

## API

Endpoint:

    POST /api/convert

Content-Type:

    application/json

Example request:

    {
        "value": "255",
        "base": 10
    }

Example response:

    {
        "binary": "11111111",
        "octal": "377",
        "decimal": "255",
        "hexadecimal": "FF",
        "source_base": 10,
        "success": true
    }

Supported source bases:

- 2: Binary
- 8: Octal
- 10: Decimal
- 16: Hexadecimal

## Error handling

Invalid digits, unsupported bases, empty
input and oversized values are rejected.

## License

Choose an appropriate license before distributing
or publishing the project.
