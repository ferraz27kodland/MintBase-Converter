
from flask import Flask, render_template, request, jsonify

from converter import (
    BASES,
    ConversionError,
    convert_number,
)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/convert")
def convert():
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Content-Type must be application/json."
        }), 415

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Invalid JSON payload."
        }), 400

    value = data.get("value")
    source_base = data.get("base")

    if not isinstance(value, str):
        return jsonify({
            "success": False,
            "error": "The number must be a string."
        }), 400

    # bool is a subclass of int in Python, so check exact type.
    if type(source_base) is not int or source_base not in BASES:
        return jsonify({
            "success": False,
            "error": "Select a valid number base."
        }), 400

    try:
        result = convert_number(value, source_base)
        return jsonify(result), 200

    except ConversionError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
