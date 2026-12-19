<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/conicfolio-wordmark-dark.png">
    <img alt="conicfolio" src="assets/conicfolio-wordmark.png" width="380">
  </picture>
</p>

<h3 align="center">Certified Decision Intelligence in Pure Safe Rust — 44 Cloud APIs Across Forecasting, Econometrics &amp; Optimization</h3>

<div align="center">

[![PyPI version](https://img.shields.io/pypi/v/conicfolio.svg?logo=pypi&logoColor=white&color=0284C7&label=pypi)](https://pypi.org/project/conicfolio/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/conicfolio.svg?logo=pypi&logoColor=white&color=059669&label=downloads)](https://pypi.org/project/conicfolio/)
[![Python Versions](https://img.shields.io/pypi/pyversions/conicfolio.svg?logo=python&logoColor=white&color=2563EB&label=python)](https://pypi.org/project/conicfolio/)
[![License](https://img.shields.io/badge/license-Apache--2.0-DC2626.svg?logo=apache&logoColor=white)](LICENSE)
[![Zero GPL/AGPL](https://img.shields.io/badge/license_purity-Zero%20GPL%2FAGPL-0F766E.svg)](https://conicfolio.com/docs)
[![CI Status](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white&color=16A34A)](https://github.com/Anagatam/conicfolio/actions)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Anagatam/conicfolio/codeql.yml?branch=main&label=CodeQL&logo=github&logoColor=white&color=0EA5E9)](https://github.com/Anagatam/conicfolio/security/code-scanning)
[![Codecov](https://codecov.io/gh/Anagatam/conicfolio/graph/badge.svg)](https://codecov.io/gh/Anagatam/conicfolio)
[![Code Style](https://img.shields.io/badge/lint-ruff-475569.svg)](https://docs.astral.sh/ruff/)
[![Type Checking](https://img.shields.io/badge/typing-mypy-7C3AED.svg)](http://mypy-lang.org/)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Anagatam/conicfolio/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Anagatam/conicfolio)

**Human working memory saturates past a handful of competing variables. `conicfolio` replaces fragmented tools with one calm, proof-carrying loop: predict with Krama, prove with Sankhya, and lock the optimal move with Parama.**

</div>

---

## Why Three Pillars — Not Just an Optimizer

Optimization without calibrated uncertainty optimizes noise. Forecasting without causal inference mistakes correlation for leverage. Statistics without constrained optimization stops one step short of action.

`conicfolio` unifies all three cognitive stages into **44 live cloud engines** operated by **Anagatam Technologies Private Limited**, compiled in safe Rust (`#![deny(unsafe_code)]`, zero `unsafe` blocks, zero GPL/LGPL/AGPL dependencies) so every prediction, inference, and decision carries a deterministic SHA-256 verification receipt.

| Cognitive Stage | Pillar | Live Engines | What It Computes | Proof Gate |
|---|---|---:|---|---|
| **1. Predict** what comes next | **Krama** | 10 | Temporal & tabular forecasting, Test-Time Compute (`deep` mode), Rust Histogram GBDT + Kernel Ridge, 9-decile non-crossing PAVA conformal cones (`q10`–`q90`), global cross-series panel pooling, intermittent Croston-SBA/TSB | `Certify-Forecast` (monotonicity + empirical coverage) |
| **2. Prove** what is true | **Sankhya** | 16 | Exact linear & GLM, two-way fixed effects, Arellano–Bond dynamic panel with Windmeijer SE, causal inference (IV/2SLS, DiD, RD, DML), VAR/GARCH/EVT tail risk, survival analysis, Bayesian NUTS/HMC | `Certify-Stat` (identifiability, residuals & convergence) |
| **3. Decide** the optimal move | **Parama** | 18 | Conic QP/SOCP, Exact Cardinality MIQP, DistFlow SOCP AC-OPF + AC polish, Bilinear Pooling (McCormick SBB + polish), Stabilized Column Generation, Multi-Cut Benders + HiGHS auto-crossover, Multi-Stage SDDP, Dinic Max-Flow, HGS/EV-RCSP routing, CP-SAT scheduling | `Certify-Parama` / `Certify-KKT` + `Heal-IIS` conflict repair |

---

## Inside the 44 Cloud Engines

- **Krama (10 Forecasting & Predictive Engines):** Univariate and multivariate time series, exogenous tabular regression/classification, conformal prediction cones (`q10`–`q90`) with isotonic non-crossing guarantees, intermittent demand (Croston-SBA, TSB), hierarchical reconciliation, structural break detection, global panel cross-learning, and adaptive Test-Time Compute (`mode="deep"`).
- **Sankhya (16 Econometric & Statistical Engines):** OLS/WLS/GLS with HC3/Newey–West/clustered SEs, Logistic/Poisson/Negative Binomial GLMs, panel fixed/random effects & dynamic GMM, causal inference (2SLS, Difference-in-Differences, Regression Discontinuity, Double ML), multivariate VAR/VECM, GARCH/EGARCH volatility, Extreme Value Theory (POT/GPD), Kaplan–Meier & Cox survival, and compiled-Rust Bayesian NUTS.
- **Parama (18 Industry Optimization Verticals):**
  - *Capital & Markets (`folioquant`):* Factor Mean-Variance QP, Exact Cardinality MIQP/MISOCP with dual-tree completeness certificates, Charnes–Cooper Max-Sharpe, CVaR/CDaR, Gelbrich–Wasserstein DRO, Risk Parity, Fractional Kelly, and Multi-Pod Central Risk Book. *(Strictly computation-only; zero investment advice.)*
  - *Physical Operations & Networks:* Power grid AC-OPF & BESS SDDP (`GridPulse`), last-mile HGS & nonlinear EV routing (`SwiftRoute`), multi-echelon supply chain & facility location (`FlowNet`), cutting stock & 3D packing (`PackCube`), bilinear refining/chemical pooling & open-pit mine closure (`ChemBlend` / `RefinOpt`), workforce rostering (`ShiftPulse`), job-shop RCPSP (`JobForge`), surgical OR scheduling (`SurgFlow`), dynamic MNL pricing (`PriceCurve`), cold-chain decay, aviation, telecom N-1 flow, transit, and cloud compute scheduling.

---

## Verified Benchmarks (`conicfolio_native v6.2`)

Measured live on **Apple Silicon ARM64 CPU** (`0` `unsafe` Rust, `0` GPL dependencies, verified against independent reference libraries — reporting both speedups and honest baselines):

| Pillar · Workload | Problem Scale | `conicfolio` (Rust) | Reference Baseline | Baseline Time | Speedup | Independent Verification |
|---|---|---|---|---|---|---|
| **Parama** · Factor Mean-Variance QP | `N=200`, box | **0.126 ms** | PyPortfolioOpt | 39.68 ms | **315.5×** | rel diff `2.83e-15` · KKT `1.37e-14` |
| **Parama** · Factor Mean-Variance QP | `N=1,000`, box+sector | **0.985 ms** | CVXPY (Clarabel) | 32.36 ms | **32.8×** | rel diff `4.12e-12` · KKT `4.66e-15` |
| **Parama** · Exact Cardinality MIQP | `N=500, K=25` | **5.68 ms** | `highspy` OA baseline | 9,712.2 ms | **1,711×** | `0.0000%` gap · dual-tree proof `<= 1e-10` |
| **Parama** · GridPulse DistFlow AC-OPF | 14-bus IEEE radial | **8.4 ms** | SOCP LB + AC polish | — | exact AC | certified gap `< 0.5%` · primal viol `< 1e-7` |
| **Parama** · FlowNet Capacitated Facility | `20×50` dense CFL | **58.9 ms** | HiGHS auto-crossover | 81.0 ms | **1.38×** | `0.00%` proven optimality gap |
| **Parama** · SwiftRoute VRPTW (HGS) | 25-stop TW | **< 25 ms** | Greedy insertion | — | **40.5% shorter** | `285.37` vs `479.57` distance · `Certify-Route` |
| **Parama** · Tail-Risk CVaR (`α=0.95`) | `N=100, T=500` | **127.96 ms** | SciPy (HiGHS LP) | 30.33 ms | **0.24×** | transparently reported pure-LP baseline |
| **Sankhya** · Two-Way FE & Windmeijer GMM | `N=500, T=10` | **< 5 ms** | Pure Python reference | — | exact parity | `Certify-Stat` SE parity `< 1e-10` |
| **Krama** · Conformal 9-Decile + Rust GBDT | `T=250`, `H=24` | **< 15 ms** | Split conformal + PAVA | — | monotonic | `0` quantile crossings · `Certify-Forecast` |

---

## Quickstart

Install the lightweight, zero-IP Python SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

Optional research & CVXPY/Clarabel cookbook extras:

```bash
pip install "conicfolio[cookbook]"
```

Mint a free API key at [https://conicfolio.com](https://conicfolio.com) and run across all three pillars:

```python
import numpy as np
from conicfolio import ConicfolioClient

client = ConicfolioClient(api_key="cf_live_your_api_key")

# 1. Parama — Portfolio optimization (FolioQuant)
returns = np.array([
    [0.010, 0.020, -0.005],
    [0.015, -0.010, 0.012],
    [0.020, 0.015, 0.008],
    [-0.004, 0.011, 0.009],
])
alloc = client.portfolio.solve(model="erc", returns_matrix=returns)
print("Certified weights:", alloc["weights"])

# 2. Parama — Cross-industry optimization (18 verticals)
route = client.industries.solve(
    problem_type="routing",
    depot=[0.0, 0.0],
    stops=[{"id": "S1", "x": 1.2, "y": 2.1, "demand": 2}],
    num_vehicles=1,
)
print("Route plan:", route)
```

Or call **Krama**, **Sankhya**, and **Parama** directly over HTTPS (`https://api.conicfolio.com`) or connect any AI agent via our native **Model Context Protocol (`/mcp`)** endpoint at `https://api.conicfolio.com/mcp`:

```bash
# Krama — 9-decile conformal forecast with Test-Time Compute
curl -sS https://api.conicfolio.com/v1/krama/forecast \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series":[102,108,115,119,124,131,128,137,144,151],"horizon":6,"mode":"deep"}'

# Sankhya — Econometric inference with Certify-Stat receipt
curl -sS https://api.conicfolio.com/v1/sankhya/ols \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"y":[1.2,2.1,2.9,4.2,5.0],"X":[[1,1],[1,2],[1,3],[1,4],[1,5]],"cov_type":"HC3"}'
```

---

## Security, Privacy & Cloud-Only Architecture

- **100% Stateless Cloud API (Zero Retention):** `conicfolio` operates exclusively as a stateless HTTPS Cloud API. Request arrays are processed in isolated OS worker memory and wiped immediately on response—never stored on disk, never logged, and never used for training. We do not distribute offline binaries or on-premise appliances.
- **Strict BYOD & BYO-Key:** `conicfolio` never scrapes or redistributes licensed market data. Supply your own matrices or time series directly in each request.
- **Independent Verification on Every Pillar:** Every response is sealed by an independent verification gate (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama` / `Certify-KKT`) with a deterministic SHA-256 receipt; infeasible optimization models automatically return minimal `Heal-IIS` conflict diagnostics.
- **Supply-Chain Hardening:** Full Apache-2.0 licensing, SHA-pinned CI workflows with least-privilege `GITHUB_TOKEN` permissions, CodeQL static analysis, Atheris fuzzing, Dependabot security updates, and OpenSSF Scorecard publishing. See [SECURITY.md](SECURITY.md) for disclosure policy (`support@conicfolio.com`).

---

## Links & Contact

- **Platform & Interactive Sandbox:** [https://conicfolio.com](https://conicfolio.com)
- **API Documentation & Cookbooks:** [https://conicfolio.com/docs](https://conicfolio.com/docs)
- **Live Benchmarks:** [https://conicfolio.com/benchmarks](https://conicfolio.com/benchmarks)
- **Pricing & Free Academic Tier:** [https://conicfolio.com/#pricing](https://conicfolio.com/#pricing)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Security & Technical Support:** [support@conicfolio.com](mailto:support@conicfolio.com)

---

*`conicfolio` is a deterministic decision intelligence Cloud API platform (Krama, Sankhya, and Parama) operated by Anagatam Technologies Private Limited. It is strictly a computational software service: it does not redistribute licensed market data and does not provide investment, financial, legal, or trading advice.*
