"""Trains the model and saves it to model.joblib. Run: python train.py"""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor, VotingRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import make_scorer, median_absolute_error, r2_score
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder

from fields import CHOICES, COLUMNS, NUMBERS

HERE = Path(__file__).parent
METRICS = {"R2 on log rent": make_scorer(lambda y, p: r2_score(np.log(y), np.log(p))), "typical error (%)": make_scorer(lambda y, p: 100 * median_absolute_error(np.ones(len(y)), p / y))}


def load_data():
    data = pd.read_csv(HERE / "data" / "house_rent.csv", encoding="utf-8-sig")
    floor = data["Floor"].str.split(" out of ").str[0]
    data["Floor"] = floor.replace({"Ground": "0", "Upper Basement": "-1", "Lower Basement": "-1"}).astype(int)
    # Logs suit prices: rents run from a few thousand to over a million.
    return data[COLUMNS], data["Rent"]


def build_model():
    prepare = ColumnTransformer([
        ("numbers", SimpleImputer(strategy="median"), NUMBERS),
        ("choices", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), CHOICES),
    ])
    estimator = TransformedTargetRegressor(
        VotingRegressor([
            ("linear", LinearRegression()),
            ("forest", RandomForestRegressor(n_estimators=60, min_samples_leaf=4, random_state=42)),
            ("boosting", GradientBoostingRegressor(random_state=42)),
        ]),
        func=np.log,
        inverse_func=np.exp,
    )
    return Pipeline([("prepare", prepare), ("model", estimator)])


def main():
    x, y = load_data()
    folds = KFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(build_model(), x, y, cv=folds, scoring=METRICS)
    for name in METRICS:
        print(f"{name}: {abs(scores[f'test_{name}'].mean()):.3f}")
    joblib.dump(build_model().fit(x, y), HERE / "model.joblib", compress=3)


if __name__ == "__main__":
    main()
