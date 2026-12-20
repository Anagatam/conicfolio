# Sankhya — Econometrics & Statistical Inference API

Acting on noisy correlations wastes capital and capacity. **Sankhya** covers **16 statistical and econometric domains** behind one stateless HTTPS API—with robust and clustered standard errors, quantile tail-risk estimation, volatility modeling, multivariate time-series, causal inference, and survival analysis independently verified by **`Certify-Stat`**.

> **Statistical Methodology Notice:** Finance and healthcare examples demonstrate numerical statistical computation on caller-supplied BYOD datasets only and do not constitute investment, financial, medical, or clinical advice.

## Real-World Visual Highlights

### Clinical Biomarker Robust Inference (`HC3`, n = 442)

![Sankhya clinical biomarker forest plot](../assets/gallery/hlt_sankhya_01_biomarker_forest.png)

### 50-Year US Okun's Law Tail-Risk Quantile Regression (`n = 202` Quarters)

![Sankhya 50-year Okun quantile regression](../assets/gallery/ind_sankhya_01_okun_quantiles.png)

> Explore all **12 Sankhya real-data charts** across all 6 industry domains in the [Real-Data API Visual Gallery](../gallery/index.md).

## Live HTTPS Endpoints

| Endpoint | Purpose | Verification Gate |
| --- | --- | --- |
| `GET /v1/sankhya/catalog` | Full 16-domain statistical catalog with live maturity metadata | `Certify-Stat` |
| `POST /v1/sankhya/fit` | Unified econometric & statistical estimation with robust (`HC0`–`HC3`), clustered, and HAC covariance | `Certify-Stat` |
| `POST /v1/sankhya/diagnose` | Automated specification, multicollinearity, heteroskedasticity, and residual diagnostics | `Certify-Stat` |
| `POST /v1/sankhya/handoff` | Unidirectional `Sankhya -> Parama` parameter and covariance uncertainty handoff | `Certify-Stat + Certify-Parama` |
| `POST /v1/sankhya:describe` | Weighted descriptive moments, correlations, and automated summary tables | `Certify-Stat` |
| `POST /v1/sankhya:test` | Exact parametric, nonparametric, and multiple-testing inference | `Certify-Stat` |
| `POST /v1/sankhya:predict` | Out-of-sample predictions with confidence, prediction, or calibrated intervals | `Certify-Stat` |

## Quick BYOD Python Example

```python
import os, requests

resp = requests.post(
    "https://api.conicfolio.com/v1/sankhya/fit",
    headers={"X-API-Key": os.environ["CONICFOLIO_API_KEY"]},
    json={
        "model": "ols",
        "y": [1.2, 2.1, 2.9, 4.2, 5.0],
        "X": [[1], [2], [3], [4], [5]],
        "vcov": "HC3",
    },
    timeout=30,
).json()

print("Params:", resp["params"], "Robust SE:", resp["se"])
print("Certify-Stat:", resp["certify_stat"]["status"])
```
