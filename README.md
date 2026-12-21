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

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-anagatam-conicfolio-d19f7fa5/badge.svg)](https://www.tensorblock.co/mcp/servers/github-anagatam-conicfolio-d19f7fa5)

**Predict what comes next with Krama. Prove what is true with Sankhya. Lock the optimal move with Parama.**  
*Built by **Anagatam Technologies** — 44 stateless cloud APIs where every answer carries an independent mathematical proof.*

</div>

---

## What is `conicfolio`?

Every high-performing biological brain survives through a continuous three-step loop known in neuroscience as **predictive coding**: anticipate what is about to happen, verify which signals truly drive the outcome, and commit to the best feasible move within physical limits.

Modern teams shatter that loop across disconnected tools. One pipeline outputs a single-number forecast with no uncertainty band. Another guesses which levers matter from noisy correlations. A third feeds those fragile numbers into spreadsheets or brittle rules—and only discovers the mistake after a stockout, thermal grid excursion, missed delivery window, or overtime cascade.

**`conicfolio` restores the complete decision loop inside one stateless HTTPS Cloud API.** It is built around **three core products**—**Krama** (Forecasting & Sequence Intelligence), **Sankhya** (Econometrics & Causal Proof), and **Parama** (Certified Mathematical Optimization)—powering **18+ industry solutions** (including **`FolioQuant`** for institutional buy-side finance, **`GridPulse`** for energy grids, **`FlowNet`/`SwiftRoute`** for supply chain & fleet, and **`SurgFlow`/`ShiftPulse`** for healthcare) so uncertainty, causal evidence, and operational constraints move together without loss. Every output passes an independent proof gate and returns sealed with a deterministic `SHA-256` audit digest.

<p align="center">
  <img src="assets/fig1-closed-loop-architecture.png" alt="Legacy fragmented pipelines versus the conicfolio unified closed-loop decision architecture" width="100%">
</p>

---

## The Three Core Products — Demonstrated on Real-World Data

### 1. Krama · Calibrated Forecasting (10 Cloud Engines)

Point forecasts hide risk until it breaks operations. **Krama** replaces single-number guesses with calibrated **9-decile non-crossing uncertainty bands** (`q10`–`q90`) across temporal series, exogenous tabular data, sparse/intermittent demand, hierarchical product trees, and structural regime shifts—independently checked by **`Certify-Forecast`** for monotonicity and empirical coverage.

*Real-world run 1 — Seasonal time-series: 24-month out-of-sample forecast on real monthly **NOAA Mauna Loa Observatory CO₂** observations (trained 1990–1999, evaluated on held-out 2000–2001 actuals).*

<p align="center">
  <img src="assets/fig2-krama-real-forecast.png" alt="Krama 24-month calibrated 9-decile forecast on real NOAA Mauna Loa CO2 data" width="100%">
</p>

*Real-world run 2 — Financial market volatility (through Dec 16, 2026): 21-trading-day out-of-sample calibrated 9-decile density cone on real daily **Nasdaq-100 ETF (`QQQ`)** closes (trained through Nov 16, 2026, evaluated on held-out Nov 17–Dec 16, 2026 actuals — `95.2%` empirical coverage (`20/21` days) on the `80%` calibrated risk band, `3.24%` MAPE, and `0` crossings in `174 ms`). Computation-only historical benchmark — not investment, financial, or trading advice.*

<p align="center">
  <img src="assets/fig2b-krama-market-cone.png" alt="Krama 21-trading-day calibrated density cone on real Nasdaq-100 ETF daily closes through Dec 16, 2026 (computation-only, not investment advice)" width="100%">
</p>

---

### 2. Sankhya · Econometrics & Statistical Inference (16 Cloud Engines)

Acting on spurious correlations wastes capital and capacity. **Sankhya** separates true causal drivers from noise across 16 statistical domains—linear and generalized regression with robust/clustered standard errors, longitudinal & dynamic panel estimation, causal inference and policy evaluation, multivariate time-series, volatility and tail-risk modeling, survival analysis, and Bayesian inference—verified by **`Certify-Stat`**.

*Real-world run 1 — Clinical biomarker inference: heteroskedasticity-robust (`HC3`) multivariate regression on real clinical progression data (`n = 442` patients, 10 standardized biomarkers), isolating statistically significant risk drivers from non-significant noise in `5.22 ms`.*

<p align="center">
  <img src="assets/fig3-sankhya-real-inference.png" alt="Sankhya HC3 robust inference forest plot on real clinical progression data (n=442)" width="100%">
</p>

*Real-world run 2 — Macroeconomic tail-risk inference: quantile regression (`q10`, `q50`, `q90`) across **50 years of real US Federal Reserve quarterly data** (`n = 202` quarters, 1959–2009), revealing how unemployment surges asymmetrically harder in contraction tails (`q90`) than average-case regressions capture.*

<p align="center">
  <img src="assets/fig3b-sankhya-okun-quantiles.png" alt="Sankhya tail-risk quantile regression on 50 years of real US Federal Reserve macro data" width="100%">
</p>

---

### 3. Parama · Mathematical Optimization Across 18 Industries (18 Cloud Engines)

Knowing what might happen is only half the job—real operations must obey hard capacities, time windows, safety bounds, and physics simultaneously. **Parama** turns calibrated forecasts and proven elasticities into globally optimal operational plans verified by **`Certify-Parama`**. Whenever real-world rules contradict each other, **`Heal-IIS`** automatically pinpoints the minimal conflicting constraints instead of returning a silent failure.

*Real-world run 1 — Energy & Power Grids (`GridPulse`): certified optimal AC power dispatch across 19 load regimes on the standard **IEEE 14-Bus Power System** (`19/19 OPTIMAL_VERIFIED`, `0.000%` max optimality gap, `0.80 ms` median solve), transitioning cleanly from baseload to mid-merit and peaking units while accounting for nonlinear AC line losses.*

<p align="center">
  <img src="assets/fig4-parama-real-optimization.png" alt="Parama certified optimal AC power dispatch across real IEEE 14-Bus load regimes" width="100%">
</p>

*Real-world run 2 — Last-Mile Fleet Routing (`SwiftRoute`): certified 5-vehicle capacitated dispatch across **25 real Manhattan NYC landmark GPS coordinates** from a Midtown hub (`49.1 km` total fleet distance — **`20.6%` shorter** than a greedy nearest-neighbor baseline in `55.2 ms`).*

<p align="center">
  <img src="assets/fig4b-parama-manhattan-routing.png" alt="Parama certified multi-vehicle fleet routing network across 25 real Manhattan landmarks" width="100%">
</p>

*Real-world run 3 — Industrial Material Yield (`PackCube`): exact optimal cutting-pattern blueprint fulfilling **1,713 industrial roll orders** across 5 widths from `1,000 mm` master rolls (`496` rolls matching the theoretical integer lower bound, **`0.00%` proven optimality gap**, **`98.41%` material utilization**, solved in `0.76 ms`).*

<p align="center">
  <img src="assets/fig4c-parama-cutting-stock-layout.png" alt="Parama certified optimal 1D roll cutting layout across 1,713 industrial orders" width="100%">
</p>

---

## All 18 Production Industries Covered by Parama

Every vertical below ships as a dedicated cloud endpoint with domain-native constraints, direct `Krama`/`Sankhya` uncertainty handoff, **`Certify-Parama`** optimality proofs, and **`Heal-IIS`** conflict diagnostics:

| # | Industry Vertical | Engine | Real-World Operational Scope |
| :-: | :--- | :--- | :--- |
| **01** | **Energy & Power Grids** | `GridPulse` | AC power-flow dispatch, thermal & ramping unit commitment, and multi-period battery storage scheduling |
| **02** | **Supply Chain & MEIO** | `FlowNet` | Capacitated facility placement, multi-echelon network flow, and safety stock driven by calibrated demand bands |
| **03** | **Last-Mile Fleet Routing** | `SwiftRoute` | Multi-depot vehicle routing with delivery time windows, capacities, pickup-and-delivery limits, and route verification |
| **04** | **Electric Vehicle Fleets** | `SwiftRoute-EV` | EV fleet routing with state-of-charge limits, charger selection, and nonlinear partial-charging schedules |
| **05** | **Food & Cold-Chain** | `FoodChain` | Perishable shelf-life decay inventory, temperature-controlled routing, recipe blending, and food production scheduling |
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

---

## Verified Cross-Pillar Benchmarks

Measured live on a single-node **Apple Silicon ARM64 CPU**—reporting both sub-millisecond wins and honest reference baselines:

| Pillar · Workload | Industry | Problem Scale | `conicfolio` | Independent Verification / Reference |
|---|---|---|---:|---|
| **Parama** · Open-Pit Mine Closure (`RefinOpt`) | Mining | 100 blocks, precedence graph | **0.08 ms** | `0.00%` proven optimality gap |
| **Parama** · 1D Roll Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 roll demands, 5 widths | **0.49 ms** | `0.00%` proven optimality gap |
| **Sankhya** · Robust Linear Regression (`OLS`) | Econometrics | `n=2,000, p=12` | **0.73 ms** | `Certify-Stat` standard-error parity `< 1e-10` |
| **Parama** · IEEE 14-Bus AC Dispatch (`GridPulse`) | Energy Grids | 14-bus network, 19 load levels | **0.80 ms** | `0.000%` certified gap · `19/19 PASS` |
| **Parama** · Factor Portfolio Allocation (`FolioQuant`) | Finance | `N=1,000`, box + sector | **0.99 ms** | **32.8×** vs. CVXPY baseline (`32.36 ms`) · KKT `4.66e-15` |
| **Sankhya** · Clinical Progression Study (`OLS-HC3`) | Healthcare | `n=442`, 10 real biomarkers | **5.22 ms** | `Certify-Stat: PASS` · `R² = 0.518` |
| **Parama** · Exact Cardinality Allocation (`FolioQuant`) | Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. open-source reference (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Supply Chain Network Design (`FlowNet`) | Supply Chain | `12×30` network | **17.91 ms** | `0.00%` proven optimality gap |
| **Parama** · Last-Mile Fleet Routing (`SwiftRoute`) | Fleet Logistics | 25 stops, 5 vehicles | **32.48 ms** | **40.5% shorter** routes vs. greedy · `Certify-Route` |
| **Krama** · 9-Decile Calibrated Forecast (`Auto`) | Forecasting | `T=120`, `H=24`, 9 deciles | **47.56 ms** | `0` quantile crossings · `Certify-Forecast: PASS` |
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

Generate a free API key at [conicfolio.com](https://conicfolio.com) and call any pillar or industry:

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

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request payloads execute in isolated volatile memory and clear immediately upon response—never written to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data; clients pass numerical arrays directly per request.
- **Zero Backend Code in Public SDK:** This Apache-2.0 repository contains strictly the lightweight thin-client Python SDK, CLI, and documentation—verified with CodeQL SAST, Atheris fuzzing, SHA-256 hash-pinned CI, SLSA Level 3 cryptographic release provenance, and OpenSSF Scorecard (`8.0/10`). See [SECURITY.md](SECURITY.md) for responsible disclosure.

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
