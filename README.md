<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/conicfolio-wordmark.png" width="360">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence Cloud API — Forecasting &amp; Optimization Across 18 Industries</h3>

<div align="center">

[![PyPI version](https://img.shields.io/pypi/v/conicfolio.svg?logo=pypi&logoColor=white&color=0284C7&label=pypi)](https://pypi.org/project/conicfolio/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/conicfolio.svg?logo=pypi&logoColor=white&color=4F46E5&label=downloads)](https://pypi.org/project/conicfolio/)
[![Python Versions](https://img.shields.io/pypi/pyversions/conicfolio.svg?logo=python&logoColor=white&color=2563EB&label=python)](https://pypi.org/project/conicfolio/)
[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-76%20tools-1E293B.svg?logo=modelcontextprotocol&logoColor=white)](https://registry.modelcontextprotocol.io/v0.1/servers?search=conicfolio)
[![mcptry](https://mcptry.com/badge/io.github.Anagatam/conicfolio)](https://mcptry.com/servers/io.github.Anagatam/conicfolio)
[![License](https://img.shields.io/badge/license-Apache--2.0-DC2626.svg?logo=apache&logoColor=white)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white&color=16A34A)](https://github.com/Anagatam/conicfolio/actions)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/codeql.yml?branch=main&label=CodeQL&logo=github&logoColor=white&color=0EA5E9)](https://github.com/Anagatam/conicfolio/security/code-scanning)
[![Codecov](https://codecov.io/gh/Anagatam/conicfolio/graph/badge.svg)](https://codecov.io/gh/Anagatam/conicfolio)
[![Testing](https://img.shields.io/badge/tests-Diff%20%2B%20Metamorphic%20%2B%20Fuzz-D97706.svg)](https://conicfolio.com/benchmarks)
[![Code Style](https://img.shields.io/badge/lint-ruff-475569.svg)](https://docs.astral.sh/ruff/)
[![Type Checking](https://img.shields.io/badge/typing-mypy-7C3AED.svg)](https://mypy-lang.org/)
[![SLSA Provenance](https://img.shields.io/badge/SLSA-Level%203%20Signed-1D4ED8.svg)](https://github.com/Anagatam/conicfolio/releases)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Anagatam/conicfolio/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Anagatam/conicfolio)
[![Startup India DPIIT](https://img.shields.io/badge/Startup%20India%20DPIIT-DIPP158593-F26522.svg)](https://www.startupindia.gov.in/content/sih/en/block-chain-recognised-certificate.html?DIPP=DIPP158593)
[![Covered by Argos Visual Testing](https://argos-ci.com/badge.svg)](https://app.argos-ci.com/anagatam/conicfolio-platform/reference)

**Predict what comes next with Krama. Lock the optimal move with Parama.**  
*Built by **Anagatam Technologies** — stateless cloud APIs where every answer carries an independent mathematical proof.*

<sub>
<a href="#the-two-core-products--demonstrated-on-real-world-data">Core Products</a> ·
<a href="#all-18-canonical-production-industries-covered-by-parama">18 Verticals</a> ·
<a href="#verified-live-production--cross-pillar-benchmarks">Benchmarks</a> ·
<a href="#quickstart">Quickstart</a> ·
<a href="#python-sdk-namespaces--repository-layout">SDK &amp; Repo</a> ·
<a href="#ai-agents-model-context-protocol-mcp--76-tools--machine-discovery">MCP (76 Tools)</a> ·
<a href="#security-zero-retention--supply-chain-integrity">Security</a> ·
<a href="#citation">Cite</a>
</sub>

</div>

---

## What is `conicfolio`?

Every high-performing biological brain survives through a continuous closed loop known in neuroscience as **predictive coding**: anticipate what is about to happen under uncertainty, and commit to the best feasible move within physical limits.

Modern teams shatter that loop across disconnected tools. One pipeline outputs a single-number forecast with no uncertainty band. Another feeds those fragile point averages into spreadsheets or brittle rules—and only discovers the mistake after a stockout, thermal grid excursion, missed delivery window, or overtime cascade.

**`conicfolio` restores the complete decision loop inside one stateless HTTPS Cloud API.** It is built around **two core products**—**Krama** (Conformal Forecasting & Sequence Intelligence) and **Parama** (Certified Mathematical Optimization)—powering **18 canonical industry verticals** across **Space & Aerospace (`OrbitSat`)**, **Aviation & Defense (`AeroLink`)**, **Power Grids (`GridPulse`)**, **Supply Chain & Cold-Chain (`ChainFlow`, `FlowNet`)**, **Fleet & EV Routing (`SwiftRoute`, `VoltRoute`)**, **Manufacturing & Packing (`JobForge`, `PackCube`)**, **Healthcare & Workforce (`SurgFlow`, `ShiftPulse`)**, **Telecom 5G & Cloud GPU (`WaveSlice`, `PodPack`)**, **Refining & Process (`RefinOpt`)**, **Retail, Ad-Tech & Transit (`PriceCurve`, `MediaCone`, `TransitSync`)**, and **Quantitative Finance (`FolioQuant`)**. Every output passes an independent proof gate and returns sealed with a deterministic `SHA-256` audit digest.

| Metric | Live Production Value (`2026.12.1`) |
| :--- | :--- |
| **Canonical Industry Verticals** | **18** (`Parama`) + **10** calibrated forecasting engines (`Krama`) |
| **OpenAPI 3.1 Surface** | **315** live REST paths · **308** strict Pydantic v2 (`extra="forbid"`) schemas |
| **Model Context Protocol (`/mcp`)** | **76** deduplicated tools · Official MCP Registry (`io.github.Anagatam/conicfolio`) |
| **Execution Core** | Pure-safe-Rust (`#![deny(unsafe_code)]`) · stateless volatile RAM (**0 B** retained) |
| **Release Cadence** | Calendar Versioning (`YYYY.MM.PATCH`) · Apache-2.0 thin-client SDK |

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig1-closed-loop-architecture.png" alt="Legacy fragmented pipelines versus the conicfolio unified closed-loop decision architecture" width="100%">
</p>

---

## The Two Core Products — Demonstrated on Real-World Data

### 1. Krama · Calibrated Forecasting (10 Cloud Engines)

Point forecasts hide risk until it breaks operations. **Krama** replaces single-number guesses with calibrated **9-decile non-crossing uncertainty bands** (`q10`–`q90`) across temporal series, exogenous tabular data, sparse/intermittent demand, hierarchical product trees, and structural regime shifts—independently checked by **`Certify-Forecast`** for monotonicity and empirical coverage.

*Real-world run 1 — Seasonal time-series: 24-month out-of-sample forecast on real monthly **NOAA Mauna Loa Observatory CO₂** observations (trained 1990–1999, evaluated on held-out 2000–2001 actuals).*

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig2-krama-real-forecast.png" alt="Krama 24-month calibrated 9-decile forecast on real NOAA Mauna Loa CO2 data" width="100%">
</p>

*Real-world run 2 — Financial market volatility (through Dec 16, 2026): 21-trading-day out-of-sample calibrated 9-decile density cone on real daily **Nasdaq-100 ETF (`QQQ`)** closes (trained through Nov 16, 2026, evaluated on held-out Nov 17–Dec 16, 2026 actuals — `95.2%` empirical coverage (`20/21` days) on the `80%` calibrated risk band, `3.24%` MAPE, and `0` crossings in `174 ms`). Computation-only historical benchmark — not investment, financial, or trading advice.*

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig2b-krama-market-cone.png" alt="Krama 21-trading-day calibrated density cone on real Nasdaq-100 ETF daily closes through Dec 16, 2026 (computation-only, not investment advice)" width="100%">
</p>

---

### 2. Parama · Mathematical Optimization Across 18 Industries (18 Cloud Engines)

Knowing what might happen is only half the job—real operations must obey hard capacities, time windows, safety bounds, and physics simultaneously. **Parama** turns calibrated forecasts into globally optimal operational plans verified by **`Certify-Parama`**. Whenever real-world rules contradict each other, **`Heal-IIS`** automatically pinpoints the minimal conflicting constraints instead of returning a silent failure.

*Real-world run 1 — Energy & Power Grids (`GridPulse`): certified optimal AC power dispatch across 19 load regimes on the standard **IEEE 14-Bus Power System** (`19/19 OPTIMAL_VERIFIED`, `0.000%` max optimality gap, `0.80 ms` median solve), transitioning cleanly from baseload to mid-merit and peaking units while accounting for nonlinear AC line losses.*

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig4-parama-real-optimization.png" alt="Parama certified optimal AC power dispatch across real IEEE 14-Bus load regimes" width="100%">
</p>

*Real-world run 2 — Last-Mile Fleet Routing (`SwiftRoute`): certified 5-vehicle capacitated dispatch across **25 real Manhattan NYC landmark GPS coordinates** from a Midtown hub (`49.1 km` total fleet distance — **`20.6%` shorter** than a greedy nearest-neighbor baseline in `55.2 ms`).*

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig4b-parama-manhattan-routing.png" alt="Parama certified multi-vehicle fleet routing network across 25 real Manhattan landmarks" width="100%">
</p>

*Real-world run 3 — Industrial Material Yield (`PackCube`): exact optimal cutting-pattern blueprint fulfilling **1,713 industrial roll orders** across 5 widths from `1,000 mm` master rolls (`496` rolls matching the theoretical integer lower bound, **`0.00%` proven optimality gap**, **`98.41%` material utilization**, solved in `0.76 ms`).*

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/fig4c-parama-cutting-stock-layout.png" alt="Parama certified optimal 1D roll cutting layout across 1,713 industrial orders" width="100%">
</p>

---

## All 18 Canonical Production Industries Covered by Parama

Every vertical below ships as a dedicated REST endpoint (`315` paths, `308` strict Pydantic v2 `extra="forbid"` schemas, `0` untyped vertical array items), `76` zero-duplicate MCP tools, **`Certify-Parama`** SHA-256 optimality proofs, **`Heal-IIS`** conflict diagnostics, and one-click 2-panel executive PNGs (`output_format="png"` or `include_charts_base64=true`):

| # | Canonical Vertical | Industry Domain | Core Endpoints | Live Scope & Verified Capability |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **[FolioQuant](https://conicfolio.com/folioquant)** | Quantitative Finance, Valuation & Derivatives | `/v1/portfolio:*`, `/v1/valuation:full_model`, `/v1/options:*`, `/v1/factors:*`, `/v1/backtest:*`, `/v1/institutions:*` | `0.126 ms` Factor QP (`315.5×` vs PyPortfolioOpt), CVaR-DRO, Exact MIQP (`1,711×`), 10-tab live-formula Excel valuation (`466–587` formulas, `100%` `<v>` cached), Bates SVJ/Heston/SABR/`2.66 ms` CN-PDE + Dealer GEX OS, 3,480-item Factor Library, CPCV backtesting & 8 institutional verticals *(computation-only)* |
| **02** | **[OrbitSat](https://conicfolio.com/orbitsat)** | Aerospace, Space, Orbital Mechanics & SatCom | `/v1/orbitsat:powered_descent`, `:oisl_routing`, `:rf_satcom_beam`, `:constellation_tasking`, `:conjunction_avoidance`, `:rendezvous_rpo`, `:station_keeping`, `:launch_rideshare`, `:walker_constellation`, `:orbital_transfer`, `/v1/networks/space:allocate` | **10 dedicated space engines:** Mars MSL Acikmese–Ploen LCvx (`1.22 s` live / `195 ms` local, `0.00e+00 m` error), 24-node Walker-Delta N-1 OISL laser routing (`40.1 ms`, `5.06e-10` residual), 16-beam Ka-band anti-jam RF SatCom (`1.33 ms`, `< 1e-8` Shannon parity), AEOS tasking, Foster Pc CAM, CWH docking & orbital transfers |
| **03** | **[AeroLink](https://conicfolio.com/aerolink)** | Aviation, Airlines, Defense Fleet & eVTOL UTM | `/v1/aerolink:tanker_refueling`, `:fleet_readiness`, `:airlift_mission`, `:tail_mro_recovery`, `:atfm_ground_delay`, `:contrail_trajectory`, `:crew_pairing`, `:utm_evtol_corridor`, `/v1/networks/aviation:allocate` | **9 dedicated aviation engines:** KARMA/AROE boom-vs-drogue tanker refueling MILP, RAND METRIC LRU spares readiness, strategic airlift MTOW & CG `% MAC` balance, IROPS tail/MRO recovery, ATFM GDP, 4D contrail eco-routing, FAR 117/DGCA crew pairing, eVTOL UTM corridors & `0.40 ms` hub allocation |
| **04** | **[GridPulse](https://conicfolio.com/gridpulse)** | Power Grids, AC-OPF & BESS Storage | `/v1/grid/acopf:dispatch` | SOCP AC-OPF dispatch (`0.80 ms` IEEE 14-Bus, `0.000%` gap), 24h BESS arbitrage, nodal LMP duals, carbon caps & explicit `allow_negative_costs` curtailment guard |
| **05** | **[ChainFlow](https://conicfolio.com/chainflow)** | Multi-Echelon Supply Chain Inventory | `/v1/supply-chain/inventory:optimize` | Two-stage stochastic MEIO base-stock optimization with CVaR tail risk, capacity coupling & direct Krama forecast handoff |
| **06** | **[SwiftRoute](https://conicfolio.com/swiftroute)** | Last-Mile Delivery, CVRPTW & PDPTW | `/v1/routing/last-mile:dispatch`, `:fleet:optimize`, `:vrptw:optimize`, `:pdptw:optimize` | Compiled Rust HGS/ALNS routing (`55.2 ms` 25-landmark Manhattan, `20.6%` shorter), HOS breaks, LIFO precedence & `Certify-Route` SHA-256 verification |
| **07** | **[ShiftPulse](https://conicfolio.com/shiftpulse)** | Workforce & Crew Shift Rostering | `/v1/scheduling/workforce:solve` | CP-SAT multi-day shift coverage with anti-clopening labor rest rules, skill matching, live shift pinning & fairness weights |
| **08** | **[JobForge](https://conicfolio.com/jobforge)** | Manufacturing Flexible Job-Shop (FJSP) | `/v1/manufacturing/job-shop:schedule` | CP-SAT disjunctive Gantt scheduling across alternative machines with sequence setups, due dates & maintenance blackouts |
| **09** | **[PackCube](https://conicfolio.com/packcube)** | Warehousing, 3D Bin Packing & Cutting Stock | `/v1/packing/container-3d:solve`, `:cutting-stock:solve` | Collision-free 3D `(x, y, z)` placement with gravity/fragile/CG checks; `1,713`-order 2D roll cutting (`98.41%` yield, `0.00%` gap in `0.76 ms`) |
| **10** | **[PriceCurve](https://conicfolio.com/pricecurve)** | Retail & Dynamic Markdown Pricing | `/v1/pricing/markdown:optimize` | Elasticity-driven gross-margin maximization under sell-through floors, markdown caps & discrete price ladders |
| **11** | **[WaveSlice](https://conicfolio.com/waveslice)** | Telecom & 5G Network Slicing | `/v1/networks/telecom:allocate` | Conic SLA-fair 5G bandwidth slicing (`0.982` Jain fairness, `<= 95%` congestion cap) with 2-panel PNG dashboards |
| **12** | **[SurgFlow](https://conicfolio.com/surgflow)** | Healthcare & Clinical Surgical OR | `/v1/scheduling/surgical-or:solve` | CP-SAT operating suite block packing with sterile turnover windows, robust duration buffers & emergency reserve capacity |
| **13** | **[PodPack](https://conicfolio.com/podpack)** | Cloud & AI GPU Cluster Bin Packing | `/v1/compute/gpu-packing:solve` | Exact MILP GPU/VRAM/vCPU consolidation across spot & on-demand cluster nodes with anti-affinity spread |
| **14** | **[RefinOpt](https://conicfolio.com/refinopt)** | Oil, Gas, Refinery & Chemical Blending | `/v1/process/blending:solve` | Minimum-cost crude/fuel LP & chance-constrained SOCP (`0.00e+00` exact parity vs SciPy HiGHS `$82,800.00`) with sulfur/octane shadow duals |
| **15** | **[VoltRoute](https://conicfolio.com/voltroute)** | Electric Vehicle Fleet & CC-CV Charging | `/v1/routing/ev-fleet:optimize`, `/v1/routing/ev:optimize` | Dominance-pruned EV RCSP with load-dependent kWh/km burn, nonlinear partial CC-CV charging & guaranteed SoC floors |
| **16** | **[MediaCone](https://conicfolio.com/mediacone)** | Ad-Tech Media Mix Modeling (MMM) | `/v1/pricing/media-mix:optimize` | Global exponential-cone marketing budget allocation with Hill saturation, adstock carryover & marginal ROAS shadow prices |
| **17** | **[FlowNet](https://conicfolio.com/flownet)** | Food, Cold-Chain & India Dark-Store Q-Commerce | `/v1/food/*`, `/v1/food/india:*` | 12 engines: 2,500+ Indian dark-store lateral EV rebalancing, 10-min rider batching, FEFO age cohorts (`25.1×`), Arrhenius spoilage (`8.35 ms` CVaR network) & CIP scheduling (`49.9×`) |
| **18** | **[TransitSync](https://conicfolio.com/transitsync)** | Public Transit & Headway Timetabling | `/v1/scheduling/transit:solve` | Exact CP-SAT conflict-free corridor slot assignment & multi-line transfer headway synchronization |

---

## Verified Live Production & Cross-Pillar Benchmarks

Measured live on **Apple Silicon ARM64 CPU** and production **https://api.conicfolio.com** (`2026.12.1`, pure-safe-Rust core) with independent SciPy HiGHS, NumPy physics, and unscaled KKT verification:

| Pillar · Workload | Vertical | Problem Scale | `conicfolio` | Independent Verification / Reference |
|---|---|---|---:|---|
| **Parama** · Factor Portfolio QP (`FolioQuant`) | Quantitative Finance | `N=200`, box bounds | **0.126 ms** | **315.5×** vs. PyPortfolioOpt (`39.68 ms`) · KKT `1.37e-14` |
| **Parama** · Aviation Hub Allocation (`AeroLink`) | Aviation | Multi-hub conic SLA | **0.40 ms** | Jain fairness `0.985` · SHA-256 verified |
| **Parama** · 2D Roll Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 orders, 5 widths | **0.76 ms** | `0.00%` proven gap · `98.41%` material yield |
| **Parama** · IEEE 14-Bus AC-OPF (`GridPulse`) | Power Grids | 14-bus network, 19 regimes | **0.80 ms** | `0.000%` certified gap · `19/19 PASS` |
| **Parama** · Ka-Band HTS RF SatCom (`OrbitSat`) | Space & SatCom | 16 beams, jammer + rain fade | **1.33 ms** | **`< 1e-8`** (`6.52e-9`) independent NumPy Shannon parity |
| **Parama** · Refinery Crude Blending (`RefinOpt`) | Oil, Gas & Refining | Multi-feed sulfur/octane LP | **< 2.0 ms** | **`0.00e+00`** exact parity vs. SciPy HiGHS (`$82,800.00`) |
| **Parama** · American Crank–Nicolson PDE (`FolioQuant`) | Options Derivatives | `250×250` PSOR grid | **2.66 ms** | `0.0029%` vs. CRR(1000) · Heston/Bates PCP `< 1.14e-13` |
| **Parama** · Exact Cardinality MIQP (`FolioQuant`) | Quantitative Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. highspy OA (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Cold-Chain CVaR Network (`FlowNet`) | Food & Cold Chain | 12-node Arrhenius network | **8.35 ms** | `25.1×` FEFO age-cohort speedup · `49.9×` CIP scheduling |
| **Parama** · OISL Laser Mesh Routing (`OrbitSat`) | Space Constellations | 24-node Walker-Delta (N-1) | **40.1 ms** live | `5.06e-10` flow residual · `0` crashes / `50` adversarial probes |
| **Parama** · Mars MSL Powered Descent (`OrbitSat`) | Space Guidance (LCvx) | 1,905 kg wet, 40 steps | **1.22 s** live (`195 ms` local) | `0.00e+00 m` touchdown error · `7.33e-6` LCvx gap |
| **Krama** · Pooled Deep I(1) Panel Forecast (`Krama`) | Sequence AI | 4 real mutual funds, 30d OOS | **+3.3% to +29.2% MAE** | Beats naive random walk on 4/4 funds · ACI coverage |

---

## Live Industry Showcases Across All 18 Verticals

Every vertical resource wrapper in `conicfolio` accepts a typed JSON `payload` dict (and optional `idempotency_key`), returning an independently verified solution sealed with a deterministic `SHA-256` receipt.

### 1. Space, Orbital Mechanics & SatCom (`OrbitSat` — 10 Engines)

Solve Mars/lunar pinpoint landing via **Acikmese–Ploen Lossless Convexification (LCvx)** (`1.22 s` live, `0.00e+00 m` touchdown error), **24-node Walker-Delta N-1 resilient OISL laser mesh routing** (`40.1 ms` live, `5.06e-10` flow residual), **16-beam Ka-band anti-jam HTS RF SatCom water-filling** (`1.33 ms`, `< 1e-8` Shannon parity), AEOS constellation tasking, Foster $P_c$ debris conjunction avoidance, CWH docking RPO, station-keeping MPC, launch rideshare, and orbital transfers:

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/orbitsat_mars_lcvx.png" alt="OrbitSat Mars MSL Acikmese-Ploen LCvx powered-descent trajectory and thrust profile" width="100%">
</p>

```python
# Mars MSL Pinpoint Powered Descent (LCvx SOCP)
landing = client.orbitsat.powered_descent({
    "initial_position_m": [2000.0, 0.0, 1500.0],
    "initial_velocity_mps": [-100.0, 0.0, -75.0],
    "wet_mass_kg": 1905.0,
    "dry_mass_kg": 1505.0,
    "gravity_mps2": 3.7114,
    "min_thrust_n": 4972.0,
    "max_thrust_n": 13260.0,
    "isp_s": 225.0,
    "glide_slope_deg": 4.0,
    "n_steps": 40,
    "include_charts_base64": True,
})
```

### 2. Aviation, Defense Fleet & eVTOL UTM (`AeroLink` — 9 Engines)

Co-optimize **boom vs. drogue aerial tanker refueling** (`KC-46`, `IL-78`, `A330 MRTT`) with hard interface compatibility, **RAND METRIC multi-echelon LRU spares readiness**, strategic airlift MTOW & CG `% MAC` balance, airline IROPS tail/MRO recovery, ATFM ground delay programs, 4D contrail-avoiding eco-trajectories, FAR 117 / DGCA crew pairing, eVTOL UTM corridors, and `0.40 ms` hub slot allocation:

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/aerolink_tanker_refueling.png" alt="AeroLink boom vs drogue aerial tanker refueling MILP dashboard" width="100%">
</p>

```python
# Boom-vs-Drogue Aerial Tanker Refueling (HiGHS MILP)
mission = client.aerolink.tanker_refueling({
    "tankers": [
        {"id": "KC-46A", "refueling_system": "boom", "transferable_fuel_kg": 96000},
        {"id": "IL-78",  "refueling_system": "drogue", "transferable_fuel_kg": 85000},
    ],
    "receivers": [
        {"id": "F-35A",  "refueling_system": "boom", "fuel_required_kg": 14000},
        {"id": "RAFALE", "refueling_system": "drogue", "fuel_required_kg": 12000},
    ],
    "tracks": [{"id": "AR-NORTH", "distance_from_tanker_base_km": 420.0, "max_tankers": 2}],
})
```

### 3. Power Grids, Process Refining, Telecom 5G & Cloud GPU (`GridPulse`, `RefinOpt`, `WaveSlice`, `PodPack`)

- **`client.grid.acopf(payload)` (`GridPulse`):** Exact SOCP AC-OPF dispatch (`0.80 ms` on IEEE 14-Bus, `0.000%` gap) with 24h BESS arbitrage, nodal LMP duals, carbon limits, and `allow_negative_costs` curtailment guard.
- **`client.process.blending(payload)` (`RefinOpt`):** Minimum-cost refinery/chemical LP & chance-constrained SOCP (`0.00e+00` exact parity vs. SciPy HiGHS) with sulfur/octane shadow duals.
- **`client.networks.allocate(mode, payload)` (`WaveSlice`):** Conic SLA-fair 5G network slicing (`0.982` Jain fairness, `<= 95%` congestion ceiling).
- **`client.compute.gpu_packing(payload)` (`PodPack`):** Exact MILP GPU/VRAM/vCPU cluster bin-packing across spot & on-demand nodes with anti-affinity spread.

```python
# Refinery Crude Blending with exact sulfur & octane shadow duals
blend = client.process.blending({
    "feeds": [
        {"name": "Sweet_Crude", "unit_cost": 80.0, "sulfur_pct": 0.4, "octane": 92.0, "max_supply": 600.0},
        {"name": "Sour_Crude",  "unit_cost": 60.0, "sulfur_pct": 2.0, "octane": 86.0, "max_supply": 600.0},
    ],
    "target_demand": 500.0,
    "max_sulfur_pct": 1.2,
    "min_octane": 89.0,
})
```

### 4. Supply Chain, Cold-Chain, Fleet/EV Routing & 3D Packing (`FlowNet`, `ChainFlow`, `SwiftRoute`, `VoltRoute`, `PackCube`)

- **`client.food.*` (`FlowNet` — 12 engines):** Arrhenius spoilage cold-chain CVaR (`8.35 ms`), FEFO age-cohort inventory (`25.1×` speedup), CIP allergen changeover scheduling (`49.9×`), and pan-India 2,500+ dark-store lateral EV rebalancing & 10-min rider batching.
- **`client.routing.*` (`SwiftRoute` & `VoltRoute`):** Compiled Rust HGS/ALNS CVRPTW/PDPTW (`20.6%` shorter routes across 25 Manhattan landmarks in `55.2 ms`) and nonlinear CC-CV EV fleet charging & SoC-safe routing.
- **`client.supply_chain.inventory(payload)` (`ChainFlow`):** Multi-echelon two-stage stochastic base-stock inventory with direct Krama forecast handoff.
- **`client.packing.*` (`PackCube`):** Collision-free 3D container packing (gravity/fragile/CG checks) and exact 2D roll cutting stock (`98.41%` material yield, `0.00%` gap in `0.76 ms`).

### 5. Healthcare, Manufacturing, Workforce, Retail & Transit (`SurgFlow`, `JobForge`, `ShiftPulse`, `PriceCurve`, `MediaCone`, `TransitSync`)

- **`client.scheduling.surgical_or(payload)` (`SurgFlow`) & `.workforce(payload)` (`ShiftPulse`):** Exact CP-SAT operating-room block packing with sterile turnover & emergency buffers, plus zero-clopening clinician & crew shift rostering.
- **`client.manufacturing.job_shop(payload)` (`JobForge`):** Flexible Job-Shop Scheduling (FJSP) across alternative machines with sequence setups and maintenance windows.
- **`client.pricing.markdown(payload)` (`PriceCurve`) & `.media_mix(payload)` (`MediaCone`):** Elasticity markdown pricing and exponential-cone Marketing Mix Modeling (Hill saturation + adstock carryover).
- **`client.scheduling.transit(payload)` (`TransitSync`):** Conflict-free multi-line corridor timetabling and headway synchronization.

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/hlt_parama_01_surgflow_gantt.png" alt="SurgFlow certified hospital operating-room CP-SAT schedule" width="49%">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/ind_parama_02_jobforge_gantt.png" alt="JobForge certified flexible job-shop manufacturing schedule" width="49%">
</p>

### 6. Quantitative Finance, Valuation Excel & Derivatives (`FolioQuant` — Computation-Only)

For buy-side quant teams, corporate finance, and risk desks, `FolioQuant` exposes sub-millisecond portfolio optimization (`0.126 ms` Factor QP, `5.68 ms` Exact Cardinality MIQP, CVaR-DRO, ADRPC, Risk Parity, CFPB v2 binary workspaces via `client.portfolio.solve_fast`), 10-tab live-formula Excel corporate/BFSI/REIT valuation workbooks (`client.valuation.full_model`), 19-model derivatives & Dealer GEX analytics (`client.options`), a 3,480-item global factor library (`client.factors`), CPCV-guarded event-driven backtesting (`client.backtest`), 8 institutional finance OS engines (`client.institutions`), and the AI-Agent Hallucination Firewall (`client.agents.verify_and_repair`).

<p align="center">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/benchmark_speed_comparison.png" alt="FolioQuant verified end-to-end API latency, CFPB v2 payload compression, and 5,000-asset scaling curve" width="49%">
  <img src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/folioquant_options_suite.png" alt="FolioQuant 6-panel Options and Derivatives analytics dashboard" width="49%">
</p>

See runnable cookbooks across domains in [`examples/`](examples/) and the **[24-Chart Real-Data Gallery](docs/gallery/index.md)**.

---

## Quickstart

Install the lightweight thin-client Python SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

Optional extras:

```bash
pip install "conicfolio[cookbook]"   # 29 local CVXPY / Clarabel / SciPy reference recipes
pip install "conicfolio[data]"       # yfinance + pyarrow BYOD data connectors
```

Generate a free API key at [conicfolio.com](https://conicfolio.com) and call any pillar or industry:

```python
import os
from conicfolio import ConicfolioClient

client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])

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

Or call **Krama** directly over HTTPS (`https://api.conicfolio.com`):

```bash
# Krama — 9-decile calibrated forecast
curl -sS https://api.conicfolio.com/v1/krama/forecast \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series":[412,438,465,492,510,498,471,445,421,408,430,459],"horizon":6,"mode":"deep"}'
```

Verify your local environment and installed solvers with the bundled CLI:

```bash
conicfolio info       # Package version, Python runtime, and platform details
conicfolio doctor     # Optional dependencies and available open-source conic solvers
conicfolio cookbook   # List the 29 local formulation recipes in conicfolio.cookbook
```

---

## Python SDK Namespaces & Repository Layout

### Verified `ConicfolioClient` Namespaces

| Namespace | Vertical / Capability | Primary Methods |
| :--- | :--- | :--- |
| `client.orbitsat` | Space, Orbital Mechanics & SatCom | `powered_descent`, `oisl_routing`, `rf_satcom_beam`, `constellation_tasking`, `conjunction_avoidance`, `rendezvous_rpo`, `station_keeping`, `launch_rideshare`, `walker_constellation`, `orbital_transfer` |
| `client.aerolink` | Aviation, Defense & eVTOL UTM | `tanker_refueling`, `fleet_readiness`, `airlift_mission`, `tail_mro_recovery`, `atfm_ground_delay`, `contrail_trajectory`, `crew_pairing`, `utm_evtol_corridor`, `allocate_network` |
| `client.grid` · `client.process` | Power Grids & Process Refining | `grid.acopf`, `process.blending` |
| `client.food` · `client.supply_chain` | Cold-Chain, Q-Commerce & MEIO | `food.coldchain`, `food.recipe_blend`, `food.route`, `food.schedule`, `food.network`, `supply_chain.inventory` |
| `client.routing` · `client.packing` | Fleet / EV Routing & 3D Yield | `routing.last_mile`, `routing.vrptw`, `routing.pdptw`, `routing.ev`, `packing.container_3d`, `packing.cutting_stock` |
| `client.scheduling` · `client.manufacturing` | Healthcare, Crew, Transit & FJSP | `scheduling.surgical_or`, `scheduling.workforce`, `scheduling.transit`, `manufacturing.job_shop` |
| `client.pricing` · `client.compute` · `client.networks` | Retail, MMM, GPU & 5G Slicing | `pricing.markdown`, `pricing.media_mix`, `compute.gpu_packing`, `networks.allocate` |
| `client.portfolio` · `client.valuation` · `client.options` · `client.factors` · `client.backtest` · `client.institutions` · `client.credit` | Quantitative Finance (`FolioQuant`) | `solve_fast`, `full_model`, `price`, `strategy`, `chain_analytics`, `optimize_book` |
| `client.agents` · `client.industries` · `client.verticals` | AI Agents, MCP & Router | `agents.get_tool_schemas`, `agents.verify_and_repair`, `industries.solve`, `verticals.catalog` |

### Repository Layout

```text
conicfolio/
├── conicfolio/     # Public Apache-2.0 Python SDK, CLI, BYOD data connectors & optional cookbook
├── examples/       # 15 runnable Python scripts across OrbitSat, AeroLink, GridPulse, RefinOpt, FlowNet, SurgFlow & FolioQuant
├── notebooks/      # Interactive Jupyter quickstart notebooks
├── docs/           # ReadTheDocs Material source (API reference, MCP guide, 24-chart real-data gallery, benchmarks)
├── tests/          # Unit & contract test suite (pytest) covering client, vertical namespaces, CLI & cookbook
├── fuzz/           # Atheris payload validation fuzzing harness
├── server.json     # Official MCP Registry manifest (io.github.Anagatam/conicfolio)
├── llms.txt        # Compact machine-readable specification for AI crawlers & coding agents
└── CITATION.cff    # Structured software citation metadata
```

---

## Security, Zero Retention & Supply-Chain Integrity

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request payloads execute in isolated volatile memory and clear immediately upon response—never written to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data; clients pass numerical arrays directly per request.
- **Zero Backend Code in Public SDK:** This Apache-2.0 repository contains strictly the lightweight thin-client Python SDK, CLI, cookbook, and documentation—verified with CodeQL SAST, Atheris fuzzing, SHA-256 hash-pinned CI, SLSA Level 3 cryptographic release provenance, and OpenSSF Scorecard. See [SECURITY.md](SECURITY.md) and [docs/security.md](docs/security.md) for full architecture and responsible disclosure.

---

## AI Agents, Model Context Protocol (`/mcp` · 76 Tools) & Machine Discovery

Connect **Claude Desktop, Cursor, Windsurf, VS Code, Gemini, OpenAI, LangGraph, CrewAI, or Antigravity** directly to all 18 verticals over Streamable HTTP MCP:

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

- **MCP Integration Guide:** [docs/ai/mcp.md](docs/ai/mcp.md)
- **MCP Tools Endpoint (`76` deduplicated tools):** [`https://api.conicfolio.com/mcp/tools`](https://api.conicfolio.com/mcp/tools)
- **Cached Pre-Gzipped OpenAPI 3.1 (`315` paths, `308` strict schemas):** [`https://api.conicfolio.com/openapi.json`](https://api.conicfolio.com/openapi.json)
- **LLM Context Manifests:** [`conicfolio.com/llms.txt`](https://conicfolio.com/llms.txt) · [`conicfolio.com/llms-full.txt`](https://conicfolio.com/llms-full.txt)
- **Google A2A Agent Card & MCP Manifest:** [`/.well-known/agent.json`](https://conicfolio.com/.well-known/agent.json) · [`/.well-known/mcp.json`](https://conicfolio.com/.well-known/mcp.json)

---

## Citation

If you use `conicfolio` (Parama or Krama) in research, benchmarking, or production systems, please cite using [`CITATION.cff`](CITATION.cff) or the BibTeX entry below:

<details>
<summary>Show BibTeX entry</summary>

```bibtex
@software{conicfolio2026,
  author  = {{Anagatam Technologies Private Limited}},
  title   = {conicfolio: Multi-Industry Deterministic Mathematical Optimization and Conformal Forecasting Platform},
  version = {2026.12.1},
  year    = {2026},
  url     = {https://github.com/Anagatam/conicfolio},
  license = {Apache-2.0}
}
```

</details>

---

## Contributing, License & Resources

Contributions to the Python SDK, examples, documentation, and test suite are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Released under the [Apache-2.0 License](LICENSE).

- **Platform & Interactive Sandbox:** [conicfolio.com](https://conicfolio.com)
- **Documentation (Mintlify & ReadTheDocs):** [docs.conicfolio.com](https://docs.conicfolio.com) · [conicfolio.readthedocs.io](https://conicfolio.readthedocs.io)
- **Live Benchmarks:** [conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Free Academic (.edu) Tier:** [conicfolio.com/pricing](https://conicfolio.com/pricing)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

<p align="center">
  <a href="https://www.startupindia.gov.in/content/sih/en/block-chain-recognised-certificate.html?DIPP=DIPP158593">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/startup-india-dpiit-dark.png">
      <img alt="Startup India — DPIIT Recognized Startup" src="https://raw.githubusercontent.com/Anagatam/conicfolio/main/assets/startup-india-dpiit.png" height="26">
    </picture>
  </a><br/>
  <sub><strong>DPIIT Recognized Startup</strong> · Anagatam Technologies Private Limited · Certificate No. <code>DIPP158593</code> · Ministry of Commerce &amp; Industry, Government of India</sub>
</p>

*`conicfolio` is a cloud decision intelligence platform (Krama and Parama) built and operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
