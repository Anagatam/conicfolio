# Krama — Calibrated Forecasting API

Point forecasts hide operational risk until a shock hits. **Krama** unifies **10 stateless forecasting engines** behind one HTTPS API, producing calibrated **9-decile non-crossing uncertainty bands** (`q10`–`q90`) independently verified by **`Certify-Forecast`** and sealed with a deterministic `SHA-256` receipt.

## Real-World Visual Highlights

### Financial Market Volatility Cone (Nasdaq-100 ETF · Through Dec 16, 2026)

![Krama 21-day calibrated market density cone](../assets/gallery/fin_krama_01_qqq_cone.png)

### Seasonal Atmospheric Time-Series (NOAA Mauna Loa CO₂)

![Krama 24-month calibrated CO2 forecast](../assets/gallery/eng_krama_01_noaa_co2.png)

> Explore all **12 Krama real-data charts** across Finance, Energy, Supply Chain, Healthcare, Retail, and Macroeconomics in the [Real-Data API Visual Gallery](../gallery/index.md).

## Live HTTPS Endpoints

| Endpoint | Purpose | Verification Gate |
| --- | --- | --- |
| `GET /v1/krama/catalog` | List available forecasting, reconciliation, and monitoring capabilities | `Certify-Forecast` |
| `POST /v1/krama/profile` | Automatic frequency, seasonality strength, missingness & regime-break profiling | `Certify-Forecast` |
| `POST /v1/krama/forecast` | Calibrated 9-decile time-series & exogenous tabular forecasting (`auto` / `deep`) | `Certify-Forecast` |
| `POST /v1/krama/backtest` | Leakage-free rolling-origin cross-validation (`MASE`, `WAPE`, `CRPS`, empirical coverage) | `0.0` leakage |
| `POST /v1/krama/reconcile` | Coherent hierarchical reconciliation across product and regional trees | Coherency `< 1e-10` |
| `POST /v1/krama/monitor` | Continuous drift and empirical coverage breach detection | `Certify-Forecast` |
| `POST /v1/krama/handoff` | Direct `Krama -> Parama` uncertainty-band handoff into downstream optimization | `Certify-Forecast + Certify-Parama` |

## Quick BYOD Python Example

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/krama/forecast",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "series": [412, 438, 465, 492, 510, 498, 471, 445, 421, 408, 430, 459],
        "horizon": 6,
        "mode": "deep",
    },
    timeout=30,
).json()

print("Median q50:", resp["quantiles"]["q50"])
print("Certify-Forecast:", resp["certify_report"]["status"], "SHA-256:", resp["manifest_sha256"][:12])
```
