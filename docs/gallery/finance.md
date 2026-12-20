# Quantitative Finance & Capital Markets — Live API Visual Gallery

Calibrated market risk cones, volatility clustering, cross-asset attribution, efficient frontiers, and equal-risk-contribution allocation — computed statelessly via the conicfolio HTTPS API.

> **Computation-Only Notice:** All finance examples demonstrate deterministic numerical computation on caller-supplied BYOD market arrays (`pip install conicfolio`). `conicfolio` does not redistribute licensed market data and does not provide investment, financial, or trading advice.

---

## 1. Krama · 21-Trading-Day Calibrated Market Density Cone (Nasdaq-100 ETF)

Real daily closes through **December 16, 2026** evaluated over 21 held-out trading days (`95.2%` empirical coverage / `20/21` days on the `80%` calibrated risk band, `3.24%` MAPE, `0` quantile crossings, `174 ms`, `Certify-Forecast: PASS`).

![1. Krama · 21-Trading-Day Calibrated Market Density Cone (Nasdaq-100 ETF)](../assets/gallery/fin_krama_01_qqq_cone.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

# Load your own BYOD daily close CSV (zero data stored by conicfolio)
df = pd.read_csv("your_market_closes.csv", parse_dates=["Date"]).sort_values("Date")
series = df["Close"].tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": series, "horizon": 21, "seasonal_period": 5, "mode": "auto"},
    timeout=30,
).json()

q = resp["quantiles"]  # Calibrated non-crossing q10..q90 bands + SHA-256 receipt
h = range(len(q["q50"]))
plt.fill_between(h, q["q10"], q["q90"], alpha=0.25, label="q10–q90 (80% risk band)")
plt.plot(h, q["q50"], color="#1D4ED8", lw=2.4, label="Krama median (q50)")
plt.title("Krama 21-Day Calibrated Density Cone (Computation-Only)")
plt.legend(); plt.show()
```

---

## 2. Krama · 30-Trading-Day Fixed-Income Credit Envelope (Investment-Grade Bonds)

Real daily bond ETF closes through **December 16, 2026** (`100.0%` coverage / `30/30` trading days inside the `80%` band, `0.47%` MAPE, `0` crossings, `129 ms`).

![2. Krama · 30-Trading-Day Fixed-Income Credit Envelope (Investment-Grade Bonds)](../assets/gallery/fin_krama_02_lqd_rates_cone.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_bond_etf.csv", parse_dates=["Date"]).sort_values("Date")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["Close"].tolist(), "horizon": 30, "seasonal_period": 5},
    timeout=30,
).json()

q = resp["quantiles"]
print("Certify-Forecast:", resp["certify_report"]["status"], "SHA-256:", resp["manifest_sha256"][:12])
plt.fill_between(range(30), q["q10"], q["q90"], alpha=0.25)
plt.plot(q["q50"], lw=2.2); plt.show()
```

---

## 3. Sankhya · Conditional Volatility Clustering on Daily Equity Returns

Estimated live across `n = 751` daily log-returns through **December 16, 2026** (`3.6 ms`, `Certify-Stat: PASS`), tracking sharp volatility stress regimes (`65.3%` peak annualized vol) cleanly against a 21-day realized baseline.

![3. Sankhya · Conditional Volatility Clustering on Daily Equity Returns](../assets/gallery/fin_sankhya_01_garch_vol.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_equity_index.csv", parse_dates=["Date"]).sort_values("Date")
log_returns_pct = (np.diff(np.log(df["Close"].values)) * 100.0).tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "garch", "y": log_returns_pct},
    timeout=30,
).json()

ann_vol = np.sqrt(resp["extras"]["conditional_variance"]) * np.sqrt(252)
plt.plot(df["Date"].iloc[1:], ann_vol, color="#6D28D9", lw=2.0)
plt.ylabel("Annualized Volatility (%)"); plt.show()
```

---

## 4. Sankhya · Heteroskedasticity-Robust (HC3) Cross-Asset Factor Attribution

Multivariate `HC3` robust inference across 8 real market ETFs (`n = 751` trading days through Dec 16, 2026, `R² = 0.792`, `6.9 ms`), isolating statistically significant credit, equity, FX, and duration drivers from noise.

![4. Sankhya · Heteroskedasticity-Robust (HC3) Cross-Asset Factor Attribution](../assets/gallery/fin_sankhya_02_factor_forest.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

rets = pd.read_csv("your_multi_asset_returns.csv")  # columns: target + factor ETFs
X = rets.drop(columns=["target"]).values
X = ((X - X.mean(0)) / X.std(0)).tolist()
y = ((rets["target"].values - rets["target"].mean()) / rets["target"].std()).tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "ols", "X": X, "y": y, "vcov": "HC3"},
    timeout=30,
).json()

betas, ses = resp["params"][1:], resp["se"][1:]
plt.errorbar(betas, range(len(betas)), xerr=[1.96 * s for s in ses], fmt="o")
plt.axvline(0, ls="--"); plt.show()
```

---

## 5. Parama · Certified Multi-Asset Efficient Frontier & Max-Sharpe Tangency

24 exact frontier allocations + certified Max-Sharpe tangency (`0.80` Sharpe at `12.9%` volatility) computed across 8 real ETFs through Dec 16, 2026 in `1.9 ms` (`Certify-Parama: PASS`).

![5. Parama · Certified Multi-Asset Efficient Frontier & Max-Sharpe Tangency](../assets/gallery/fin_parama_01_efficient_frontier.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

rets = pd.read_csv("your_etf_returns.csv")
mu = (rets.mean().values * 252.0).tolist()
cov = (rets.cov().values * 252.0).tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/portfolio:frontier:homotopy",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"universe": list(rets.columns), "expected_returns": mu, "covariance_matrix": cov, "n_points": 24, "w_max": 0.40},
    timeout=30,
).json()

vols = [p["volatility"] * 100 for p in resp["frontier"]]
exps = [p["expected_return"] * 100 for p in resp["frontier"]]
plt.plot(vols, exps, color="#0F766E", lw=2.5); plt.xlabel("Volatility (%)"); plt.ylabel("Return (%)"); plt.show()
```

---

## 6. Parama · Certified Equal-Risk-Contribution Allocation vs. Naive 1/N

Equalizes realized marginal risk across all 8 asset classes (`12.5%` each, max deviation `0.25%`) in `1.91 ms` — eliminating the severe equity risk concentration hidden inside naive equal-weight allocations.

![6. Parama · Certified Equal-Risk-Contribution Allocation vs. Naive 1/N](../assets/gallery/fin_parama_02_risk_parity_alloc.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

rets = pd.read_csv("your_etf_returns.csv")
cov = (rets.cov().values * 252.0).tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/portfolio:risk_parity:optimize",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"universe": list(rets.columns), "covariance_matrix": cov},
    timeout=30,
).json()

w = np.array(resp["weights"])
C = np.array(cov)
rc = (w * (C @ w)) / (w @ C @ w) * 100
plt.bar(rets.columns, rc, color="#0F766E"); plt.ylabel("Realized Risk Contribution (%)"); plt.show()
```

---
