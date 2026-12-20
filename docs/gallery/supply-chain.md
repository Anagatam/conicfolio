# Supply Chain, Freight & Fleet Logistics — Live API Visual Gallery

Accelerating seasonal demand volatility, multi-year capex cycles, bullwhip quantile elasticity, global trade correlation spillover, geospatial multi-vehicle routing, and distribution network design.

> **End-to-End Uncertainty Handoff:** Feed Krama's calibrated `q10–q90` demand bands and Sankhya's demand elasticities directly into Parama's routing and network-design APIs.

---

## 1. Krama · 18-Month Accelerating Seasonal Capacity Forecast (Aviation Demand)

Tracks expanding seasonal volatility, summer spikes, holiday shoulders, and winter troughs across 18 held-out months (`94.4%` empirical coverage on `80%` band, `4.45%` MAPE, `0` crossings, `43 ms`).

![1. Krama · 18-Month Accelerating Seasonal Capacity Forecast (Aviation Demand)](../assets/gallery/scm_krama_01_aviation_demand.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_monthly_capacity_volume.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["volume"].tolist(), "horizon": 18, "seasonal_period": 12},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(18), q["q10"], q["q90"], alpha=0.28)
plt.plot(q["q50"], color="#1D4ED8", lw=2.4); plt.show()
```

---

## 2. Krama · Multi-Year Capital-Goods & Inventory Demand Envelope Across Cycle Shock

19-quarter safety-stock demand envelope spanning an entire macro contraction (`89.5%` / `17/19` quarters inside the `80%` calibrated band, `0` crossings, `95 ms`).

![2. Krama · Multi-Year Capital-Goods & Inventory Demand Envelope Across Cycle Shock](../assets/gallery/scm_krama_02_us_inventory_cycle.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_quarterly_orders.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "series": df["orders"].tolist(),
        "X": df[["macro_driver_1", "macro_driver_2"]].values.tolist(),
        "X_future": future_drivers.tolist(),
        "horizon": 19,
        "seasonal_period": 4,
    },
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(19), q["q10"], q["q90"], alpha=0.26)
plt.plot(q["q50"], color="#1D4ED8"); plt.show()
```

---

## 3. Sankhya · Bullwhip Demand-to-Inventory Amplification Quantiles

Quantile regression (`q10`, `q50`, `q90`) across `n = 202` real quarterly observations (`7.2 ms`), proving that upstream inventory orders amplify consumer demand swings by `1.62×` at median and `2.36×` in upper surge tails.

![3. Sankhya · Bullwhip Demand-to-Inventory Amplification Quantiles](../assets/gallery/scm_sankhya_01_freight_quantile.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_demand_and_orders.csv")
X = df[["consumer_growth_pct"]].values.tolist()
y = df["inventory_order_growth_pct"].tolist()

for tau, col in [(0.10, "#0F766E"), (0.50, "#1B1464"), (0.90, "#6D28D9")]:
    resp = requests.post(
        "https://api.conicfolio.com/v1/sankhya/fit",
        headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
        json={"model": "quantile", "tau": tau, "X": X, "y": y},
        timeout=30,
    ).json()
    b0, b1 = resp["params"]
    print(f"q{int(tau*100)} bullwhip slope = {b1:.2f}x")
```

---

## 4. Sankhya · Global Trade, Energy & Currency Spillover Correlation Matrix

Verified positive semi-definite cross-corridor correlation matrix (`n = 751` trading days through Dec 16, 2026, minimum eigenvalue `0.035`), revealing currency-hedging and regional trade co-movement.

![4. Sankhya · Global Trade, Energy & Currency Spillover Correlation Matrix](../assets/gallery/scm_sankhya_02_cross_region_corr.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_trade_corridor_returns.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya:describe",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"X": df.values.tolist(), "columns": list(df.columns), "include_correlation": True},
    timeout=30,
).json()

plt.imshow(resp["correlation_matrix"], cmap="RdBu_r", vmin=-1, vmax=1)
plt.colorbar(); plt.show()
```

---

## 5. Parama · Certified Multi-Vehicle Fleet Routing Across 25 Manhattan Landmarks

Balanced 5-vehicle capacitated dispatch across 25 real NYC landmark coordinates (`49.1 km` total fleet distance — `20.6%` shorter than greedy nearest-neighbor in `55.2 ms`, `Certify-Parama: PASS`).

![5. Parama · Certified Multi-Vehicle Fleet Routing Across 25 Manhattan Landmarks](../assets/gallery/scm_parama_01_manhattan_routes.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/routing/last-mile:dispatch",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "depot": [0.0, 0.0],
        "num_vehicles": 5,
        "vehicle_capacity": 12.0,
        "stops": [
            {"id": "S1", "x": -1.99, "y": -5.22, "demand": 2.0, "tw_start": 0, "tw_end": 480},
            {"id": "S2", "x": -1.51, "y": -4.77, "demand": 3.0, "tw_start": 0, "tw_end": 480},
            # ... remaining stops from your dispatch feed
        ],
    },
    timeout=30,
).json()

print("Status:", resp["status"], "Total km:", resp["total_distance"], "SHA-256:", resp["certificate_sha256"][:12])
```

---

## 6. Parama · Certified Capacitated Distribution Network Design (8 Hubs → 18 Regions)

Selects the exact cost-minimizing subset of 5 regional warehouses out of 8 candidates (`$430,694` total fixed + transport cost, `0.00%` proven optimality gap in `53.3 ms`).

![6. Parama · Certified Capacitated Distribution Network Design (8 Hubs → 18 Regions)](../assets/gallery/scm_parama_02_cfl_network.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/supply-chain/network:design",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "fixed_costs": [42000, 38000, 34000, 36000, 31000, 44000, 33000, 29000],
        "capacities": [520, 480, 460, 450, 400, 440, 380, 500],
        "demands": [95, 110, 72, 124, 88, 64, 102, 115, 79, 91, 84, 108, 67, 119, 93, 76, 105, 81],
        "ship_costs": your_hub_to_region_cost_matrix,
    },
    timeout=30,
).json()

print("Opened hubs:", resp["open_facilities"], "Optimality gap:", resp["optimality_gap"])
```

---
