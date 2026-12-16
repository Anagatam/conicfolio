# Python SDK & CLI

The official `conicfolio` Python package is a lightweight, strictly typed (`py.typed`), Apache-2.0 client and CLI calling `https://api.conicfolio.com`.

---

## Installation

```bash
pip install conicfolio
```

Install optional modeling adapters:

```bash
pip install "conicfolio[cvxpy]"   # 1-line CVXPY cloud solver
pip install "conicfolio[pulp]"    # PuLP cloud solver integration
```

---

## Configuration

| Environment Variable | Default | Purpose |
|---|---|---|
| `CONICFOLIO_API_KEY` | *(required)* | Workspace key (`cf_live_...`, `cf_test_...`) |
| `CONICFOLIO_BASE_URL` | `https://api.conicfolio.com` | Override for Private VPC / local enclave |

---

## Synchronous Client

```python
from conicfolio import ConicfolioClient, ConicfolioInfeasibleError

with ConicfolioClient() as client:
    res = client.solve_portfolio(
        universe=["EQ_A", "EQ_B", "EQ_C"],
        expected_returns=[0.10, 0.14, 0.08],
        covariance_matrix=[
            [0.04, 0.01, 0.003],
            [0.01, 0.07, 0.009],
            [0.003, 0.009, 0.02],
        ],
        risk_aversion=2.0,
    )
    print(res.status, res.compute_ms, res.allocations)
    if res.kkt_certificate:
        print("SHA-256 receipt:", res.kkt_certificate.sha256)
```

---

## Asynchronous Client

```python
import asyncio
from conicfolio import AsyncConicfolioClient

async def main() -> None:
    async with AsyncConicfolioClient() as client:
        health = await client.health()
        print("Gateway:", health)

        res = await client.solve_grid(
            demand_mw=[120.0, 145.0, 190.0],
            gen_caps=[160.0, 100.0],
            bess_capacity_mwh=80.0,
        )
        print(res.status, res.raw)

asyncio.run(main())
```

---

## Handling Infeasibility (`Heal-IIS`)

```python
from conicfolio import ConicfolioClient, ConicfolioInfeasibleError

client = ConicfolioClient()
try:
    client.solve_portfolio(
        universe=["EQ_A", "EQ_B"],
        expected_returns=[0.10, 0.12],
        covariance_matrix=[[0.04, 0.01], [0.01, 0.05]],
        max_weight=0.30,  # impossible for 2 fully invested assets
    )
except ConicfolioInfeasibleError as exc:
    print("Conflicting constraints:", exc.heal_iis)
```

---

## Command-Line Interface (`conicfolio`)

```bash
# Check installed version
conicfolio --version

# Ping API gateway health
conicfolio ping

# Execute a JSON payload against any conicfolio endpoint
conicfolio solve request.json --endpoint /v1/portfolio:optimize
```
