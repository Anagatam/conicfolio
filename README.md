<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="360">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence API — Forecasting, Econometrics &amp; Optimization Across 18 Industries</h3>

<div align="center">

[![PyPI version](https://img.shields.io/pypi/v/conicfolio.svg?logo=pypi&logoColor=white&color=0284C7&label=pypi)](https://pypi.org/project/conicfolio/)
[![Python Versions](https://img.shields.io/pypi/pyversions/conicfolio.svg?logo=python&logoColor=white&color=2563EB&label=python)](https://pypi.org/project/conicfolio/)
[![License](https://img.shields.io/badge/license-Apache--2.0-0F172A.svg)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white&color=16A34A)](https://github.com/Anagatam/conicfolio/actions)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/codeql.yml?branch=main&label=CodeQL&logo=github&logoColor=white&color=0EA5E9)](https://github.com/Anagatam/conicfolio/security/code-scanning)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Anagatam/conicfolio/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Anagatam/conicfolio)

**Predict what comes next with Krama. Prove what is true with Sankhya. Lock the optimal decision with Parama.**  
*44 deterministic cloud APIs with independent mathematical verification on every response.*

</div>

---

## Architecture

Most operational teams run forecasting, causal inference, and mathematical optimization in separate silos. Noise compounds silently across every handoff—optimizing point forecasts without calibrated uncertainty, or acting on correlations that fail under intervention.

`conicfolio` unifies all three stages into a single stateless Cloud API operated by **Anagatam Technologies Private Limited**. Every prediction, statistical estimate, and operational plan passes an independent verification gate and returns with a deterministic SHA-256 audit receipt.

<p align="center">
  <img src="assets/architecture-three-pillars.png" alt="conicfolio Three-Pillar Closed-Loop Architecture: Krama, Sankhya, and Parama" width="100%">
</p>

| Pillar | Live Engines | Core Capabilities | Verification Gate |
|---|---:|---|---|
| **Krama** · Forecasting | 10 | Temporal & tabular forecasting, Test-Time Compute (`deep` mode), 9-decile non-crossing conformal cones (`q10`–`q90`), global panel cross-learning, intermittent demand (Croston-SBA, TSB), structural breaks | `Certify-Forecast` (monotonicity & empirical coverage) |
| **Sankhya** · Econometrics | 16 | Linear & GLM with HC3/clustered/Newey–West SEs, two-way fixed effects, Arellano–Bond dynamic panel with Windmeijer SEs, causal inference (IV/2SLS, DiD, RDD, Double ML), VAR/GARCH/EVT, survival analysis, Bayesian NUTS | `Certify-Stat` (identifiability, residuals & convergence) |
| **Parama** · Optimization | 18 | Conic QP/SOCP, Exact MIQP, DistFlow AC-OPF, bilinear pooling, stabilized column generation, multi-cut Benders, multi-stage SDDP, Dinic max-flow, HGS/EV-RCSP routing, CP-SAT scheduling | `Certify-Parama` (primal violation, optimality gap) + `Heal-IIS` |

---

## All 18 Production Industries (Parama)

Every industry vertical ships with domain-native mathematical formulations, automatic `Krama`/`Sankhya` uncertainty handoff, independent optimality verification (`Certify-Parama`), and minimal conflict diagnostics (`Heal-IIS`) when constraints are mutually infeasible.

<p align="center">
  <img src="assets/parama-18-industries.png" alt="All 18 Production Industries Supported by Parama" width="100%">
</p>

<details>
<summary><strong>Explore all 18 verticals and their mathematical formulations</strong></summary>

| # | Industry Vertical | Engine | Mathematical Formulation & Guarantees |
| :-: | :--- | :--- | :--- |
| **01** | **Energy & Power Grids** | `GridPulse` | DistFlow SOCP AC-OPF + nonlinear AC primal polish, SCUC ramping, multi-stage SDDP BESS arbitrage |
| **02** | **Supply Chain & MEIO** | `FlowNet` | Multi-cut Benders + HiGHS auto-crossover facility location, multi-period SDDP inventory, conformal safety stock |
| **03** | **Last-Mile Fleet Routing** | `SwiftRoute` | Multi-depot VRPTW & PDPTW via Hybrid Genetic Search (HGS) + ALNS with route certification |
| **04** | **Electric Vehicle Fleets** | `SwiftRoute-EV` | EV-VRPTW with nonlinear CC-CV partial charging via resource-constrained shortest path labeling (RCSP) |
| **05** | **Food & Cold-Chain** | `FoodChain` | Perishable shelf-life decay MEIO, cold-route ALNS, recipe blending SOCP, production scheduling |
| **06** | **3D Packing & Cutting Stock** | `PackCube` | Multi-start 3D container bin packing + Gilmore–Gomory stabilized column generation for 1D/2D roll cutting |
| **07** | **Chemical, Refining & Mining** | `RefinOpt` | Multi-pool bilinear quality blending (McCormick outer approximation + NLP polish) & Dinic open-pit closure |
| **08** | **Workforce & Crew Rostering** | `ShiftPulse` | Fair shift/rest/skill rostering via CP-SAT + stabilized column generation with conflict diagnostics |
| **09** | **Manufacturing & Construction** | `JobForge` | Flexible job-shop scheduling (FJSP) with setup/blackout windows & renewable-resource RCPSP |
| **10** | **Healthcare Surgical OR** | `SurgFlow` | Stochastic operating-room block scheduling with `Krama` duration-quantile overtime protection |
| **11** | **Municipal Public Transit** | `TransitSync` | Periodic timetabling & headway conflict minimization via graph coloring + CP-SAT |
| **12** | **Cloud Compute Scheduling** | `PodPack` | Multi-dimensional vector bin packing & anti-affinity cluster placement (exact Branch-and-Bound) |
| **13** | **Retail & Assortment Pricing** | `PriceCurve` | Multinomial Logit (MNL) assortment optimization & discrete price-ladder MILP with cross-SKU substitution |
| **14** | **Marketing Mix Modeling** | `MediaCone` | Separable concave exponential-cone budget allocation with diminishing-return saturation curves |
| **15** | **Aviation Hub Capacity** | `AeroLink` | Rotated-SOCP congestion allocation & multi-commodity N-1 resilient hub flow |
| **16** | **Aerospace SatCom Beams** | `OrbitSat` | Exponential-cone Shannon water-filling spot-beam allocation under rain-fade uncertainty |
| **17** | **Telecom 5G Slicing** | `WaveSlice` | Multi-commodity N-1 resilient backbone routing with M/M/1 queueing-delay SOCP bounds |
| **18** | **Quantitative Finance** | `FolioQuant` | Factor Mean-Variance QP, Exact Cardinality MIQP, CVaR/CDaR, Gelbrich–Wasserstein DRO, Risk Parity *(computation-only)* |

</details>

---

## Verified Performance Across Pillars & Industries

Every benchmark below is measured live on a single-node **Apple Silicon ARM64 CPU** and verified against independent reference solvers. We report both sub-millisecond wins and honest baselines.

<p align="center">
  <img src="assets/krama-conformal-and-benchmarks.png" alt="Krama 9-Decile Conformal Forecast and Cross-Pillar Multi-Industry Execution Speed" width="100%">
</p>

| Pillar · Workload | Domain | Scale | `conicfolio` | Reference / Verification |
|---|---|---|---:|---|
| **Parama** · Open-Pit Mine Closure (`RefinOpt`) | Mining | 100 blocks, precedence graph | **0.08 ms** | `0.00%` proven optimality gap (Dinic max-flow) |
| **Parama** · 1D Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 roll demands, 5 widths | **0.49 ms** | `0.00%` proven gap (stabilized column generation) |
| **Sankhya** · OLS with HC3 SE (`OLS`) | Econometrics | `n=2,000, p=12` | **0.73 ms** | `Certify-Stat` SE parity `< 1e-10` |
| **Parama** · Factor Mean-Variance QP (`FolioQuant`) | Finance | `N=1,000`, box + sector | **0.99 ms** | **32.8×** vs. CVXPY Clarabel (`32.36 ms`) · KKT `4.66e-15` |
| **Parama** · DistFlow AC-OPF (`GridPulse`) | Energy Grids | 14-bus radial network | **1.00 ms** | `0.00%` certified AC gap · primal viol `< 1e-7` |
| **Parama** · Exact Cardinality MIQP (`FolioQuant`) | Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. `highspy` OA (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Capacitated Facility Location (`FlowNet`) | Supply Chain | `12×30` network | **17.91 ms** | `0.00%` proven gap (auto-crossover exact MILP) |
| **Parama** · Last-Mile VRPTW (`SwiftRoute`) | Fleet Logistics | 25 stops, 5 vehicles (HGS) | **32.48 ms** | **40.5% shorter** routes vs. greedy · `Certify-Route` |
| **Krama** · 9-Decile Conformal Forecast (`Auto`) | Forecasting | `T=120`, `H=24`, 9 quantiles | **47.56 ms** | `79.2%` coverage on `80%` band · `0` quantile crossings |
| **Parama** · Tail-Risk CVaR (`α=0.95`) | Finance | `N=100, T=500` | **127.96 ms** | `2.51×` vs. Clarabel (`320.85 ms`); `0.24×` vs. SciPy HiGHS LP (`30.33 ms`) |

---

## Quickstart

Install the lightweight Python SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

Optional CVXPY / Clarabel cookbook extras:

```bash
pip install "conicfolio[cookbook]"
```

Generate a free API key at [conicfolio.com](https://conicfolio.com) and run across any pillar or industry:

```python
from conicfolio import ConicfolioClient

client = ConicfolioClient(api_key="cf_live_your_api_key")

# Parama — Last-mile fleet routing (one of 18 industry verticals)
route = client.industries.solve(
    problem_type="routing",
    depot=[0.0, 0.0],
    stops=[
        {"id": "S1", "x": 1.2, "y": 2.1, "demand": 2},
        {"id": "S2", "x": -0.8, "y": 3.4, "demand": 3},
    ],
    num_vehicles=1,
)
print("Certified route:", route)
```

Call **Krama**, **Sankhya**, and **Parama** directly over HTTPS (`https://api.conicfolio.com`) or connect AI agents via the native **Model Context Protocol** endpoint at `https://api.conicfolio.com/mcp`:

```bash
# 1. Krama — 9-decile non-crossing conformal forecast
curl -sS https://api.conicfolio.com/v1/krama/forecast \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series":[412,438,465,492,510,498,471,445,421,408,430,459],"horizon":6,"mode":"deep"}'

# 2. Sankhya — Econometric regression with HC3 robust standard errors
curl -sS https://api.conicfolio.com/v1/sankhya/ols \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"y":[1.2,2.1,2.9,4.2,5.0],"X":[[1,1],[1,2],[1,3],[1,4],[1,5]],"cov_type":"HC3"}'
```

---

## Security & Data Governance

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request payloads execute in isolated volatile memory and are cleared immediately upon response—never persisted to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data. Clients pass numerical inputs directly per request.
- **Supply-Chain Assurance:** Apache-2.0 licensed, CodeQL static analysis, Atheris fuzzing, Dependabot monitoring, hash-pinned CI dependencies, cryptographic release provenance, and continuous OpenSSF Scorecard auditing. See [SECURITY.md](SECURITY.md) for responsible disclosure.

---

## Resources

- **Platform & Sandbox:** [conicfolio.com](https://conicfolio.com)
- **Documentation & Cookbooks:** [conicfolio.com/docs](https://conicfolio.com/docs)
- **Benchmarks:** [conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Academic Tier:** [conicfolio.com/#pricing](https://conicfolio.com/#pricing)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

*`conicfolio` is a cloud decision intelligence platform (Krama, Sankhya, and Parama) operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
