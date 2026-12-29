# Python SDK & CLI

The official `conicfolio` Python package (`2026.12.1`) is a lightweight, strictly typed (`py.typed`), Apache-2.0 thin client and CLI calling `https://api.conicfolio.com`.

---

## Installation

```bash
pip install conicfolio
```

Install optional extras:

```bash
pip install "conicfolio[cookbook]"   # 29 local CVXPY / Clarabel / SciPy reference recipes
pip install "conicfolio[data]"       # yfinance + pyarrow BYOD data connectors
pip install "conicfolio[dev]"        # pytest, ruff, mypy, coverage & solver tooling
```

---

## Configuration

| Environment Variable | Default | Purpose |
|---|---|---|
| `CONICFOLIO_API_KEY` | *(required)* | Workspace API key (`cf_live_...`, `cf_test_...`) |
| `CONICFOLIO_BASE_URL` | `https://api.conicfolio.com` | Optional gateway URL override |

---

## Synchronous Client (`ConicfolioClient`)

`ConicfolioClient` (alias `ConicFolioClient`) exposes typed resource namespaces for all 18 canonical Parama verticals plus universal routing (`client.industries.solve`):

```python
import os
from conicfolio import ConicfolioClient, ConicfolioAPIError

with ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"]) as client:
    # Example 1: Cross-industry Parama solve (last-mile routing)
    route = client.industries.solve(
        problem_type="routing",
        depot=[0.0, 0.0],
        stops=[
            {"id": "S1", "x": 1.2, "y": 2.1, "demand": 2},
            {"id": "S2", "x": -0.8, "y": 3.4, "demand": 3},
        ],
        num_vehicles=1,
    )
    print("Route:", route)

    # Example 2: Dedicated vertical resource wrapper (takes a payload dict)
    blend = client.process.blending({
        "feeds": [
            {"name": "Sweet_Crude", "unit_cost": 80.0, "sulfur_pct": 0.4, "octane": 92.0, "max_supply": 600.0},
            {"name": "Sour_Crude",  "unit_cost": 60.0, "sulfur_pct": 2.0, "octane": 86.0, "max_supply": 600.0},
        ],
        "target_demand": 500.0,
        "max_sulfur_pct": 1.2,
        "min_octane": 89.0,
    })
    print("Blend status:", blend.get("status"), "cost:", blend.get("total_cost"))
```

### Handling API & Validation Errors

```python
from conicfolio import (
    ConicfolioClient,
    ConicfolioAPIError,
    ValidationError,
    RateLimitError,
    TierLimitError,
)

client = ConicfolioClient()
try:
    res = client.grid.acopf({"generators": [], "bus_loads": [], "lines": []})
except ValidationError as exc:
    print("Invalid payload:", exc)
except RateLimitError as exc:
    print("Rate limit exceeded:", exc)
except TierLimitError as exc:
    print("Upgrade required:", exc)
except ConicfolioAPIError as exc:
    print("API error:", exc)
```

---

## Async Job Client (`AsyncConicClient`)

For estimator-style or asynchronous optimization jobs:

```python
from conicfolio import AsyncConicClient

client = AsyncConicClient(model_name="risk_parity")
print("Gateway health:", client.health())
```

---

## Command-Line Interface (`conicfolio`)

```bash
# Show installed version, Python runtime, and repository links
conicfolio info

# Inspect optional dependencies and installed open-source conic solvers
conicfolio doctor

# List the 29 local optimization recipes in conicfolio.cookbook
conicfolio cookbook
```

---

## Further Reading

- [Complete Namespace & Endpoint Reference](../api_reference.md)
- [AI Agents & MCP Integration (`76` Tools)](../ai/mcp.md)
- [Runnable Examples (`examples/`)](https://github.com/Anagatam/conicfolio/tree/main/examples)
