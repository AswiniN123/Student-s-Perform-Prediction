import csv
from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestRegressor

FEATURES = [
    "Gender",
    "Age",
    "Location",
    "famsize",
    "traveltime",
    "studytime",
    "failures",
    "paid",
    "activities",
    "nursery",
    "higher",
    "internet",
    "freetime",
    "health",
]

VALUE_MAPS = {
    "Gender": {"F": 0, "M": 1},
    "Location": {"R": 0, "U": 1},
    "famsize": {"GT3": 0, "LE3": 1},
    "paid": {"no": 0, "yes": 1},
    "activities": {"no": 0, "yes": 1},
    "nursery": {"no": 0, "yes": 1},
    "higher": {"no": 0, "yes": 1},
    "internet": {"no": 0, "yes": 1},
}


def _to_number(feature, value):
    mapped_values = VALUE_MAPS.get(feature)
    if mapped_values:
        return mapped_values[value]
    return float(value)


def train_model():
    data_path = Path(__file__).resolve().parent.parent / "data" / "train.csv"
    rows = []
    targets = []

    with data_path.open(newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append([_to_number(feature, row[feature]) for feature in FEATURES])
            targets.append(float(row["Score"]))

    model = RandomForestRegressor(n_estimators=50, random_state=109)
    model.fit(rows, targets)
    return model


def load_model():
    model_path = Path(__file__).resolve().parent.parent / "model" / "trained_model.joblib"

    if model_path.exists():
        return joblib.load(model_path)

    model = train_model()
    model_path.parent.mkdir(exist_ok=True)
    joblib.dump(model, model_path)
    return model
