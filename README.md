# Rent Estimator

Estimates the monthly rent of a home in six Indian cities with an ensemble of linear regression, random forest and gradient boosting.

![Screenshot](docs/screenshot.png)

## Run it

You need Python 3.13.

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5003.

## Accuracy

Average of 5-fold cross-validation, where each record is scored by a model that never saw it:

- R2 on log rent: 0.828
- Typical error (%): 21.955

The listings are from 2022, so today's rents will be higher.

## Train it again

```bash
python train.py
```

This reads `data/house_rent.csv`, prints the scores above and saves `model.joblib`.

## Tests

```bash
pip install pytest
python -m pytest
```

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `fields.py` | The questions on the form |
| `train.py` | Trains and scores the model |
| `notebooks/exploration.ipynb` | The first experiments that led to this app |

## Licence

Code: MIT, © 2026 Shabbir Ezzuddin Malegaonwala. The data set is a public one and belongs to its authors.
