# Industrial Manufacturing, Space Cycles & Macroeconomics — Live API Visual Gallery

Multi-decade solar radiation cycles, 4-year exogenous macroeconomic forecasts, 50-year Okun's Law & Phillips Curve structural econometrics, exact 1D roll cutting-stock blueprints, and shop-floor job scheduling.

> **Industrial Precision & Macroeconomic Rigor:** From sub-millisecond factory cutting patterns (`0.00%` proven optimality gap) to 50-year structural policy inference and multi-machine shop-floor scheduling.

---

## 1. Krama · 22-Year Nonlinear Solar Cycle Forecast (Space & SatCom Radiation Benchmark)

Forecasts two complete 11-year solar sunspot cycles out-of-sample (`95 ms`, `0` crossings) — demonstrating non-linear periodic oscillation tracking for satellite link-budget and grid-geomagnetic planning.

![1. Krama · 22-Year Nonlinear Solar Cycle Forecast (Space & SatCom Radiation Benchmark)](../assets/gallery/ind_krama_01_sunspots_cycle.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_annual_solar_index.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["activity"].tolist(), "horizon": 22, "seasonal_period": 11},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(22), q["q10"], q["q90"], alpha=0.28)
plt.plot(q["q50"], color="#1D4ED8", lw=2.4); plt.show()
```

---

## 2. Krama · 4-Year Exogenous Macroeconomic Real GDP Forecast

16-quarter out-of-sample forecast on real US Federal Reserve Quarterly GDP with real macroeconomic drivers (`0.23%` MAPE, `100.0%` band coverage, `0` crossings, `133 ms`).

![2. Krama · 4-Year Exogenous Macroeconomic Real GDP Forecast](../assets/gallery/ind_krama_02_macro_gdp_exog.png)

```python
import os, requests, pandas as pd

df = pd.read_csv("your_macro_panel.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "series": df["realgdp"].tolist(),
        "X": df[["realcons", "realinv", "realgovt", "realdpi"]].values.tolist(),
        "X_future": future_macro.tolist(),
        "horizon": 16,
        "seasonal_period": 4,
    },
    timeout=30,
).json()
print("Certify-Forecast:", resp["certify_report"]["status"])
```

---

## 3. Sankhya · 50-Year US Okun's Law Tail-Risk Quantile Regression (n = 202 Quarters)

Joint `q10 / q50 / q90` estimation across 50 years of Federal Reserve quarterly data (`11.4 ms`, all slopes `p < 1e-6`), exposing asymmetric unemployment surges in contraction tails.

![3. Sankhya · 50-Year US Okun's Law Tail-Risk Quantile Regression (n = 202 Quarters)](../assets/gallery/ind_sankhya_01_okun_quantiles.png)

```python
import os, requests, pandas as pd

df = pd.read_csv("your_macro_okun.csv")
for tau in [0.10, 0.50, 0.90]:
    resp = requests.post(
        "https://api.conicfolio.com/v1/sankhya/fit",
        headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
        json={"model": "quantile", "tau": tau, "X": df[["gdp_growth"]].values.tolist(), "y": df["d_unemp"].tolist()},
        timeout=30,
    ).json()
    print(f"q{int(tau*100)} slope={resp['params'][1]:.4f} p={resp['p_values'][1]:.2e}")
```

---

## 4. Sankhya · Structural Flattening of the US Phillips Curve Across Monetary Regimes

Two-regime `HC3` nonlinear regression (`n = 203` quarters, `0.90 ms`), contrasting the steep 1959–1983 inflation regime against the anchored 1984–2009 regime.

![4. Sankhya · Structural Flattening of the US Phillips Curve Across Monetary Regimes](../assets/gallery/ind_sankhya_02_phillips_curve.png)

```python
import os, requests, numpy as np, pandas as pd

df = pd.read_csv("your_unemp_inflation.csv")
u = df["unemp"].values
X = np.column_stack([u, 1.0 / u]).tolist()
resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "ols", "X": X, "y": df["infl"].tolist(), "vcov": "HC3"},
    timeout=30,
).json()
print("Phillips curve params:", resp["params"], "SE:", resp["se"])
```

---

## 5. Parama · Certified Optimal Industrial Roll Cutting Blueprint (1,713 Orders)

Fulfills 1,713 industrial roll orders across 5 widths using exactly `496` master rolls (matching the theoretical integer lower bound — `0.00%` proven optimality gap, `98.41%` material yield, solved in `0.76 ms`).

![5. Parama · Certified Optimal Industrial Roll Cutting Blueprint (1,713 Orders)](../assets/gallery/ind_parama_01_cutting_stock.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/packing/cutting-stock:solve",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "roll_width": 1000.0,
        "item_widths": [450.0, 360.0, 310.0, 220.0, 140.0],
        "item_demands": [97, 610, 395, 211, 400],
    },
    timeout=30,
).json()

print("Rolls used:", resp["rolls_used"], "Yield %:", resp["material_utilization_pct"], "Gap:", resp["optimality_gap"])
```

---

## 6. Parama · Certified Flexible Job-Shop Schedule with Maintenance Blackouts

Sequences 5 multi-stage manufacturing jobs across 4 flexible machines with mandatory setup buffers and preventive maintenance blackouts (`107 min` optimal makespan, `85.5%` machine utilization, `0.00%` gap in `9.4 ms`).

![6. Parama · Certified Flexible Job-Shop Schedule with Maintenance Blackouts](../assets/gallery/ind_parama_02_jobforge_gantt.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/manufacturing/job-shop:schedule",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "num_machines": 4,
        "setup_time_default": 3,
        "maintenance_windows": [{"machine": 1, "start": 38, "end": 58}, {"machine": 2, "start": 62, "end": 78}],
        "jobs": your_multi_stage_job_operations,
    },
    timeout=30,
).json()

print("Optimal makespan:", resp["makespan"], "Gap:", resp["optimality_gap"], "SHA-256:", resp["certificate_sha256"][:12])
```

---
