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

## All 18 Production Industries Covered by Parama

Every vertical below ships as a dedicated cloud endpoint with domain-native constraints, direct `Krama` uncertainty handoff, **`Certify-Parama`** optimality proofs, and **`Heal-IIS`** conflict diagnostics:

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
| **Parama** · IEEE 14-Bus AC Dispatch (`GridPulse`) | Energy Grids | 14-bus network, 19 load levels | **0.80 ms** | `0.000%` certified gap · `19/19 PASS` |
| **Parama** · Factor Portfolio Allocation (`FolioQuant`) | Finance | `N=1,000`, box + sector | **0.99 ms** | **32.8×** vs. CVXPY baseline (`32.36 ms`) · KKT `4.66e-15` |
| **Parama** · Exact Cardinality Allocation (`FolioQuant`) | Finance | `N=500, K=25` | **5.68 ms** | **1,711×** vs. open-source reference (`9,712 ms`) · `0.0000%` gap |
| **Parama** · Supply Chain Network Design (`FlowNet`) | Supply Chain | `12×30` network | **17.91 ms** | `0.00%` proven optimality gap |
| **Parama** · Last-Mile Fleet Routing (`SwiftRoute`) | Fleet Logistics | 25 stops, 5 vehicles | **32.48 ms** | **40.5% shorter** routes vs. greedy · `Certify-Route` |
| **Krama** · 9-Decile Calibrated Forecast (`Auto`) | Forecasting | `T=120`, `H=24`, 9 deciles | **47.56 ms** | `0` quantile crossings · `Certify-Forecast: PASS` |
| **Parama** · Tail-Risk Allocation (`α=0.95`) | Finance | `N=100, T=500` | **127.96 ms** | `2.51×` vs. CVXPY (`320.85 ms`); `0.24×` vs. SciPy LP (`30.33 ms`) |

---

## FolioQuant v7 · Low-Latency Binary Transport, Diagnostics & Institutional OS

FolioQuant v7 introduces a **3-layer deterministic solver router**, **CFPB v2 binary transport** with tenant-isolated **retained structural workspaces** (`POST /v1/portfolio:solveFast`), **$O(nk+k^2)$ Euler risk attribution & explainability** (`POST /v1/portfolio:diagnostics`), and **5 Safe-Rust Institutional Buy-Side & Wealth OS engines** (Hedge Pod Risk, PE/Credit Exact LP Waterfall, VC Preference Stack, AMC Redemption Slicer, and Multi-Entity Wealth/HUF/Trust Tax-Location).

*Live measured on Apple M4 (`1,000 × 16` Factor QP, 25 paired trials, full auth + SQLite WAL + KKT certification): Legacy JSON `23.70 ms` (`404 KiB`) → CFPB v2 Full Binary **`3.80 ms`** (`6.24×` faster) → Retained Workspace Incremental **`3.40 ms`** (`6.97×` faster, `8.1 KiB`, **`-98.0%` payload**). Warm engine scales to `5,000` assets in **`2.31 ms`**.*

<p align="center">
  <img src="assets/benchmark_speed_comparison.png" alt="FolioQuant v7 verified end-to-end API latency, CFPB v2 payload compression, and 5,000-asset scaling curve" width="100%">
</p>

<p align="center">
  <img src="assets/folioquant_v7_intelligence_and_os.png" alt="FolioQuant v7 Euler risk attribution, PE/Credit exact LP liquidity frontier, and multi-entity wealth tax-location alpha" width="100%">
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

## Resources

- **Platform & Interactive Sandbox:** [conicfolio.com](https://conicfolio.com)
- **Documentation & Cookbooks:** [conicfolio.com/docs](https://conicfolio.com/docs)
- **Live Benchmarks:** [conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Free Academic Tier:** [conicfolio.com/#pricing](https://conicfolio.com/#pricing)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

*`conicfolio` is a cloud decision intelligence platform (Krama and Parama) built and operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
