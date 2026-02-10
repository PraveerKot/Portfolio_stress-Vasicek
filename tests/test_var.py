
from src.model import Portfolio, vasicek_losses, var_es
import numpy as np

def test_var_es_runs():
    p = Portfolio(pd=np.full(100,0.05), lgd=np.full(100,0.45), ead=np.full(100,1e6), rho=np.full(100,0.1))
    df, losses = vasicek_losses(p, m=2000, z_shift=-1.0, seed=1)
    q, es = var_es(losses)
    assert q > 0 and es >= q
