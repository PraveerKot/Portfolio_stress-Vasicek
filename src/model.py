
import numpy as np
import pandas as pd
from dataclasses import dataclass
from scipy.stats import norm

@dataclass
class Portfolio:
    pd: np.ndarray
    lgd: np.ndarray
    ead: np.ndarray
    rho: np.ndarray

def vasicek_losses(port: Portfolio, m: int, z_shift: float = 0.0, seed: int = 7):
    rng = np.random.default_rng(seed)
    n = len(port.pd)
    Z = rng.normal(0, 1, size=m) + z_shift
    eps = rng.normal(0, 1, size=(m, n))
    latent = (np.sqrt(port.rho) * Z[:,None] + np.sqrt(1-port.rho) * eps)
    thresh = norm.ppf(port.pd)
    defaults = (latent < thresh).astype(int)
    losses = (defaults * port.lgd * port.ead).sum(axis=1)
    return pd.DataFrame({'loss': losses}), losses

def var_es(losses, alpha=0.99):
    q = np.quantile(losses, alpha)
    es = losses[losses >= q].mean()
    return float(q), float(es)
