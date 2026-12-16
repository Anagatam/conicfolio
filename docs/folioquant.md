<p align="left">
  <img src="../assets/folioquant-wordmark.png" alt="folioquant — Quantitative Finance Engine by conicfolio" width="230" />
</p>

# folioquant — Quantitative Finance Optimization Model inside `conicfolio`

**`conicfolio` is mathematical optimization software covering 18 industries, where each industry has its own specialized models—`folioquant` is the specialized model suite for quantitative finance (`POST /v1/portfolio*`).** Every solve runs through the unified `https://api.conicfolio.com` gateway, `X-API-Key` quotas, `Certify-KKT` verification, `Heal-IIS` diagnostics, and `pip install conicfolio` SDK.

---

## Independent Verification & Reproducible Benchmarks

Rather than asking quant teams to trust unverified marketing claims, every `folioquant` solve emits independently checkable numerical receipts and dual certificates. Measured live on **Apple Silicon ARM64 CPU** against permissively licensed open-source libraries on identical mathematical inputs:

| Workload | Scale | `folioquant` | Baseline Solver | Baseline Time | Speedup | Independent Verification |
|---|---|---|---|---|---|---|
| **Factor Mean-Variance QP** | `N=200` (box) | **0.126 ms** | PyPortfolioOpt | 39.68 ms | **315.5×** | rel diff `2.83e-15` · KKT `1.37e-14` |
| **Factor Mean-Variance QP** | `N=1,000` (box+sector) | **0.985 ms** | CVXPY (`CLARABEL`) | 32.36 ms | **32.8×** | rel diff `4.12e-12` · KKT `4.66e-15` |
| **Factor Mean-Variance QP** | `N=1,000` (box+sector) | **0.985 ms** | CVXPY (`OSQP`) | 139.28 ms | **141.4×** | rel diff `9.44e-16` · KKT `4.66e-15` |
| **Charnes-Cooper Max-Sharpe** | `N=100` (`rf=0.02`) | **1.57 ms** | PyPortfolioOpt / CVXPY | 7.69 / 7.96 ms | **4.9× / 5.1×** | SR `9.188296` · KKT `1.50e-09` |
| **Exact Cardinality MIQP** | `N=200, K=15` | **3.25 ms** | `highspy` OA baseline | 3,662.1 ms | **1,125×** | `0.0000%` gap · dual-tree `mass=1.0` |
| **Exact Cardinality MIQP** | `N=500, K=25` | **5.68 ms** | `highspy` OA baseline | 9,712.2 ms | **1,711×** | `0.0000%` gap · dual-tree `mass=1.0` |
| **Active-Tail CVaR** (`alpha=0.95`) | `N=100, T=500` | **9.03 ms** | SciPy (`HiGHS LP`) | 29.71 ms | **3.3×** | rel diff `6.53e-13` · **27.2×** CVXPY |
| **Moment-Ambiguity DRO** | `N=60` | **10.45 ms** | CVXPY (`CLARABEL PSD`) | 10,815.49 ms | **1,035.4×** | diff `2.25e-06` vs literal PSD SDP |
| **50-Pt Parametric Frontier** | `N=100` | **0.64 ms** | 50× PyPortfolioOpt | 487.23 ms | **761.0×** | KKT VJP verified `<= 1e-5` |
| **General Risk Budgeting** | `N=100` | **0.26 ms** | Riskfolio / SciPy SLSQP | 68.70 / 64.74 ms | **57.1× / 53.8×** | `max_err = 2.57e-16` |
| **10,000-Account Rebalance** | `10k accts × N=100` | **241.2 ms** | Independent multi-account | — | **44,267 accts/s** | `85.5%` crossing balance verified |

---

## Public API Surface (`conicfolio` SDK & REST)

All `folioquant` workflows use the unified `conicfolio` Python package (`pip install conicfolio`) and standard `X-API-Key` header:

- **`POST /v1/portfolio:xray` & `:xray:pdf`** (`client.portfolio_xray(...)`, `client.portfolio_xray_pdf(...)`): Multi-asset `O(N*K)` factor & covariance diagnostics up to `N = 10,000`, zero-look-ahead historical simulation, and 5-page vector PDF dossiers.
- **`POST /v1/portfolio:caio`** (`client.portfolio_caio(...)`): Two-stage causal regime uncertainty & robust conic portfolio core anchored to current holdings and statutory turnover friction.
- **`POST /v1/portfolio:decision_system` & `:digital_twin:simulate`** (`client.portfolio_decision_system(...)`, `client.portfolio_digital_twin_simulate(...)`): End-to-end mathematical decision pipeline with manifest SHA-256 provenance and deterministic shock stress testing.
- **`POST /v1/portfolio:exact_miqp` & `:exact_misocp`**: Proof-carrying cardinality, semi-continuous buy-in, and integer lot-constrained optimization.
- **`POST /v1/portfolio:cvar:optimize`, `:regime_dro:optimize`, `:risk_parity:optimize`, `:crb:cross`, `:tax_harvest:optimize`, `:execution:optimize`, `:rebalance:multi_period`, `:frontier:homotopy`**: Complete institutional desk APIs.

---

## Compliance & Regulatory Design (BYOD & Computation-Only)

- **Strict BYOD Provenance (`caller_supplied_byod`):** Hosted APIs never scrape or redistribute third-party market feeds. Callers pass their own OHLCV, return, covariance, or factor matrices in volatile memory.
- **SEBI / SEC Computation-Only Output:** Responses contain strictly numeric mathematical solution vectors (`input_weight`, `solved_weight`, `weight_difference`), dual sensitivities, and verification receipts—zero buy/sell/hold directives or investment advice.
- **Permissive Open-Source Stack:** Zero GPL/LGPL/AGPL dependencies (MIT / Apache-2.0 / BSD only).

---

## Quick BYOD Cookbook (`pip install conicfolio`)

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    # Check unified portfolio architecture spec
    arch = client.portfolio_architecture()

    # Run computation-only Portfolio X-Ray on caller-supplied return matrix
    xray = client.portfolio_xray({
        "total_value": 25_000_000.0,
        "base_currency": "USD",
        "reference_weights": [0.25, 0.25, 0.25, 0.25],
        "returns_matrix": returns_matrix_2d,
    })
    print(xray["meta"]["input_provenance"], xray["comparative_metrics"])

    # Run deterministic Digital Twin correlation-breakdown shock simulation
    shock = client.portfolio_digital_twin_simulate({
        "universe": ["EQ_US", "EQ_DEV", "UST_10Y", "GOLD"],
        "weights": [0.40, 0.20, 0.30, 0.10],
        "b_mat": [[0.8, 0.1], [0.75, 0.15], [-0.25, 0.6], [0.1, 0.5]],
        "f_mat": [[0.03, 0.004], [0.004, 0.02]],
        "d_diag": [0.008, 0.01, 0.004, 0.012],
        "shock_type": "correlation_breakdown",
        "intensity": 1.5,
    })
    print(shock)
```

Explore full interactive examples and benchmarks at [https://conicfolio.com/folioquant](https://conicfolio.com/folioquant).
