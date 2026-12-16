# Inside `folioquant`: The Quantitative Finance Model of `conicfolio`

**`conicfolio` is mathematical optimization software covering 18 industries, where each industry has its own specialized model suite—`folioquant` powers quantitative finance (`POST /v1/portfolio*`).** Institutional portfolio optimization, risk decomposition, tail-risk control, exact cardinality, and execution mathematics run through your unified `conicfolio` `X-API-Key` and `pip install conicfolio` SDK.

---

## Why Legacy Quantitative Toolkits Break Under Institutional Scale

1. **Pure-Python Canonicalization Bottlenecks:** Modeling libraries in Python often spend 20 ms–300 ms rebuilding constraint graphs on every tick before a solver even begins—making interactive risk simulation, multi-account rebalancing, and frontier sweeps sluggish.
2. **Brittle Single-Period Covariance Assumptions:** Naive mean-variance amplifies estimation noise during market stress, correlation breakdowns, and regime shifts.
3. **Unverified Optimization Outputs:** Standard libraries rarely perform independent post-solve checks on unscaled problem inputs or emit tamper-evident audit receipts.

---

## Core Capabilities of `folioquant`

All `folioquant` workflows execute deterministically over HTTPS using your standard `conicfolio` API key:

### 1. Multi-Asset Portfolio X-Ray up to `N = 10,000`
Using `POST /v1/portfolio:xray` and `POST /v1/portfolio:xray:pdf` (`client.portfolio_xray(...)`, `client.portfolio_xray_pdf(...)`), portfolio managers submit their own factor loadings, covariance matrices, or return histories across equities, fixed income, FX, commodities, and derivatives:
- Factor & specific Euler risk contribution breakdown
- Side-by-side mathematical formulation comparison (reference portfolio vs mean-variance, minimum-variance, tail-risk DRO, and equal-volatility frontier points)
- Zero-look-ahead historical simulation when a trailing return panel is provided
- 5-page institutional vector PDF diagnostic dossier

### 2. Causal Regime Uncertainty & Robust Conic Decision Control
With `POST /v1/portfolio:caio` and `POST /v1/portfolio:decision_system`, `folioquant` evaluates structural regime shifts and forecast uncertainty directly inside distributionally robust optimization anchored to existing holdings and transaction-friction profiles—emitting deterministic `manifest_sha256` reproducibility receipts.

### 3. Exact Cardinality, Round Lots & Tax-Aware Crossing
- **`POST /v1/portfolio:exact_miqp` & `:execution:optimize`:** Solves strict position-count cardinality (`||w||_0 <= K`), semi-continuous minimum trade sizes, integer share round lots, and 130/30 neutrality constraints (`3.25 ms` at `N=200, K=15` vs `3,662.1 ms` `highspy` OA baseline—`1,125×` faster with `0.0000%` proven optimality gap).
- **`POST /v1/portfolio:batch_rebalance_and_cross` & `:crb:cross`:** Coordinates thousands of client accounts concurrently (`10,000` accounts × `N=100` in `241.2 ms`) and nets multi-pod trades internally before estimating net external market impact.

### 4. Tail-Risk Cones & Deterministic Stress Testing
- **`POST /v1/portfolio:cvar:optimize` & `:regime_dro:optimize`:** `9.03 ms` active-tail CVaR (`N=100, T=500`, `27.2×` faster than `CVXPY`) and `10.45 ms` moment-ambiguity DRO (`N=60`, `1,035.4×` faster than literal PSD cone SDP).
- **`POST /v1/portfolio:digital_twin:simulate`:** Stress-tests portfolios across deterministic correlation-breakdown, volatility-spike, liquidity-crunch, rate-hike, and redemption-outflow shocks.

---

## Strict BYOD & Computation-Only Regulatory Posture

- **Caller-Supplied Inputs Only (`caller_supplied_byod`):** Hosted APIs never scrape or redistribute exchange market feeds. Callers pass their own matrices in volatile RAM (`zero retention`).
- **Computation-Only Numeric Output:** `folioquant` returns numeric solution vectors (`input_weight`, `solved_weight`, `weight_difference`), arithmetic analytics, and mathematical certificates—never investment advice, security selection, or buy/sell/hold imperatives.

---

## Get Started

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    arch = client.portfolio_architecture()
    res = client.portfolio_xray({
        "total_value": 25_000_000.0,
        "base_currency": "USD",
        "reference_weights": [0.25, 0.25, 0.25, 0.25],
        "returns_matrix": returns_2d,
    })
    print(res["meta"]["input_provenance"])
```

Explore more at [https://conicfolio.com/folioquant](https://conicfolio.com/folioquant) or the [Benchmarks Ledger](../benchmarks.md).
