<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="360">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence Cloud API — Forecasting &amp; Optimization Across 18 Industries</h3>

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

**Predict what comes next with Krama. Lock the optimal move with Parama.**  
*Built by **Anagatam Technologies** — stateless cloud APIs where every answer carries an independent mathematical proof.*

</div>

---

## What is `conicfolio`?

Every high-performing biological brain survives through a continuous closed loop known in neuroscience as **predictive coding**: anticipate what is about to happen under uncertainty, and commit to the best feasible move within physical limits.

Modern teams shatter that loop across disconnected tools. One pipeline outputs a single-number forecast with no uncertainty band. Another feeds those fragile point averages into spreadsheets or brittle rules—and only discovers the mistake after a stockout, thermal grid excursion, missed delivery window, or overtime cascade.

**`conicfolio` restores the complete decision loop inside one stateless HTTPS Cloud API.** It is built around **two core products**—**Krama** (Forecasting & Sequence Intelligence) and **Parama** (Certified Mathematical Optimization)—powering **18+ industry solutions** (including **`FolioQuant`** for institutional buy-side finance, **`GridPulse`** for energy grids, **`FlowNet`/`SwiftRoute`** for supply chain & fleet, and **`SurgFlow`/`ShiftPulse`** for healthcare) so uncertainty and operational constraints move together without loss. Every output passes an independent proof gate and returns sealed with a deterministic `SHA-256` audit digest.

<p align="center">
  <img src="assets/fig1-closed-loop-architecture.png" alt="Legacy fragmented pipelines versus the conicfolio unified closed-loop decision architecture" width="100%">
</p>

---

## The Two Core Products — Demonstrated on Real-World Data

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

### 2. Parama · Mathematical Optimization Across 18 Industries (18 Cloud Engines)

Knowing what might happen is only half the job—real operations must obey hard capacities, time windows, safety bounds, and physics simultaneously. **Parama** turns calibrated forecasts into globally optimal operational plans verified by **`Certify-Parama`**. Whenever real-world rules contradict each other, **`Heal-IIS`** automatically pinpoints the minimal conflicting constraints instead of returning a silent failure.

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

## All 18 Canonical Production Industries Covered by Parama

Every vertical below ships as a dedicated REST endpoint (`313` paths, `308` strict Pydantic v2 `extra="forbid"` schemas, `0` untyped vertical array items), `76` zero-duplicate MCP tools, **`Certify-Parama`** SHA-256 optimality proofs, **`Heal-IIS`** conflict diagnostics, and one-click 2-panel executive PNGs (`output_format="png"` or `include_charts_base64=true`):

| # | Canonical Vertical | Industry Domain | Core Endpoints | Live Scope & Verified Capability |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **[FolioQuant](https://conicfolio.com/folioquant)** | Quantitative Finance, Valuation & Derivatives | `/v1/portfolio:*`, `/v1/valuation:full_model`, `/v1/options:*`, `/v1/factors:*`, `/v1/backtest:*`, `/v1/institutions:*` | `0.126 ms` Factor QP (`315.5×` vs PyPortfolioOpt), CVaR-DRO, Exact MIQP (`1,711×`), 10-tab live-formula Excel valuation (`466–587` formulas, `100%` `<v>` cached), Bates SVJ/Heston/SABR/`2.66 ms` CN-PDE + Dealer GEX OS, 3,480-item Factor Library, CPCV backtesting & 8 institutional verticals *(computation-only)* |
| **02** | **[OrbitSat](https://conicfolio.com/orbitsat)** | Aerospace, Space, Orbital Mechanics & SatCom | `/v1/orbitsat:powered_descent`, `:oisl_routing`, `:rf_satcom_beam`, `:constellation_tasking`, `:conjunction_avoidance`, `:rendezvous_rpo`, `:station_keeping`, `:launch_rideshare`, `:walker_constellation`, `:orbital_transfer`, `/v1/networks/space:allocate` | **10 dedicated space engines:** Mars MSL Acikmese–Ploen LCvx (`1.22 s` live / `195 ms` local, `0.00e+00 m` error), 24-node Walker-Delta N-1 OISL laser routing (`40.1 ms`, `5.06e-10` residual), 16-beam Ka-band anti-jam RF SatCom (`1.33 ms`, `< 1e-8` Shannon parity), AEOS tasking, Foster Pc CAM, CWH docking & orbital transfers |
| **03** | **[AeroLink](https://conicfolio.com/aerolink)** | Aviation, Airlines, Defense Fleet & eVTOL UTM | `/v1/aerolink:tanker_refueling`, `:fleet_readiness`, `:airlift_mission`, `:tail_mro_recovery`, `:atfm_ground_delay`, `:contrail_trajectory`, `:crew_pairing`, `:utm_evtol_corridor`, `/v1/networks/aviation:allocate` | **9 dedicated aviation engines:** KARMA/AROE boom-vs-drogue tanker refueling MILP, RAND METRIC LRU spares readiness, strategic airlift MTOW & CG `% MAC` balance, IROPS tail/MRO recovery, ATFM GDP, 4D contrail eco-routing, FAR 117/DGCA crew pairing, eVTOL UTM corridors & `0.4 ms` hub allocation |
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

Measured live on **Apple Silicon ARM64 CPU** and production **https://api.conicfolio.com** (`2026.12.0`, zero-unsafe Rust core) with independent SciPy HiGHS, NumPy physics, and unscaled KKT verification:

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

## FolioQuant · Low-Latency Binary Transport, Diagnostics & Institutional OS

FolioQuant provides a **3-layer deterministic solver router**, **CFPB v2 binary transport** with tenant-isolated **retained structural workspaces** (`POST /v1/portfolio:solveFast`), **$O(nk+k^2)$ Euler risk attribution & explainability** (`POST /v1/portfolio:diagnostics`), and **8 Safe-Rust Institutional Buy-Side & Wealth OS engines** (Asset Managers, Asset Servicers, Banks & Brokers, Corporate Treasury, Insurers, Pension LDI, Private Markets, and Multi-Entity Wealth/HUF/Trust Tax-Location).

*Live measured on Apple M4 (`1,000 × 16` Factor QP, 25 paired trials, full auth + SQLite WAL + KKT certification): Legacy JSON `23.70 ms` (`404 KiB`) → CFPB v2 Full Binary **`3.80 ms`** (`6.24×` faster) → Retained Workspace Incremental **`3.40 ms`** (`6.97×` faster, `8.1 KiB`, **`-98.0%` payload**). Warm engine scales to `5,000` assets in **`2.31 ms`**.*

<p align="center">
  <img src="assets/benchmark_speed_comparison.png" alt="FolioQuant verified end-to-end API latency, CFPB v2 payload compression, and 5,000-asset scaling curve" width="100%">
</p>

<p align="center">
  <img src="assets/folioquant_v7_intelligence_and_os.png" alt="FolioQuant Euler risk attribution, PE/Credit exact LP liquidity frontier, and multi-entity wealth tax-location alpha" width="100%">
</p>

```python
# Retain structural factor model once, then stream low-latency forecast updates
initial = client.portfolio.solve_fast(
    expected_returns=mu_open,
    factor_loadings=B,
    factor_covariance=F,
    specific_variances=D,
    current_weights=w0,
    max_turnover=0.10,
    retain_workspace=True,
)
rebal = client.portfolio.solve_fast(
    workspace_id=initial["workspace_id"],
    expected_returns=mu_intraday,
)
client.portfolio.release_workspace(initial["workspace_id"])
```

See the complete runnable script in [`examples/folioquant_v7_solve_fast_and_workspaces.py`](examples/folioquant_v7_solve_fast_and_workspaces.py).

### Corporate & Asset Valuation Suite (13 Certified Models via `client.valuation`)

Compute bottom-up WACC (Hamada beta, synthetic rating, country risk premium, R&D & lease capitalization), multi-stage **FCFF / FCFE / DDM / Bank Excess Return / LBO APV / Conglomerate SOTP**, **Real Options** with exact Greeks, **Fundamental & Peer-Regression Multiples**, **Safe-Rust Correlated Monte Carlo DCF** (`100,000` paths in `9.17 ms`), **Reverse DCF Market-Implied Growth** (`< 1e-12` error in `9 µs`), **Corporate Lifecycle Consistency Auditor**, and **Forward-Looking Implied ERP** — all independently certified with accounting reconciliation proofs:

<p align="center">
  <img src="assets/folioquant_valuation_suite.png" alt="FolioQuant Corporate & Asset Valuation Suite: Correlated Monte Carlo DCF, WACC vs Terminal Growth Sensitivity Grid, and Distressed Equity Real Option" width="100%">
</p>

See [`examples/corporate_valuation_cookbook.py`](examples/corporate_valuation_cookbook.py) for end-to-end usage across REST, Python SDK, and MCP.

### Institutional Options OS & Dealer Microstructure Suite (`client.options`)

19 certified derivatives pricing engines (`/v1/options:price`, `/v1/options:compare_models`, `/v1/options:implied_vol_surface`, `/v1/options:dashboard`) plus institutional multi-leg Strategy Builder with **Fat-Tailed Bates SVJ CVaR95 & SPAN stress** (`client.options.show_strategy_charts`), **Option Chain & Dealer Net GEX / Zero-Gamma Flip / Max Pain / Parity Arbitrage Scanner** (`client.options.show_chain_charts`), **Multi-Archetype Strategy Optimizer** (`client.options.optimize_strategy`), and **Convex QP Delta-Gamma-Vega Hedger** (`client.options.hedge_adjust`):

<p align="center">
  <img src="assets/folioquant_options_strategy.png" alt="conicfolio Options Strategy OS 6-panel dashboard" width="100%">
</p>

<p align="center">
  <img src="assets/folioquant_options_chain_gex.png" alt="conicfolio Option Chain and Dealer GEX Microstructure OS 6-panel dashboard" width="100%">
</p>

### Complete 8-Vertical Institutional OS (`client.institutions`)

Certified quantitative optimization & risk engines covering all 8 institutional verticals: **Asset Managers** (`asset_manager_os`), **Asset Servicers** (`asset_servicer_os`), **Banks & Brokers** (`bank_broker_os`), **Corporates** (`corporate_treasury_os`), **Insurers** (`insurer_alm_os`), **Pension Funds** (`pension_ldi_os`), **Private Markets** (`private_markets_os`), and **Wealth Managers** (`wealth_manager_os`) — each with strict Pydantic v2 schemas, SHA-256 receipts, MCP tools, and one-click PNG dashboards (`client.institutions.show_charts(...)`):

<p align="center">
  <img src="assets/folioquant_institutions_suite.png" alt="conicfolio 8-Vertical Institutional OS 6-panel dashboard" width="100%">
</p>

### Universal AI-Agent Verification Firewall & Valuation-to-Portfolio Pipeline (`client.agents`)

Plug `conicfolio` into **OpenAI, Anthropic Claude, Google Gemini, LangGraph, CrewAI, AutoGen, or MCP** as the deterministic mathematical proof layer that no probabilistic LLM can replace:

- **`client.agents.get_tool_schemas(provider="openai" | "anthropic" | "gemini" | "mcp")`**: Native function-calling tool schemas for all 8 institutional engines (`GET /v1/agents/tools`).
- **`client.agents.verify_and_repair(...)`**: Safe-Rust AI-Agent Hallucination Firewall (`0.038 ms` audit at `1,000 × 16`) that catches budget, position-cap, sector, hard-turnover, and `NaN` breaches, quantifies utility loss in bps/yr, and returns the KKT-certified repaired portfolio (`POST /v1/portfolio:verify_and_repair`).
- **`client.agents.valuation_to_portfolio(...)`**: Closed-loop certified FCFF DCF + Rust Monte Carlo DCF → uncertainty-shrunk annualized alpha → KKT-certified portfolio sealed with a chained **Merkle SHA-256 proof** (`POST /v1/portfolio:valuation_to_portfolio`).

<p align="center">
  <img src="assets/folioquant_agent_firewall.png" alt="FolioQuant Safe-Rust Monte Carlo DCF scaling, AI-Agent Hallucination Firewall catches and KKT repairs, and Merkle Valuation-to-Portfolio Pipeline" width="100%">
</p>

See [`examples/agent_firewall_and_valuation_pipeline.py`](examples/agent_firewall_and_valuation_pipeline.py) for the runnable agent integration cookbook.

### Global Quant Factor Library & Alpha Factory (12 Groups · 3,480 Addressable Items via `client.factors`)

Generate **3,480 addressable global equity factor items** across **12 institutional groups** (72 base factors × multi-horizon families × 8 cross-sectional representations: Global Z-score, Barra Cap-Weighted Exposure, Sector-Neutral, **Joint Country + Sector WLS Neutral**, Percentile Rank, Decile, Quintile, and Acklam Rank-Gauss) plus **unlimited custom AST DSL formulas** — computed on demand in safe Rust with zero multi-terabyte static disk bloat:

- **`client.factors.scores(...)`**: All 8 global representations in **`36.0 ms`** at `N = 1,000 × 252d`, strict Point-in-Time `filing_delay_days`, and **Symmetric Löwdin Orthogonalization** (`0.52 ms`, `max_corr = 2.2e-15`).
- **`client.factors.risk_model(...)`**: Barra-style $\sqrt{\text{mcap}}$ WLS + EWMA + Newey–West HAC + Menchero–Orr–Wang Eigenfactor Adjustment + Hybrid Residual PCA producing strictly PD $(B, F, D)$ in **`37.0 ms`**.
- **`client.factors.screen(...)` & `.alpha(...)`**: Multi-horizon IC/Rank-IC decay, Newey–West HAC $t$-stats, **Benjamini–Hochberg FDR + Deflated Sharpe Ratio (DSR)** overfitting firewall, turnover cost drag, and Grinold–Kahn expected returns.
- **`client.factors.monitor(...)`, `.index(...)` & `.pipeline(...)`**: Live Factor Crowding Index (`0–100`), KKT-certified Smart-Beta indices, and closed-loop **Merkle SHA-256 Factor-to-Portfolio** optimization.

<p align="center">
  <img src="assets/folioquant_factor_library.png" alt="FolioQuant Global Quant Factor Library: Safe-Rust scaling, multi-horizon IC decay with Newey-West t-stats and DSR, and factor crowding radar" width="100%">
</p>

See [`examples/global_factor_library_cookbook.py`](examples/global_factor_library_cookbook.py) for the complete runnable script.

### Institutional Event-Driven Backtest OS, 5-Stage KKT Framework & CPCV Overfitting Proof (`client.backtest`)

A compiled safe-Rust (`#![deny(unsafe_code)]`) event-driven backtest & research verification suite built for Hedge Funds, AMCs, Prop Desks, and Family Offices — combining modular 5-stage Algorithm Framework workflows with institutional math guarantees:

- **`client.backtest.run(...)`**: Strict zero-look-ahead OHLCV simulator with corporate actions (splits, dividends with WHT, delistings), T+N cash settlement, cash vs. Reg-T/Portfolio margin auto-deleveraging, ADV/POV partial fills with residual carryover, gap-through stops, 5-component friction (half-spread, Almgren–Chriss 3/2 nonlinear impact, broker commission + min ticket, exchange/STT tax, daily short borrow & margin interest), FIFO STCG/LTCG tax lots, MFE/MAE round-trip trade builder, and 2,000-path Politis–Romano stationary block-bootstrap 95% CIs.
- **`client.backtest.framework(...)`**: Modular 5-stage `Universe → Alpha/Factor Library → KKT Convex Portfolio Construction → Vol-Targeting & Drawdown Risk → Safe-Rust Execution` sealed with a chained Merkle SHA-256 proof.
- **`client.backtest.cpcv(...)`, `.capacity(...)` & `.stress(...)`**: Purged & embargoed Combinatorial Cross-Validation (CPCV) computing Probability of Backtest Overfitting (PBO) and Deflated Sharpe Ratio (DSR), exact AUM capacity decay sweeps ($1M → $1B+), and 5-regime institutional stress survival scorecards.

<p align="center">
  <img src="assets/folioquant_backtest_engine.png" alt="FolioQuant Institutional Backtest OS: 5-Stage KKT Framework, CPCV Overfitting Proof, and Strategy Capacity Decay" width="100%">
</p>

See [`examples/institutional_backtest_cookbook.py`](examples/institutional_backtest_cookbook.py) for the complete runnable script.

### Institutional Derivatives, Advanced Option Valuation & 6-Panel Chart Dashboard (`client.options`)

Cleanly separated from corporate DCF, `client.options` provides 19 deterministic & stochastic-process option valuation engines plus a default one-line 6-panel chart dashboard:

- **`client.options.price(...)`**: Black–Scholes–Merton (1st/2nd/3rd-order Greeks: Vanna, Volga, Charm, Speed, Zomma, Color), Bachelier Normal (negative rates/spreads), Black-76, Garman–Kohlhagen FX, CRR/Trinomial lattices, Crank–Nicolson + Rannacher PDE (PSOR American), Heston Stochastic Vol & Bates SVJ (cancellation-free COS Fourier), Merton Jump-Diffusion, Variance Gamma Lévy, SABR, Dupire Local Vol PDE, Longstaff–Schwartz LSM, Reiner–Rubinstein Barriers (In–Out Parity), Arithmetic Asian (Kemna–Vorst Control Variate), Lookbacks, Digitals, and Multi-Asset Basket/Rainbow/Autocallable Notes.
- **`client.options.implied_vol_surface(...)` & `.compare_models(...)`**: Machine-precision `1e-13` IV inversion, SABR & Gatheral SVI calibration, Durrleman butterfly & calendar no-arbitrage audits, Dupire local volatility grids, and 8-model cross-valuation triangulation.
- **`client.options.show_charts(...)` / `.dashboard(...)`**: Default one-call function returning all 6 institutional charts (Payoff/P&L, Higher-Order Greeks, 8-Model Spread, SABR/SVI/Dupire Smile, 7×7 Spot × Vol P&L Heatmap, and Breeden–Litzenberger Fat-Tail Terminal Density).

<p align="center">
  <img src="assets/folioquant_options_suite.png" alt="conicfolio Derivatives OS: 6-Panel Option Analytics Dashboard (Payoff/P&L, Higher-Order Greeks, 8-Model Cross-Valuation, SABR/SVI/Dupire Smile, Spot x Vol Heatmap, and Breeden-Litzenberger Terminal Density)" width="100%">
</p>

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

Or call **Krama** and **Parama** directly over HTTPS (`https://api.conicfolio.com`)—or connect AI agents via the native **Model Context Protocol** endpoint at `https://api.conicfolio.com/mcp`:

```bash
# Krama — 9-decile calibrated forecast
curl -sS https://api.conicfolio.com/v1/krama/forecast \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series":[412,438,465,492,510,498,471,445,421,408,430,459],"horizon":6,"mode":"deep"}'
```

---

## Security, Zero Retention & Supply-Chain Integrity

- **Stateless Cloud API (Zero Data Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request payloads execute in isolated volatile memory and clear immediately upon response—never written to disk, never logged, and never used to train models.
- **Bring Your Own Data (BYOD):** Hosted endpoints never scrape or redistribute licensed third-party data; clients pass numerical arrays directly per request.
- **Zero Backend Code in Public SDK:** This Apache-2.0 repository contains strictly the lightweight thin-client Python SDK, CLI, and documentation—verified with CodeQL SAST, Atheris fuzzing, SHA-256 hash-pinned CI, SLSA Level 3 cryptographic release provenance, and OpenSSF Scorecard (`8.0/10`). See [SECURITY.md](SECURITY.md) for responsible disclosure.

---

## AI Agents, Model Context Protocol (`/mcp` · 76 Tools) & Machine Discovery

Connect **Claude Desktop, Cursor, Windsurf, Gemini, OpenAI, LangGraph, CrewAI, or Antigravity** directly to all 18 verticals over Streamable HTTP MCP:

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

- **MCP Tools Endpoint (`76` deduplicated tools):** [`https://api.conicfolio.com/mcp/tools`](https://api.conicfolio.com/mcp/tools)
- **Cached Pre-Gzipped OpenAPI 3.1 (`313` paths, `308` strict schemas):** [`https://api.conicfolio.com/openapi.json`](https://api.conicfolio.com/openapi.json)
- **LLM Context Manifests:** [`conicfolio.com/llms.txt`](https://conicfolio.com/llms.txt) · [`conicfolio.com/llms-full.txt`](https://conicfolio.com/llms-full.txt)
- **Google A2A Agent Card & MCP Manifest:** [`/.well-known/agent.json`](https://conicfolio.com/.well-known/agent.json) · [`/.well-known/mcp.json`](https://conicfolio.com/.well-known/mcp.json)

---

## Resources

- **Platform & Interactive Sandbox:** [conicfolio.com](https://conicfolio.com)
- **Documentation (Mintlify & ReadTheDocs):** [docs.conicfolio.com](https://docs.conicfolio.com) · [conicfolio.readthedocs.io](https://conicfolio.readthedocs.io)
- **Live Benchmarks:** [conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Free Academic (.edu) Tier:** [conicfolio.com/pricing](https://conicfolio.com/pricing)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

*`conicfolio` is a cloud decision intelligence platform (Krama and Parama) built and operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
