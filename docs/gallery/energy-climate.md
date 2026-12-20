# Energy Grids, Battery Storage & Climate Systems — Live API Visual Gallery

Seasonal atmospheric and ocean forecasts, harmonic residual anomaly detection, energy–rates spillover dynamics, certified AC optimal power flow, and 24-hour grid battery arbitrage.

> **Real Physical & Grid Standards:** Examples use peer-reviewed atmospheric/ocean observations and standard IEEE power-grid parameters — illustrating exact BYOD workflows for energy operators.

---

## 1. Krama · 24-Month Seasonal Calibrated Forecast (Atmospheric CO₂)

24-month out-of-sample forecast on monthly atmospheric observations (`95.8%` empirical coverage on the `80%` band, `0.42 ppm` MAE, `0` quantile crossings, `Certify-Forecast: PASS`).

![1. Krama · 24-Month Seasonal Calibrated Forecast (Atmospheric CO₂)](../assets/gallery/eng_krama_01_noaa_co2.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_monthly_emissions.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["value"].tolist(), "horizon": 24, "seasonal_period": 12, "mode": "deep"},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(24), q["q10"], q["q90"], alpha=0.25)
plt.plot(q["q50"], color="#1D4ED8", lw=2.3); plt.show()
```

---

## 2. Krama · 24-Month Asymmetric Ocean Temperature Wave Forecast (El Niño SST)

Captures multi-year nonlinear Tropical Pacific sea-surface temperature oscillations (`75.0%` coverage on `80%` band, `0.74 °C` MAE, `0` crossings) critical for seasonal hydro, wind, and cooling-load planning.

![2. Krama · 24-Month Asymmetric Ocean Temperature Wave Forecast (El Niño SST)](../assets/gallery/eng_krama_02_elnino_sst.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_monthly_ocean_temp.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["temp_c"].tolist(), "horizon": 24, "seasonal_period": 12, "mode": "deep"},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(24), q["q10"], q["q90"], alpha=0.28)
plt.plot(q["q50"], color="#1D4ED8", lw=2.4); plt.ylabel("Temperature (°C)"); plt.show()
```

---

## 3. Sankhya · Harmonic Secular-Trend Regression & Climate Anomaly Residuals

Separates secular quadratic drift and multi-harmonic seasonality (`R² = 0.99771`, residual `σ = 0.58 ppm`, `0.66 ms`) to pinpoint statistically significant `±2σ` anomaly excursions.

![3. Sankhya · Harmonic Secular-Trend Regression & Climate Anomaly Residuals](../assets/gallery/eng_sankhya_01_co2_trend_resid.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_monthly_climate.csv")
t = np.arange(len(df)) / 12.0
X = np.column_stack([t, t**2, np.sin(2*np.pi*t), np.cos(2*np.pi*t), np.sin(4*np.pi*t), np.cos(4*np.pi*t)]).tolist()

resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "ols", "X": X, "y": df["value"].tolist(), "vcov": "HC3"},
    timeout=30,
).json()

p = np.array(resp["params"])
resid = df["value"].values - (p[0] + np.array(X) @ p[1:])
plt.vlines(range(len(resid)), 0, resid, color="#6D28D9", alpha=0.6); plt.show()
```

---

## 4. Sankhya · Multivariate VAR(3) Dynamic Energy–Treasury Impulse Spillover

Live vector autoregression across `n = 751` daily crude-oil and 20Y Treasury returns (`2.17 ms`), quantifying multi-day cumulative cross-market shock propagation.

![4. Sankhya · Multivariate VAR(3) Dynamic Energy–Treasury Impulse Spillover](../assets/gallery/eng_sankhya_02_oil_rates_var.png)

```python
import os, requests, numpy as np, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_oil_and_rates.csv")  # columns: oil_ret_pct, rate_ret_pct
resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"model": "var", "X": df[["oil_ret_pct", "rate_ret_pct"]].values.tolist(), "lags": 3, "irf_horizon": 15},
    timeout=30,
).json()

irf = np.array(resp["extras"]["irf"])  # shape (16, 2, 2)
plt.plot(np.cumsum(irf[:, 1, 0]), marker="s", label="Treasury response to +1σ oil shock")
plt.legend(); plt.show()
```

---

## 5. Parama · Certified Optimal AC Power Dispatch Across 19 Load Regimes (IEEE 14-Bus)

Certified merit-order AC power dispatch across 19 demand levels (`19/19 OPTIMAL_VERIFIED`, `0.000%` max optimality gap, `0.80 ms` median solve) accounting for nonlinear AC line losses and voltage limits.

![5. Parama · Certified Optimal AC Power Dispatch Across 19 Load Regimes (IEEE 14-Bus)](../assets/gallery/eng_parama_01_ieee14_acopf.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/grid/acopf:dispatch",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "bus_loads_mw": [21.7, 94.2, 47.8, 7.6, 11.2, 29.5, 9.0, 3.5, 6.1, 13.5, 14.9],
        "gen_costs": [20.0, 26.0, 40.0],
        "gen_caps_mw": [130.0, 100.0, 95.0],
        "line_limits_mva": [150.0] * 11,
    },
    timeout=30,
).json()

print("Status:", resp["status"], "Dispatch MW:", resp["generation_mw"], "SHA-256:", resp["certificate_sha256"][:12])
```

---

## 6. Parama · Certified 24-Hour Grid Battery Storage (BESS) Arbitrage Schedule

Optimizes charging during midday solar price troughs and discharging during evening peaks for a `100 MWh / 25 MW` grid battery (`$9,997` daily arbitrage value, `92%` round-trip efficiency, solved in `1.9 ms`).

![6. Parama · Certified 24-Hour Grid Battery Storage (BESS) Arbitrage Schedule](../assets/gallery/eng_parama_02_bess_arbitrage.png)

```python
import os, requests, numpy as np, matplotlib.pyplot as plt

hourly_prices = [34,30,27,25,26,32,46,54,42,28,18,12,10,14,24,44,78,118,142,126,94,68,48,38]
resp = requests.post(
    "https://api.conicfolio.com/v1/grid/acopf:dispatch",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "bus_loads_mw": [60.0, 50.0, 40.0],
        "gen_costs": [22.0, 35.0, 65.0],
        "gen_caps_mw": [90.0, 60.0, 50.0],
        "line_limits_mva": [120.0, 120.0, 120.0],
        "bess_capacity_mwh": 100.0,
        "prices_by_hour": hourly_prices,
        "bess_efficiency": 0.92,
    },
    timeout=30,
).json()

net_mw = np.array(resp["bess_discharge_mw"]) - np.array(resp["bess_charge_mw"])
plt.bar(range(24), net_mw, color=["#0F766E" if x >= 0 else "#2563EB" for x in net_mw])
plt.ylabel("Net BESS Power (MW)"); plt.show()
```

---
