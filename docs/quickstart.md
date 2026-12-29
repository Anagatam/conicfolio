# 30-Second Quickstart

Go from zero to a KKT-certified optimal decision over HTTPS in under 30 seconds.

---

## 1. Issue a Free API Key

Create a free workspace at [conicfolio.com/pricing](https://conicfolio.com/pricing) (no credit card required), open **API Keys**, and copy your secret key (`cf_live_...`):

```bash
export CONICFOLIO_API_KEY="cf_live_your_api_key"
```

---

## 2. Run Your First Solve

=== "cURL (Krama Forecast)"

    ```bash
    curl -sS -X POST "https://api.conicfolio.com/v1/krama/forecast" \
      -H "Content-Type: application/json" \
      -H "X-API-Key: $CONICFOLIO_API_KEY" \
      -d '{
        "series": [412, 438, 465, 492, 510, 498, 471, 445, 421, 408, 430, 459],
        "horizon": 6,
        "mode": "deep"
      }'
    ```

=== "Python (Parama Routing)"

    ```bash
    pip install conicfolio
    ```

    ```python
    import os
    from conicfolio import ConicfolioClient

    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    route = client.industries.solve(
        problem_type="routing",
        depot=[0.0, 0.0],
        stops=[
            {"id": "S1", "x": 1.2, "y": 2.1, "demand": 2},
            {"id": "S2", "x": -0.8, "y": 3.4, "demand": 3},
        ],
        num_vehicles=1,
    )
    print(route)
    ```

=== "Python (Parama Portfolio)"

    ```python
    import os
    from conicfolio import ConicfolioClient

    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.optimize(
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
    print("Weights:", res.get("weights"), "KKT:", res.get("certify_kkt"))
    ```

=== "TypeScript"

    ```typescript
    const response = await fetch("https://api.conicfolio.com/v1/process/blending:solve", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-API-Key": process.env.CONICFOLIO_API_KEY!,
      },
      body: JSON.stringify({
        feeds: [
          { name: "Sweet_Crude", unit_cost: 80.0, sulfur_pct: 0.4, octane: 92.0, max_supply: 600.0 },
          { name: "Sour_Crude",  unit_cost: 60.0, sulfur_pct: 2.0, octane: 86.0, max_supply: 600.0 },
        ],
        target_demand: 500.0,
        max_sulfur_pct: 1.2,
        min_octane: 89.0,
      }),
    });
    const data = await response.json();
    console.log(data.status, data.total_cost, data.certify_kkt);
    ```

---

## 3. Check Your Local SDK Environment

```bash
conicfolio info       # Version, Python runtime, and platform info
conicfolio doctor     # Optional dependencies & installed local solvers
conicfolio cookbook   # Browse 29 local optimization formulation recipes
```

---

## 4. Connect an AI Agent via MCP (`76` Tools)

```json
{
  "mcpServers": {
    "conicfolio": {
      "url": "https://api.conicfolio.com/mcp",
      "headers": { "X-API-Key": "YOUR_CONICFOLIO_API_KEY" }
    }
  }
}
```

See [AI Agents & MCP Integration](ai/mcp.md) for the complete 76-tool catalog and VS Code / Python SDK snippets.
