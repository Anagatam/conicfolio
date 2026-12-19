<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="360">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence API — Forecasting, Econometrics &amp; Optimization Across 18 Industries</h3>

<div align="center">

[![PyPI version](https://img.shields.io/pypi/v/conicfolio.svg?logo=pypi&logoColor=white&color=0284C7&label=pypi)](https://pypi.org/project/conicfolio/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/conicfolio.svg?logo=pypi&logoColor=white&color=059669&label=downloads)](https://pypi.org/project/conicfolio/)
[![Python Versions](https://img.shields.io/pypi/pyversions/conicfolio.svg?logo=python&logoColor=white&color=2563EB&label=python)](https://pypi.org/project/conicfolio/)
[![License](https://img.shields.io/badge/license-Apache--2.0-DC2626.svg?logo=apache&logoColor=white)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white&color=16A34A)](https://github.com/Anagatam/conicfolio/actions)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/codeql.yml?branch=main&label=CodeQL&logo=github&logoColor=white&color=0EA5E9)](https://github.com/Anagatam/conicfolio/security/code-scanning)
[![Codecov](https://codecov.io/gh/Anagatam/conicfolio/graph/badge.svg)](https://codecov.io/gh/Anagatam/conicfolio)
[![Testing](https://img.shields.io/badge/tests-Diff%20%2B%20Metamorphic%20%2B%20Fuzz-059669.svg)](https://conicfolio.com/benchmarks)
[![Code Style](https://img.shields.io/badge/lint-ruff-475569.svg)](https://docs.astral.sh/ruff/)
[![Type Checking](https://img.shields.io/badge/typing-mypy-7C3AED.svg)](https://mypy-lang.org/)
[![SLSA Provenance](https://img.shields.io/badge/SLSA-Level%203%20Signed-0F766E.svg)](https://github.com/Anagatam/conicfolio/releases)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Anagatam/conicfolio/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Anagatam/conicfolio)
[![Covered by Argos Visual Testing](https://argos-ci.com/badge.svg)](https://app.argos-ci.com/anagatam/conicfolio-platform/reference)

**Predict what comes next with Krama. Prove what is true with Sankhya. Lock the optimal decision with Parama.**  
*44 deterministic cloud APIs with independent mathematical verification on every response.*

</div>

---

## Architecture

Most operational teams run forecasting, causal inference, and mathematical optimization in separate silos. Error compounds silently across every handoff—optimizing point forecasts without calibrated uncertainty, or acting on correlations that break under intervention.

`conicfolio` unifies all three stages into a single stateless Cloud API operated by **Anagatam Technologies Private Limited**. Every prediction, statistical estimate, and operational plan passes an independent verification gate and returns with a deterministic SHA-256 audit receipt.

<p align="center">
  <img src="assets/architecture-three-pillars.png" alt="conicfolio Three-Pillar Closed-Loop Architecture: Krama, Sankhya, and Parama" width="100%">
</p>

| Pillar | Live Engines | Core Capabilities | Verification Gate |
|---|---:|---|---|
| **Krama** · Forecasting | 10 | Time-series and exogenous tabular forecasting, adaptive high-accuracy mode (`deep`), calibrated 9-decile non-crossing uncertainty bands (`q10`–`q90`), cross-series panel learning, intermittent demand, hierarchical reconciliation, structural break detection | `Certify-Forecast` (coverage & monotonicity) |
| **Sankhya** · Econometrics | 16 | Linear and generalized regression with robust/clustered standard errors, longitudinal & dynamic panel estimation, causal inference and policy evaluation, multivariate time-series, volatility and tail-risk modeling, survival analysis, Bayesian inference | `Certify-Stat` (identifiability, residuals & diagnostics) |
| **Parama** · Optimization | 18 | Continuous, mixed-integer, and nonlinear operational decisions across 18 industries—covering energy dispatch, supply chains, routing, scheduling, blending, packing, pricing, networks, and risk-aware capital allocation | `Certify-Parama` (feasibility & optimality proof) + `Heal-IIS` |

---

## All 18 Production Industries (Parama)

Every industry vertical ships with domain-native constraints, direct `Krama`/`Sankhya` uncertainty handoff, independent optimality certification (`Certify-Parama`), and minimal conflict diagnostics (`Heal-IIS`) whenever constraints are mutually infeasible.

<p align="center">
  <img src="assets/parama-18-industries.png" alt="All 18 Production Industries Supported by Parama" width="100%">
</p>

<details>
<summary><strong>Explore all 18 verticals and operational guarantees</strong></summary>

| # | Industry Vertical | Engine | Operational Scope & Certified Guarantees |
| :-: | :--- | :--- | :--- |
| **01** | **Energy & Power Grids** | `GridPulse` | AC power-flow dispatch, thermal & ramping unit commitment, and multi-period battery storage scheduling with certified optimality bounds |
| **02** | **Supply Chain & MEIO** | `FlowNet` | Capacitated facility placement, network flow, and multi-echelon safety stock driven by calibrated demand bands |
| **03** | **Last-Mile Fleet Routing** | `SwiftRoute` | Multi-depot vehicle routing with time windows, capacities, pickup-and-delivery constraints, and route feasibility verification |
| **04** | **Electric Vehicle Fleets** | `SwiftRoute-EV` | EV fleet routing with state-of-charge limits, charger selection, and nonlinear partial-charging schedules |
| **05** | **Food & Cold-Chain** | `FoodChain` | Perishable shelf-life decay inventory, temperature-controlled routing, recipe blending, and food production scheduling |
| **06** | **3D Packing & Cutting Stock** | `PackCube` | 3D container load planning and minimal-waste 1D/2D roll & sheet cutting with certified material yield bounds |
| **07** | **Chemical, Refining & Mining** | `RefinOpt` | Nonlinear multi-tank quality blending and precedence-constrained open-pit mine closure with certified optimality gaps |
| **08** | **Workforce & Crew Rostering** | `ShiftPulse` | Fair shift, rest-window, skill-coverage, and labor-compliance rostering with automatic infeasibility diagnostics |
| **09** | **Manufacturing & Construction** | `JobForge` | Flexible shop-floor sequencing with setup/maintenance windows and multi-resource project scheduling |
| **10** | **Healthcare Surgical OR** | `SurgFlow` | Operating-room block and case scheduling with turnover hygiene constraints and duration-risk overtime buffers |
| **11** | **Municipal Public Transit** | `TransitSync` | Periodic timetable synchronization, headway spacing, and passenger transfer-wait minimization |
| **12** | **Cloud Compute Scheduling** | `PodPack` | Multi-dimensional cluster placement across compute, memory, anti-affinity, and spot-capacity constraints |
| **13** | **Retail & Assortment Pricing** | `PriceCurve` | Cross-SKU demand substitution, markdown optimization, and discrete price-ladder revenue maximization |
| **14** | **Marketing Mix Modeling** | `MediaCone` | Diminishing-return channel saturation modeling and optimal multi-period marketing budget allocation |
| **15** | **Aviation Hub Capacity** | `AeroLink` | Hub slot congestion allocation, tail utilization, and single-failure-resilient network flow |
| **16** | **Aerospace SatCom Beams** | `OrbitSat` | Spot-beam power and throughput allocation resilient to atmospheric rain-fade uncertainty |
| **17** | **Telecom 5G Slicing** | `WaveSlice` | Latency-bounded slice allocation and N-1 link-failure resilient backbone traffic engineering |
| **18** | **Quantitative Finance** | `FolioQuant` | Factor risk allocation, cardinality-constrained construction, risk parity, and tail-risk control *(computation-only)* |

</details>

---

## Verified Performance Across Pillars & Industries

Every benchmark below is measured live on a single-node **Apple Silicon ARM64 CPU** and verified independently. We report both sub-millisecond wins and honest reference baselines.

<p align="center">
  <img src="assets/krama-conformal-and-benchmarks.png" alt="Krama 9-Decile Conformal Forecast and Cross-Pillar Multi-Industry Execution Speed" width="100%">
</p>

| Pillar · Workload | Domain | Scale | `conicfolio` | Independent Verification / Reference |
|---|---|---|---:|---|
| **Parama** · Open-Pit Mine Closure (`RefinOpt`) | Mining | 100 blocks, precedence graph | **0.08 ms** | `0.00%` proven optimality gap |
| **Parama** · 1D Roll Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 roll demands, 5 widths | **0.49 ms** | `0.00%` proven optimality gap |
| **Sankhya** · Robust Linear Regression (`OLS`) | Econometrics | `n=2,000, p=12` | **0.73 ms** | `Certify-Stat` standard-error parity `< 1e-10` |
| **Parama** · Factor Portfolio Allocation (`FolioQuant`) | Finance | `N=1,000`, box + sector | **0.99 ms** | **32.8×** vs. CVXPY baseline (`32.36 ms`) · KKT `4.66e-15` |
| **Parama** · Power Grid AC Dispatch (`GridPulse`) | Energy Grids | 14-bus network | **1.00 ms** | `0.00%` certified gap · primal viol `< 1e-7` |
| **Parama** · Exact Cardinality Allocation (`FolioQuant`) | Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. open-source reference (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Supply Chain Network Design (`FlowNet`) | Supply Chain | `12×30` network | **17.91 ms** | `0.00%` proven optimality gap |
| **Parama** · Last-Mile Fleet Routing (`SwiftRoute`) | Fleet Logistics | 25 stops, 5 vehicles | **32.48 ms** | **40.5% shorter** routes vs. greedy · `Certify-Route` |
| **Krama** · 9-Decile Conformal Forecast (`Auto`) | Forecasting | `T=120`, `H=24`, 9 deciles | **47.56 ms** | `79.2%` coverage on `80%` band · `0` crossings |
| **Parama** · Tail-Risk Allocation (`α=0.95`) | Finance | `N=100, T=500` | **127.96 ms** | `2.51×` vs. CVXPY (`320.85 ms`); `0.24×` vs. SciPy LP (`30.33 ms`) |

---

## Quickstart

Install the lightweight Python SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

Optional cookbook extras:

```bash
pip install "conicfolio[cookbook]"
```

Generate a free API key at [conicfolio.com](https://conicfolio.com) and call any pillar or industry vertical:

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
# 1. Krama — 9-decile calibrated forecast
curl -sS https://api.conicfolio.com/v1/krama/forecast \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series":[412,438,465,492,510,498,471,445,421,408,430,459],"horizon":6,"mode":"deep"}'

# 2. Sankhya — Econometric regression with robust standard errors
curl -sS https://api.conicfolio.com/v1/sankhya/ols \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"y":[1.2,2.1,2.9,4.2,5.0],"X":[[1,1],[1,2],[1,3],[1,4],[1,5]],"cov_type":"HC3"}'
```

---

## Security & Data Governance

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request payloads execute in isolated volatile memory and are cleared immediately upon response—never persisted to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data. Clients pass numerical inputs directly per request.
- **Supply-Chain Assurance:** Apache-2.0 licensed, CodeQL static analysis, Atheris fuzzing, Dependabot monitoring, SHA-256 hash-verified CI dependencies, SLSA Level 3 cryptographic release provenance, and continuous OpenSSF Scorecard auditing. See [SECURITY.md](SECURITY.md) for responsible disclosure.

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
