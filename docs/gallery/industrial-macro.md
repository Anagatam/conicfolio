# Industrial Manufacturing, Space Cycles & Macroeconomics — Live API Visual Gallery

Multi-decade solar radiation cycles, 4-year exogenous macroeconomic forecasts, exact 1D roll cutting-stock blueprints, and shop-floor job scheduling.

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
