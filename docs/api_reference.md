# Python SDK Client Reference

Install the lightweight, Apache-2.0 thin-client SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

---

## `ConicfolioClient`

```python
import os
from conicfolio import ConicfolioClient

client = ConicfolioClient(
    api_key=os.environ["CONICFOLIO_API_KEY"],
    base_url="https://api.conicfolio.com",
    timeout=30.0,
)
```

### Core Pillar Methods

| Method | Pillar | Description |
| :--- | :--- | :--- |
| `client.krama_forecast(series, horizon, mode="auto", ...)` | **Krama** | Returns calibrated 9-decile non-crossing forecasts (`.forecast`, `.quantiles`, `.certify_report`) |
| `client.krama_forecast(series, horizon=14, ...)` | **Krama** | Calibrated 9-decile uncertainty forecasting with `Certify-Forecast` |
| `client.industries.solve(problem_type, **payload)` | **Parama** | Dispatches directly to any of the 18 industry optimization engines with `Certify-Parama` and `Heal-IIS` |
| `client.portfolio_optimize(expected_returns, covariance_matrix, ...)` | **Parama** | Computation-only quantitative allocation, risk parity, and efficient frontier sweeps |

---

## Direct HTTPS Endpoints

Every SDK method wraps a stateless HTTPS endpoint under `https://api.conicfolio.com/v1/`:

- **Krama:** `POST /v1/krama/forecast`, `/v1/krama/backtest`, `/v1/krama/reconcile`, `/v1/krama/monitor`
- **Parama (Portfolio & 18 Verticals):** `POST /v1/portfolio:optimize`, `/v1/portfolio:xray`, `/v1/portfolio:risk_parity:optimize`
- **Parama:** `POST /v1/grid/acopf:dispatch`, `/v1/routing/last-mile:dispatch`, `/v1/packing/cutting-stock:solve`, `/v1/scheduling/surgical-or:solve`, `/v1/scheduling/workforce:solve`, `/v1/pricing/markdown:optimize`, `/v1/pricing/media-mix:optimize`, `/v1/manufacturing/job-shop:schedule`, `/v1/portfolio:optimize`

See all 36 working end-to-end BYOD examples in the **[Real-Data API Visual Gallery](gallery/index.md)**.
