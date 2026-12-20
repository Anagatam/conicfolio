<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="360">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence Cloud API — Forecasting, Econometrics &amp; Optimization Across 18 Industries</h3>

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

**Predict what comes next with Krama. Prove what is true with Sankhya. Lock the optimal move with Parama.**  
*Built by **Anagatam Technologies** — 44 stateless cloud APIs where every output carries an independent mathematical proof.*

</div>

---

## What is `conicfolio`?

Every high-functioning biological brain survives through a continuous three-step loop known in neuroscience as **predictive coding**: anticipate what is about to happen, test which signals truly drive the outcome, and commit to the best action within physical limits.

Modern organizations break that loop into pieces. One team produces a single-number forecast with no calibrated uncertainty. Another team guesses which levers matter from noisy correlations. A third team feeds those flawed numbers into spreadsheets or brittle rules—and only discovers the mistake after a stockout, grid excursion, missed delivery window, or overtime surge.

**`conicfolio` restores the complete decision loop inside one stateless HTTPS Cloud API.** Instead of shipping separate point tools, `conicfolio` unifies **44 specialized cloud engines** across three pillars—**Krama** (Forecasting), **Sankhya** (Econometrics & Statistical Inference), and **Parama** (Mathematical Optimization across 18 industries)—so uncertainty, causal proof, and hard operational constraints flow together without loss. Every response passes an independent verification gate and returns sealed with a deterministic `SHA-256` audit digest.

<p align="center">
  <img src="assets/fig1-closed-loop-architecture.png" alt="Figure 1: Legacy fragmented pipelines versus the conicfolio unified closed-loop decision architecture" width="100%">
</p>

---

## The Three Solutions

| Solution | Role in the Loop | Live Engines | What It Solves | Independent Proof Gate |
|---|---|---:|---|---|
| **Krama** | **Predict** what comes next | 10 | Replaces brittle single-point forecasts with calibrated **9-decile non-crossing uncertainty bands** (`q10`–`q90`) across time series, exogenous tabular data, sparse/intermittent demand, hierarchical product trees, and structural regime breaks. | `Certify-Forecast` *(monotonicity & empirical coverage)* |
| **Sankhya** | **Prove** what actually drives outcomes | 16 | Separates real cause from coincidence—delivering linear and generalized regression with robust/clustered standard errors, longitudinal & dynamic panel estimation, causal inference and policy evaluation, volatility/tail-risk modeling, survival analysis, and Bayesian inference. | `Certify-Stat` *(identifiability, residuals & diagnostics)* |
| **Parama** | **Decide** the best feasible action | 18 | Converts calibrated bands, causal elasticities, and hard physical/business constraints into globally optimal operational plans across **18 production industries**—and isolates exact minimal conflicts whenever constraints contradict each other. | `Certify-Parama` *(feasibility & optimality proof)* + `Heal-IIS` |

---

## How `conicfolio` Works in Real Life

Because all three pillars share one data contract, teams can run any pillar standalone **or** chain all three in milliseconds inside production pipelines:

<p align="center">
  <img src="assets/fig2-real-world-workflows.png" alt="Figure 2: Real-world operational workflows across Energy, Supply Chain, and Healthcare, plus all 18 production industries" width="100%">
</p>

### Real-World Operational Walkthroughs

1. **Energy & Power Grids (`GridPulse`)** — A regional grid operator streams historical demand and weather feeds. **Krama** generates calibrated 24-hour load and solar uncertainty bands; **Sankhya** quantifies price sensitivity and outage risk; **Parama** dispatches generators and battery storage with zero thermal violations and a certified optimality receipt.
2. **Supply Chain & Last-Mile Fleets (`FlowNet` + `SwiftRoute`)** — A distributor sends store order histories, warehouse capacities, and delivery time windows. **Krama** forecasts store-level demand deciles; **Sankhya** isolates promotional lift and supplier lead-time drivers; **Parama** positions safety stock and dispatches time-windowed vehicle routes that cut travel distance while guaranteeing every service window.
3. **Hospitals & Shift-Based Operations (`SurgFlow` + `ShiftPulse`)** — Scheduling surgical blocks or 24/7 clinical staff by average durations guarantees cascading overtime. **Krama** estimates upper-tail case duration quantiles (`q80`/`q90`); **Sankhya** identifies overtime bottlenecks; **Parama** builds overtime-resilient operating-room blocks and labor-compliant rosters—automatically triggering `Heal-IIS` to pinpoint exact conflicting rules if a schedule is over-constrained.
4. **Pricing, Manufacturing & Capital (`PriceCurve`, `PackCube`, `RefinOpt`, `FolioQuant`)** — Retail teams pair **Sankhya** cross-SKU demand elasticities with **Parama** price ladders; industrial plants minimize roll-cutting waste and optimize nonlinear multi-tank quality blending; quantitative desks compute risk-aware, constraint-verified capital allocations *(strictly computation-only; zero investment advice)*.

<details>
<summary><strong>Explore all 18 production industries in Parama</strong></summary>

| # | Industry Vertical | Engine | Operational Scope & Certified Guarantees |
| :-: | :--- | :--- | :--- |
| **01** | **Energy & Power Grids** | `GridPulse` | AC power-flow dispatch, thermal & ramping unit commitment, and multi-period battery storage scheduling |
| **02** | **Supply Chain & MEIO** | `FlowNet` | Capacitated facility placement, network flow, and multi-echelon safety stock driven by calibrated demand bands |
| **03** | **Last-Mile Fleet Routing** | `SwiftRoute` | Multi-depot vehicle routing with time windows, capacities, pickup-and-delivery limits, and route verification |
| **04** | **Electric Vehicle Fleets** | `SwiftRoute-EV` | EV fleet routing with state-of-charge limits, charger selection, and nonlinear partial-charging schedules |
| **05** | **Food & Cold-Chain** | `FoodChain` | Perishable shelf-life decay inventory, temperature-controlled routing, recipe blending, and production scheduling |
| **06** | **Municipal Public Transit** | `TransitSync` | Periodic timetable synchronization, headway spacing, and passenger transfer-wait minimization |
| **07** | **3D Packing & Cutting Stock** | `PackCube` | 3D container load planning and minimal-waste 1D/2D roll & sheet cutting with certified material yield bounds |
| **08** | **Chemical, Refining & Mining** | `RefinOpt` | Nonlinear multi-tank quality blending and precedence-constrained open-pit mine closure with certified gaps |
| **09** | **Workforce & Crew Rostering** | `ShiftPulse` | Fair shift, rest-window, skill-coverage, and labor-compliance rostering with automatic conflict diagnostics |
| **10** | **Manufacturing & Projects** | `JobForge` | Flexible shop-floor sequencing with setup/maintenance blackouts and multi-resource project scheduling |
| **11** | **Healthcare Surgical OR** | `SurgFlow` | Operating-room block and case scheduling with turnover hygiene constraints and duration-risk overtime buffers |
| **12** | **Cloud Compute Placement** | `PodPack` | Multi-dimensional cluster placement across compute, memory, anti-affinity, and spot-capacity constraints |
| **13** | **Retail & Assortment Pricing** | `PriceCurve` | Cross-SKU demand substitution, markdown planning, and discrete price-ladder revenue optimization |
| **14** | **Marketing Mix Modeling** | `MediaCone` | Diminishing-return channel saturation modeling and optimal multi-period marketing budget allocation |
| **15** | **Aviation Hub Capacity** | `AeroLink` | Hub slot congestion allocation, tail utilization, and single-failure-resilient network flow |
| **16** | **Aerospace SatCom Beams** | `OrbitSat` | Spot-beam power and throughput allocation resilient to atmospheric rain-fade uncertainty |
| **17** | **Telecom 5G Slicing** | `WaveSlice` | Latency-bounded slice allocation and N-1 link-failure resilient backbone traffic engineering |
| **18** | **Quantitative Finance** | `FolioQuant` | Factor risk allocation, cardinality-constrained construction, risk parity, and tail-risk control *(computation-only)* |

</details>

---

## Verified Empirical Performance

A human blink takes **100–400 ms**. Most `conicfolio` engines solve and independently certify production problems well inside a single blink—measured live on a single-node **Apple Silicon ARM64 CPU**, reporting both wins and honest reference baselines:

<p align="center">
  <img src="assets/fig3-verified-performance.png" alt="Figure 3: Krama live 9-decile calibrated forecast and cross-pillar multi-industry solve latency" width="100%">
</p>

| Pillar · Workload | Industry | Problem Scale | `conicfolio` | Independent Verification / Reference |
|---|---|---|---:|---|
| **Parama** · Open-Pit Mine Closure (`RefinOpt`) | Mining | 100 blocks, precedence graph | **0.08 ms** | `0.00%` proven optimality gap |
| **Parama** · 1D Roll Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 roll demands, 5 widths | **0.49 ms** | `0.00%` proven optimality gap |
| **Sankhya** · Robust Linear Regression (`OLS`) | Econometrics | `n=2,000, p=12` | **0.73 ms** | `Certify-Stat` standard-error parity `< 1e-10` |
| **Parama** · Factor Portfolio Allocation (`FolioQuant`) | Finance | `N=1,000`, box + sector | **0.99 ms** | **32.8×** vs. CVXPY baseline (`32.36 ms`) · KKT `4.66e-15` |
| **Parama** · Power Grid AC Dispatch (`GridPulse`) | Energy Grids | 14-bus network | **1.00 ms** | `0.00%` certified gap · primal viol `< 1e-7` |
| **Parama** · Exact Cardinality Allocation (`FolioQuant`) | Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. open-source reference (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Supply Chain Network Design (`FlowNet`) | Supply Chain | `12×30` network | **17.91 ms** | `0.00%` proven optimality gap |
| **Parama** · Last-Mile Fleet Routing (`SwiftRoute`) | Fleet Logistics | 25 stops, 5 vehicles | **32.48 ms** | **40.5% shorter** routes vs. greedy · `Certify-Route` |
| **Krama** · 9-Decile Calibrated Forecast (`Auto`) | Forecasting | `T=120`, `H=24`, 9 deciles | **47.56 ms** | `79.2%` coverage on `80%` band · `0` crossings |
| **Parama** · Tail-Risk Allocation (`α=0.95`) | Finance | `N=100, T=500` | **127.96 ms** | `2.51×` vs. CVXPY (`320.85 ms`); `0.24×` vs. SciPy LP (`30.33 ms`) |

---

## Quickstart

Install the lightweight thin-client Python SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

Optional cookbook extras:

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

Or call **Krama**, **Sankhya**, and **Parama** directly over HTTPS (`https://api.conicfolio.com`)—or connect AI agents via the native **Model Context Protocol** endpoint at `https://api.conicfolio.com/mcp`:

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

## Security, Zero Retention & Supply-Chain Integrity

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` runs exclusively as a stateless HTTPS Cloud API. Request payloads execute inside isolated volatile memory and clear immediately upon response—never written to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data; clients supply numerical arrays directly per request.
- **Audited Public Tooling:** This public repository contains strictly the lightweight Apache-2.0 Python SDK, CLI, and documentation—verified with CodeQL SAST, Atheris fuzzing, SHA-256 hash-pinned CI, SLSA Level 3 cryptographic release provenance, and OpenSSF Scorecard (`8.0/10`). See [SECURITY.md](SECURITY.md) for responsible disclosure.

---

## Resources

- **Platform & Interactive Sandbox:** [conicfolio.com](https://conicfolio.com)
- **Documentation & Cookbooks:** [conicfolio.com/docs](https://conicfolio.com/docs)
- **Live Benchmarks:** [conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Free Academic Tier:** [conicfolio.com/#pricing](https://conicfolio.com/#pricing)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

*`conicfolio` is a cloud decision intelligence platform (Krama, Sankhya, and Parama) built and operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
