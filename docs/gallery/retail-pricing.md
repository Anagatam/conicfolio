# Retail, Consumer Pricing & Marketing Mix — Live API Visual Gallery

Calibrated CPI inflation and household demand forecasts, product attribute attribution, income-to-spending quantile elasticities, constrained SKU markdown ladders, and diminishing-return marketing budget allocation.

> **Closed-Loop Revenue Intelligence:** Measure true price and channel elasticities with Sankhya, project seasonal demand bands with Krama, and lock optimal price ladders and ad budgets with Parama.

---

## 1. Krama · 16-Quarter Consumer Price Index (CPI) Calibrated Inflation Forecast

4-year out-of-sample inflation index trajectory (`100.0%` coverage on `80%` calibrated band, `0.76%` MAPE, `0` quantile crossings, `Certify-Forecast: PASS`).

![1. Krama · 16-Quarter Consumer Price Index (CPI) Calibrated Inflation Forecast](../assets/gallery/ret_krama_01_cpi_price_index.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_quarterly_cpi.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["cpi"].tolist(), "horizon": 16, "seasonal_period": 4, "mode": "deep"},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(16), q["q10"], q["q90"], alpha=0.28)
plt.plot(q["q50"], color="#1D4ED8", lw=2.4); plt.show()
```

---

## 2. Krama · 16-Quarter Household Consumption Expenditure Forecast

Exogenous consumer-spending forecast conditioned on real disposable income and rates (`100.0%` band coverage, `0.28%` MAPE, `0` crossings, `79 ms`).

![2. Krama · 16-Quarter Household Consumption Expenditure Forecast](../assets/gallery/ret_krama_02_consumer_spend.png)

```python
import os, requests, pandas as pd

df = pd.read_csv("your_consumer_spend.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "series": df["spending"].tolist(),
        "X": df[["income", "rates"]].values.tolist(),
        "X_future": future_macro.tolist(),
        "horizon": 16,
        "seasonal_period": 4,
    },
    timeout=30,
).json()
print("Median 16Q forecast:", resp["quantiles"]["q50"][-1])
```

---

## 3. Sankhya · Consumer Product Formulation Attribution (n = 178 Real Beverage Study)

Heteroskedasticity-robust (`HC3`) attribute regression (`R² = 0.567`, `0.57 ms`), cleanly separating statistically significant product formulation drivers (`p < 0.01`) from non-significant noise.

![3. Sankhya · Consumer Product Formulation Attribution (n = 178 Real Beverage Study)](../assets/gallery/ret_sankhya_01_wine_quality_drivers.png)

```python
import os, requests, pandas as pd

df = pd.read_csv("your_product_attributes.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "ols", "X": df.drop(columns=["score"]).values.tolist(), "y": df["score"].tolist(), "vcov": "HC3"},
    timeout=30,
).json()
print("R2:", resp["fit_metrics"]["r2"], "Certify-Stat:", resp["certify_stat"]["status"])
```

---

## 4. Sankhya · Household Income-to-Spending Elasticity Quantiles (n = 202 Quarters)

Estimates marginal propensity to consume across spending deciles (`q10`, `q50`, `q90`) in `7.8 ms` (`median MPC = 0.32`), revealing heterogeneous shopper sensitivity across economic regimes.

![4. Sankhya · Household Income-to-Spending Elasticity Quantiles (n = 202 Quarters)](../assets/gallery/ret_sankhya_02_price_quantile.png)

```python
import os, requests, pandas as pd

df = pd.read_csv("your_income_spending.csv")
for tau in [0.10, 0.50, 0.90]:
    resp = requests.post(
        "https://api.conicfolio.com/v1/sankhya/fit",
        headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
        json={"model": "quantile", "tau": tau, "X": df[["income_growth"]].values.tolist(), "y": df["spend_growth"].tolist()},
        timeout=30,
    ).json()
    print(f"tau={tau:.2f} -> MPC={resp['params'][1]:.2f}")
```

---

## 5. Parama · Certified Optimal Retail Price & Markdown Ladder Across 6 SKUs

Optimizes SKU-level markdowns and price increases under inventory caps and sell-through floors (`$166,562` gross margin, `+7.02%` lift over list prices, `100.0%` sell-through in `0.20 ms`).

![5. Parama · Certified Optimal Retail Price & Markdown Ladder Across 6 SKUs](../assets/gallery/ret_parama_01_pricecurve_ladder.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/pricing/markdown:optimize",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "min_sell_through_pct": 75.0,
        "max_markdown_pct": 40.0,
        "skus": [
            {"sku": "Outerwear Coat", "base_price": 185, "unit_cost": 62, "base_demand": 220, "elasticity": -1.75, "inventory": 290},
            {"sku": "Running Shoe",   "base_price": 130, "unit_cost": 44, "base_demand": 410, "elasticity": -2.10, "inventory": 520},
            # ... remaining catalog SKUs
        ],
    },
    timeout=30,
).json()

print("Gross margin:", resp["total_gross_margin"], "Lift %:", resp["margin_lift_vs_base_pct"])
```

---

## 6. Parama · Certified Diminishing-Return Marketing Mix Allocation ($650k Budget)

Equalizes marginal ROAS across 5 diminishing-return ad channels (`1,056` expected conversions, `+3.0%` lift vs. uniform spend, duality gap `< 1e-12` in `0.41 ms`).

![6. Parama · Certified Diminishing-Return Marketing Mix Allocation ($650k Budget)](../assets/gallery/ret_parama_02_mediacone_mmm.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/pricing/media-mix:optimize",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "total_budget": 650.0,
        "channels": [
            {"name": "Paid Search",     "gain": 260, "saturation_scale": 55,  "adstock_decay": 0.15, "min_spend": 40, "max_spend": 380},
            {"name": "Paid Social",     "gain": 215, "saturation_scale": 75,  "adstock_decay": 0.25, "min_spend": 30, "max_spend": 360},
            {"name": "Connected TV",    "gain": 190, "saturation_scale": 110, "adstock_decay": 0.45, "min_spend": 25, "max_spend": 320},
            {"name": "Programmatic",    "gain": 135, "saturation_scale": 65,  "adstock_decay": 0.10, "min_spend": 20, "max_spend": 250},
            {"name": "Creator / Video", "gain": 175, "saturation_scale": 85,  "adstock_decay": 0.30, "min_spend": 20, "max_spend": 280},
        ],
    },
    timeout=30,
).json()

for al in resp["allocations"]:
    print(f"{al['channel']:16s} spend=${al['spend']:.1f}k  marginal_roas={al['marginal_roas']:.3f}")
```

---
