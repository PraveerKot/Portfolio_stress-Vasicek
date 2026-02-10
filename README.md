
# Portfolio Stress Testing — One‑Factor Vasicek (Credit) + Market Shock Overlay

**Why it fits GRM (QDAP):** Regulatory & internal stress tests require scenario design, loss estimation, and capital metrics. This project simulates portfolio loss under macro shocks and computes VaR/ES with governance‑friendly reporting.

**Highlights**
- One‑factor Vasicek credit model for correlated defaults with PD/LGD/Rho per obligor.
- Scenario shocks that shift systematic factor and PD term structures (e.g., GDP ↓, Unemployment ↑).
- Portfolio VaR / Expected Shortfall, capital shortfall vs. target CET1.
- Reproducible seeds + unit tests.

## Quick Start
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python src/run_stress.py --n 5000 --scenario severe
python src/report.py  # writes charts to ./out
```
