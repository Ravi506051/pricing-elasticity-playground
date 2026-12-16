"""Estimate price elasticity on a synthetic panel with a simple log-log model."""
import numpy as np


def make_experiment(seed: int = 53, stores: int = 12, weeks: int = 20):
    rng = np.random.default_rng(seed)
    store = np.repeat(np.arange(stores), weeks)
    week = np.tile(np.arange(weeks), stores)
    price = rng.uniform(8, 18, stores * weeks)
    promotion = rng.binomial(1, 0.22, stores * weeks)
    store_effect = rng.normal(0, 0.18, stores)[store]
    log_units = (4.1 - 1.35 * np.log(price) + 0.24 * promotion
                 + store_effect + rng.normal(0, 0.16, len(price)))
    units = np.exp(log_units)
    return store, week, price, promotion, units


def fit_elasticity(price: np.ndarray, promotion: np.ndarray, units: np.ndarray):
    x = np.column_stack([np.ones(len(price)), np.log(price), promotion])
    y = np.log(units)
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    residual = y - x @ beta
    dof = max(len(y) - x.shape[1], 1)
    variance = float(residual @ residual) / dof
    covariance = variance * np.linalg.pinv(x.T @ x)
    standard_error = float(np.sqrt(covariance[1, 1]))
    return beta, standard_error


def main() -> None:
    store, week, price, promotion, units = make_experiment()
    beta, se = fit_elasticity(price, promotion, units)
    print(f"Synthetic observations: {len(units)} across {len(np.unique(store))} stores")
    print(f"Estimated price elasticity: {beta[1]:.2f} (approx. SE {se:.2f})")
    print(f"Promotion coefficient in log-units: {beta[2]:.2f}")
    print("\nInterpretation: a 1% price increase is associated with an estimated "
          f"{beta[1]:.2f}% change in units in this demo.")
    print("Synthetic results are not a pricing recommendation or causal estimate.")


if __name__ == "__main__":
    main()
