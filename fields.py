"""The questions on the form. The same list drives training, checks and the page."""

FIELDS = [
    {
        "name": "City",
        "label": "City",
        "kind": "choice",
        "options": {
            "Bangalore": "Bangalore",
            "Chennai": "Chennai",
            "Delhi": "Delhi",
            "Hyderabad": "Hyderabad",
            "Kolkata": "Kolkata",
            "Mumbai": "Mumbai",
        },
        "default": "Mumbai",
    },
    {
        "name": "BHK",
        "label": "Bedrooms",
        "kind": "number",
        "min": 1,
        "max": 6,
        "step": 1,
        "default": 2,
    },
    {
        "name": "Bathroom",
        "label": "Bathrooms",
        "kind": "number",
        "min": 1,
        "max": 10,
        "step": 1,
        "default": 2,
    },
    {
        "name": "Size",
        "label": "Size (sq ft)",
        "kind": "number",
        "min": 100,
        "max": 8000,
        "step": 1,
        "default": 900,
    },
    {
        "name": "Floor",
        "label": "Floor",
        "kind": "number",
        "min": -1,
        "max": 80,
        "step": 1,
        "default": 2,
        "hint": "0 is ground, -1 is basement",
    },
    {
        "name": "Furnishing Status",
        "label": "Furnishing",
        "kind": "choice",
        "options": {
            "Unfurnished": "Unfurnished",
            "Semi-Furnished": "Semi-Furnished",
            "Furnished": "Furnished",
        },
        "default": "Semi-Furnished",
    },
    {
        "name": "Point of Contact",
        "label": "Listed by",
        "kind": "choice",
        "options": {
            "Contact Owner": "Owner",
            "Contact Agent": "Agent",
            "Contact Builder": "Builder",
        },
        "default": "Contact Owner",
    },
]

COLUMNS = [field["name"] for field in FIELDS]
CHOICES = [field["name"] for field in FIELDS if field["kind"] == "choice"]
NUMBERS = [field["name"] for field in FIELDS if field["kind"] == "number"]
