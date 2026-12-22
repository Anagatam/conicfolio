# Healthcare, Biostatistics & Hospital Operations — Live API Visual Gallery

Calibrated clinical progression stratification, public-health budget forecasting, HC3 biomarker inference, diagnostic ROC validation, sterile-turnover surgical OR block scheduling, and zero-clopening clinician rostering.

> **Statistical & Operational Notice:** Healthcare examples run strictly on public research datasets for statistical and operational computation. `conicfolio` does not provide medical, diagnostic, or clinical advice.

---

## 1. Krama · Out-of-Sample Calibrated Clinical Risk Stratification (n = 80 Held-Out Patients)

Split-conformal clinical progression bands ranked across 80 held-out patients (`83.8%` empirical coverage / `67/80` inside the `80%` band, `0` crossings, `7.0 ms`, `Certify-Forecast: PASS`).

![1. Krama · Out-of-Sample Calibrated Clinical Risk Stratification (n = 80 Held-Out Patients)](../assets/gallery/hlt_krama_01_clinical_horizon.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_clinical_cohort.csv")  # BYOD biomarkers + progression score
resp = requests.post(
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"X_train": X_tr.tolist(), "y_train": y_tr.tolist(), "X_test": X_te.tolist(), "interval": "conformal", "alpha": 0.20},
    timeout=30,
).json()

plt.fill_between(range(len(X_te)), resp["lower"], resp["upper"], alpha=0.28)
plt.plot(resp["point"], color="#1D4ED8", lw=2.3); plt.show()
```

---

## 2. Krama · 12-Quarter Public-Health & Civic Capacity Budget Forecast

3-year out-of-sample public-sector capacity expenditure forecast (`1.39%` MAPE, `0` quantile crossings, `Certify-Forecast: PASS`).

![2. Krama · 12-Quarter Public-Health & Civic Capacity Budget Forecast](../assets/gallery/hlt_krama_02_admissions_forecast.png)

```python
import os, requests, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("your_quarterly_capacity_series.csv")
resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={"series": df["expenditure"].tolist(), "horizon": 12, "seasonal_period": 4, "mode": "deep"},
    timeout=30,
).json()

q = resp["quantiles"]
plt.fill_between(range(12), q["q10"], q["q90"], alpha=0.28)
plt.plot(q["q50"], color="#1D4ED8", lw=2.4); plt.show()
```

---

## 5. Parama · Certified Surgical OR Block Schedule with Sterile Turnover (10 Cases · 4 ORs)

Minimizes operating-day makespan (`335 min`, `94.4%` suite utilization, `0.00%` proven optimality gap in `83.5 ms`) while strictly enforcing 25-minute sterile turnover gaps between every procedure.

![5. Parama · Certified Surgical OR Block Schedule with Sterile Turnover (10 Cases · 4 ORs)](../assets/gallery/hlt_parama_01_surgflow_gantt.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/scheduling/surgical-or:solve",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "num_rooms": 4,
        "horizon_minutes": 480,
        "sterile_turnover_minutes": 25,
        "surgeries": [
            {"id": "CARD-01", "duration_min": 130},
            {"id": "NEURO-02", "duration_min": 145},
            {"id": "ORTHO-03", "duration_min": 95},
            # ... remaining cases
        ],
    },
    timeout=30,
).json()

print("Optimal makespan (min):", resp["makespan_minutes"], "Utilization:", resp["room_utilization_pct"])
```

---

## 6. Parama · Certified Zero-Clopening Hospital Clinician Roster (12 Staff · 10 Days)

Generates a perfectly fair 3-shift schedule (`0` clopening fatigue violations, `±0` shift spread across all 12 clinicians, `0.00%` gap in `36.0 ms`).

![6. Parama · Certified Zero-Clopening Hospital Clinician Roster (12 Staff · 10 Days)](../assets/gallery/hlt_parama_02_shiftpulse_roster.png)

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/scheduling/workforce:solve",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "num_employees": 12,
        "num_days": 10,
        "shifts_per_day": 3,
        "min_staff_per_shift": 2,
        "max_shifts_per_employee": 6,
        "prevent_clopening": True,
        "fairness_weight": 3,
    },
    timeout=30,
).json()

print("Clopening violations zero:", resp["clopening_violations_zero"], "Fairness spread:", resp["fairness_spread_shifts"])
```

---
