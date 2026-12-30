# Pricing Elasticity Playground

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Linear%20Algebra-013243)
![Analytics](https://img.shields.io/badge/Analytics-Pricing-8E5C32)

A reproducible synthetic-store experiment that estimates price elasticity with a simple log-log least-squares model.

## What this project demonstrates

- Synthetic panel-data generation
- Log-log regression without external ML dependencies
- Promotion indicator modeling
- Approximate coefficient standard errors
- Clear distinction between association and causal impact

## Model

```text
log(units) =
  intercept
  + elasticity * log(price)
  + promotion coefficient
  + store effect
  + random noise
```

The coefficient on log price is reported as the estimated price elasticity.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Project structure

```text
pricing-elasticity-playground/
|-- main.py
|-- requirements.txt
`-- README.md
```

## Limitations

This is a synthetic association study, not a causal experiment or a production pricing policy. Real elasticity analysis must account for seasonality, stockouts, competition and endogeneity.
