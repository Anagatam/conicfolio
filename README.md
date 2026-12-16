<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="380">
  </picture>
</p>

<h3 align="center">Deterministic Mathematical Optimization API Across 18 Industries (`conicfolio_native v6.0.0`)</h3>

<div align="center">

[![PyPI version](https://img.shields.io/pypi/v/conicfolio.svg?logo=pypi&logoColor=white&color=0284C7&label=pypi)](https://pypi.org/project/conicfolio/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/conicfolio.svg?logo=pypi&logoColor=white&color=059669&label=downloads)](https://pypi.org/project/conicfolio/)
[![Python Versions](https://img.shields.io/pypi/pyversions/conicfolio.svg?logo=python&logoColor=white&color=2563EB&label=python)](https://pypi.org/project/conicfolio/)
[![License](https://img.shields.io/badge/license-Apache--2.0-DC2626.svg?logo=apache&logoColor=white)](LICENSE)
[![Zero GPL/AGPL](https://img.shields.io/badge/license_purity-Zero%20GPL%2FAGPL-0F766E.svg)](https://docs.conicfolio.com)
[![CI Status](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white&color=16A34A)](https://github.com/Anagatam/conicfolio/actions)
[![Codecov](https://codecov.io/gh/Anagatam/conicfolio/graph/badge.svg)](https://codecov.io/gh/Anagatam/conicfolio)
[![Testing](https://img.shields.io/badge/tests-Diff%20%2B%20Metamorphic%20%2B%20Fuzz-059669.svg)](https://docs.conicfolio.com/benchmarks)
[![Code Style](https://img.shields.io/badge/lint-ruff-475569.svg)](https://docs.astral.sh/ruff/)
[![Type Checking](https://img.shields.io/badge/typing-mypy-7C3AED.svg)](http://mypy-lang.org/)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Anagatam/conicfolio/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Anagatam/conicfolio)
[![Covered by Argos Visual Testing](https://argos-ci.com/badge.svg)](https://app.argos-ci.com/anagatam/conicfolio-platform/reference)

**Sub-millisecond compiled Rust & hybrid mathematical optimization across 18 global industries — with Certify-KKT proofs, Heal-IIS repair, 1-line CVXPY/PuLP drop-in, strict BYOD privacy, and an AI-native `/mcp` server.**

</div>

---

## Overview

`conicfolio` is a deterministic, proof-carrying Optimization-as-a-Service (OaaS) platform operated by **Anagatam Technologies Private Limited**, spanning **18 production industries**:

- **Logistics, Supply Chain & Fleet Routing:** Last-mile VRP (`/v1/routing/last-mile:dispatch`), EV fleet routing (`/v1/routing/ev-fleet:optimize`), cold-chain logistics (`/v1/supply-chain/cold-chain:optimize`), multi-echelon inventory (`/v1/supply-chain/inventory:optimize`), and 3D container bin packing (`/v1/packing/container-3d:solve`).
- **Energy Grids, Scheduling & Networks:** AC-OPF grid & BESS dispatch (`/v1/grid/acopf:dispatch`), workforce & crew rostering (`/v1/scheduling/workforce:solve`), job-shop manufacturing (`/v1/manufacturing/job-shop:schedule`), clinical surgical OR (`/v1/scheduling/surgical-or:solve`), aviation & SatCom networks (`/v1/networks/aviation:allocate`, `/v1/networks/space:allocate`), telecom 5G slicing (`/v1/networks/telecom:allocate`), transit timetabling (`/v1/scheduling/transit:solve`), petrochemical blending (`/v1/process/blending:solve`), dynamic retail/media pricing (`/v1/pricing/markdown:optimize`, `/v1/pricing/media-mix:optimize`), and cloud compute packing (`/v1/compute/gpu-packing:solve`).
- **Quantitative Portfolio Construction (FolioQuant):** Factor Mean-Variance QP, Exact Cardinality MIQP/MISOCP (`Certify-KKT` + dual tree-of-leaves completeness proof), Charnes-Cooper Max-Sharpe, CDaR, Gelbrich-Wasserstein DRO, Fractional Kelly, and Multi-Pod Central Risk Book.

Zero GPL/LGPL/AGPL dependencies. Zero unsafe Rust.

---

## Verified `conicfolio_native v6.0.0` Cross-Library Benchmarks

Measured live on **Apple Silicon ARM64 CPU** (`0` unsafe Rust, `0` GPL dependencies, `394/394` deep-torture parity tests passing):

| Workload | Size | conicfolio (Rust) | Baseline Solver | Baseline Time | Speedup | Verification & Proof |
|---|---|---|---|---|---|---|
| Factor Mean-Variance QP | `N=200`, box | **0.126 ms** | PyPortfolioOpt | 39.68 ms | **315.5x** | rel diff `2.83e-15` · KKT `1.37e-14` |
| Factor Mean-Variance QP | `N=1,000`, box+sector | **0.985 ms** | CVXPY (CLARABEL) | 32.36 ms | **32.8x** | rel diff `4.12e-12` · KKT `4.66e-15` |
| Factor Mean-Variance QP | `N=1,000`, box+sector | **0.985 ms** | CVXPY (OSQP) | 139.28 ms | **141.4x** | rel diff `9.44e-16` · KKT `4.66e-15` |
| Charnes-Cooper Max-Sharpe | `N=100`, `rf=0.02` | **1.57 ms** | PyPortfolioOpt | 7.69 ms | **4.9x** | exact SR `9.188296` · KKT `1.50e-09` |
| Charnes-Cooper Max-Sharpe | `N=100`, `rf=0.02` | **1.57 ms** | CVXPY (CLARABEL) | 7.96 ms | **5.1x** | exact SR `9.188296` · KKT `1.50e-09` |
| Exact Cardinality MIQP | `N=200, K=15` | **3.25 ms** | `highspy` OA baseline | 3,662.1 ms | **1,125x** | `0.0000%` gap · dual-tree `mass=1.0`, err `<= 1e-10` |
| Exact Cardinality MIQP | `N=500, K=25` | **5.68 ms** | `highspy` OA baseline | 9,712.2 ms | **1,711x** | `0.0000%` gap · dual-tree `mass=1.0`, err `<= 1e-10` |
| Tail-Risk CVaR (`alpha=0.95`) | `N=100, T=500` | **127.96 ms** | CVXPY (CLARABEL) | 320.85 ms | **2.51x** | obj diff `3.39e-11` |
| Tail-Risk CVaR (`alpha=0.95`) | `N=100, T=500` | **127.96 ms** | Riskfolio-Lib | 294.09 ms | **2.30x** | obj diff `3.06e-11` |
| Tail-Risk CVaR (`alpha=0.95`) | `N=100, T=500` | **127.96 ms** | SciPy (HiGHS LP) | 30.33 ms | **0.24x** | transparently reported pure-LP baseline |

---

## Quickstart

```bash
pip install conicfolio
```

Optional cookbook & research extras:

```bash
pip install "conicfolio[cookbook]"
```

Set your free Sandbox (`$0/mo`) or free Academic (`.edu` / `.ac.in` / `.ac.uk` / `ethz.ch`) API key from [https://conicfolio.com](https://conicfolio.com):

```python
import numpy as np
from conicfolio import ConicfolioClient

client = ConicfolioClient(api_key="cf_live_your_api_key")
res = client.portfolio.optimize(
    returns=np.array([[0.01, 0.02, -0.005], [0.015, -0.01, 0.012], [0.02, 0.015, 0.008]]),
    model="erc",
)
print(res)
```

Cross-industry optimization:

```python
route = client.industries.solve(
    vertical="routing",
    payload={"depot": [0, 0], "stops": [{"id": "S1", "x": 1.2, "y": 2.1, "demand": 2}], "num_vehicles": 1},
)
```

---

## Strict BYOD Privacy & Guarantees

- **Strict BYOD & BYO-Key:** Hosted `conicfolio` servers never scrape or redistribute market data. Pass your own OHLCV, returns, or factor matrices directly via `POST /v1/portfolio:analyze`—or supply your own licensed provider key via request-scoped `X-Market-Data-Key` with zero persistence.
- **Certify-KKT:** Every solution checks primal/dual feasibility and complementarity on the original unscaled problem matrices (`<= 1e-8`) with a deterministic SHA-256 receipt.
- **Heal-IIS:** Infeasible models automatically return minimal irreducible constraint conflict diagnostics and exact relaxation deltas.
- **Model Context Protocol (`/mcp`):** Expose all 18 deterministic solvers directly to AI agents via `https://api.conicfolio.com/mcp`.

---

## Pricing & Free Academic Tier

- **Free Sandbox (`$0/mo`):** 25 solves/day (500/mo), 250 vars, all 18 industry APIs & `/mcp` server (no credit card).
- **Academic (`.edu` & global universities, `$0/mo`):** 5,000 solves/day, 25k vars, 100k constraints free for non-commercial research at [https://conicfolio.com/academic](https://conicfolio.com/academic).
- **Builder (`$19/mo`) · Pro (`$99/mo`) · Scale (`$399/mo`):** Self-serve production scaling at [https://conicfolio.com/pricing](https://conicfolio.com/pricing).

---

## Links

- **Website:** [https://conicfolio.com](https://conicfolio.com)
- **Benchmarks:** [https://conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **All 18 Verticals:** [https://conicfolio.com/verticals](https://conicfolio.com/verticals)
- **Compare Solvers:** [https://conicfolio.com/compare](https://conicfolio.com/compare)
- **Academic Tier:** [https://conicfolio.com/academic](https://conicfolio.com/academic)
- **Documentation:** [https://conicfolio.com/docs](https://conicfolio.com/docs)

---

*`conicfolio` is a deterministic mathematical optimization API operated by Anagatam Technologies Private Limited. It does not redistribute licensed market data and does not provide investment, financial, or trading advice.*
