# Pricing Elasticity Playground

A small log-log regression exercise for estimating the association between price and unit demand in a synthetic store panel.

**Stack:** Python ? NumPy ? regression ? pricing analytics

## Features

- Generates store-week price, promotion and sales observations.
- Fits a least-squares model in log units.
- Reports the price coefficient and an approximate standard error.
- Includes a promotion indicator in the regression.

## Method

The coefficient on log price is the estimated elasticity in this model. Store-level variation and random noise are part of the generated data.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Data

All observations are simulated in `main.py`; no retailer data is used.

## Limitations

The demo is not a causal experiment or a pricing recommendation. Real estimates need careful treatment of promotions, seasonality, stockouts and price selection.

## Repository layout

```text
.
??? main.py
??? requirements.txt
??? LICENSE
??? README.md
```
