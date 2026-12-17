"""Web page for the model. Run: python app.py"""

import math
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

from fields import COLUMNS, FIELDS

app = Flask(__name__)
model = joblib.load(Path(__file__).parent / "model.joblib")


def read_form(form):
    """Returns the checked values, or raises ValueError with a message for the visitor."""
    values = {}
    for field in FIELDS:
        raw = form.get(field["name"], "").strip()
        if field["kind"] == "choice":
            if raw not in field["options"]:
                raise ValueError(f"Please choose a value for “{field['label']}”.")
            values[field["name"]] = raw
            continue
        try:
            number = float(raw)
        except ValueError:
            number = math.nan
        # A missing number fails this check too.
        if not field["min"] <= number <= field["max"]:
            raise ValueError(f"“{field['label']}” must be between {field['min']} and {field['max']}.")
        values[field["name"]] = number
    return values


def predict(values):
    row = pd.DataFrame([values], columns=COLUMNS)
    rent = float(model.predict(row)[0])
    return {"headline": f"₹{round(rent, -2):,.0f} a month", "detail": "Estimated from 2022 listings."}


@app.route("/", methods=["GET", "POST"])
def home():
    entered = {field["name"]: str(field["default"]) for field in FIELDS}
    result = error = None
    if request.method == "POST":
        entered |= request.form.to_dict()
        try:
            result = predict(read_form(request.form))
        except ValueError as problem:
            error = str(problem)
    page = render_template("index.html", fields=FIELDS, entered=entered, result=result, error=error)
    return page, 400 if error else 200


if __name__ == "__main__":
    app.run(port=5003)
