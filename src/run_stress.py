
import numpy as np, argparse, json, os
from .model import Portfolio, vasicek_losses, var_es

SCENARIOS = {'baseline':0.0,'adverse':-1.0,'severe':-2.0}

def make_portfolio(n=1000, seed=0):
    rng = np.random.default_rng(seed)
    pd = rng.uniform(0.01, 0.08, n)
    lgd = rng.uniform(0.3, 0.6, n)
    ead = rng.uniform(5e5, 2e6, n)
    rho = rng.uniform(0.05, 0.25, n)
    return Portfolio(pd, lgd, ead, rho)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=10000)
    ap.add_argument('--scenario', choices=list(SCENARIOS.keys()), default='baseline')
    ap.add_argument('--seed', type=int, default=7)
    args = ap.parse_args()

    port = make_portfolio()
    df, losses = vasicek_losses(port, m=args.n, z_shift=SCENARIOS[args.scenario], seed=args.seed)
    q, es = var_es(losses)
    os.makedirs('out', exist_ok=True)
    with open('out/summary.json','w') as f:
        json.dump({'scenario':args.scenario,'VaR99':q,'ES99':es,'mean':float(df['loss'].mean())}, f, indent=2)
    print(q, es)

if __name__ == '__main__':
    main()
