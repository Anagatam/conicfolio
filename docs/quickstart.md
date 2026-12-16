# 30-Second Quickstart

Go from zero to a KKT-certified optimal decision over HTTPS in under 30 seconds.

---

## 1. Issue a Free API Key

Create a free workspace at [conicfolio.com/#signup](https://conicfolio.com/#signup) (no credit card required), open **API Keys**, and copy your secret key (`cf_live_...`):

```bash
export CONICFOLIO_API_KEY="cf_live_your_api_key"
```

---

## 2. Run Your First Solve

=== "cURL"

    ```bash
    curl -s -X POST "https://api.conicfolio.com/v1/portfolio:optimize" \
      -H "Content-Type: application/json" \
      -H "X-API-Key: $CONICFOLIO_API_KEY" \
      -d '{
        "universe": ["ASSET_A", "ASSET_B", "ASSET_C", "ASSET_D"],
        "expected_returns": [0.11, 0.14, 0.10, 0.18],
        "covariance_matrix": [
          [0.040, 0.010, 0.005, 0.002],
          [0.010, 0.090, 0.012, 0.006],
          [0.005, 0.012, 0.025, 0.004],
          [0.002, 0.006, 0.004, 0.060]
        ],
        "risk_aversion": 1.5
      }'
    ```

=== "Python"

    ```bash
    pip install conicfolio
    ```

    ```python
    from conicfolio import ConicfolioClient

    client = ConicfolioClient()  # reads CONICFOLIO_API_KEY from env
    result = client.solve_portfolio(
        universe=["ASSET_A", "ASSET_B", "ASSET_C", "ASSET_D"],
        expected_returns=[0.11, 0.14, 0.10, 0.18],
        covariance_matrix=[
            [0.040, 0.010, 0.005, 0.002],
            [0.010, 0.090, 0.012, 0.006],
            [0.005, 0.012, 0.025, 0.004],
            [0.002, 0.006, 0.004, 0.060],
        ],
        risk_aversion=1.5,
    )
    print(result.status, result.allocations)
    print(result.kkt_certificate)
    ```

=== "TypeScript"

    ```typescript
    const response = await fetch("https://api.conicfolio.com/v1/portfolio:optimize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-API-Key": process.env.CONICFOLIO_API_KEY!,
      },
      body: JSON.stringify({
        universe: ["ASSET_A", "ASSET_B", "ASSET_C", "ASSET_D"],
        expected_returns: [0.11, 0.14, 0.10, 0.18],
        covariance_matrix: [
          [0.040, 0.010, 0.005, 0.002],
          [0.010, 0.090, 0.012, 0.006],
          [0.005, 0.012, 0.025, 0.004],
          [0.002, 0.006, 0.004, 0.060],
        ],
        risk_aversion: 1.5,
      }),
    });
    const data = await response.json();
    console.log(data.response.allocations, data.response.kkt_certificate);
    ```

---

## 3. Inspect the Certified JSON Response

```json
{
  "done": true,
  "response": {
    "status": "OPTIMAL",
    "compute_ms": 1.25,
    "objective_value": -0.1073,
    "allocations": {
      "ASSET_A": 0.0000,
      "ASSET_B": 0.1981,
      "ASSET_C": 0.0000,
      "ASSET_D": 0.8019
    },
    "kkt_certificate": {
      "verified": true,
      "primal_residual": 0.0,
      "dual_residual": 1.1e-11,
      "duality_gap": 2.4e-11,
      "sha256": "9079020132f8a4c1d9e041b87c6512ab..."
    }
  }
}
```
