# conicfolio Documentation

**Optimization engines built for scale (`conicfolio_native v6.1.0`).**

`conicfolio` is deterministic mathematical optimization software covering **18 production industries**, where each industry has its own specialized models (such as `folioquant` v6.1 for quantitative finance, `gridpulse` for power grids, `swiftroute` for vehicle routing, and `flownet` for cold-chain operations) — compiled in safe Rust (`0 warnings`, `0 unsafe blocks`) on ARM64/x86 CPUs.

Send business JSON, CSV matrices, or compressed sparse column (CSC) arrays over HTTPS and receive **KKT-certified optimal decisions** with deterministic SHA-256 receipts and pure-NumPy dual-tree global optimality proofs in milliseconds.

---

## Core Architecture

Every call to `https://api.conicfolio.com` runs through four deterministic stages:

1. **Ingest & Validate:** Recursive finiteness (`NaN` / `Inf`) checks, dimension verification, automatic numerical equilibration, and factor reduction.
2. **Isolated Execution:** Auto-dispatched across exact mixed-integer, quadratic, conic (SOCP, Exponential, 3/2 Power), linear, constraint-programming, and routing engines inside OS-isolated workers.
3. **Certify or Heal:** Continuous solves pass independent unscaled `Certify-KKT` verification sealed with SHA-256; exact MIQP/MISOCP solves return independently verifiable global optimality certificates; infeasible models invoke `Heal-IIS` / `Heal-IIS-MIP`.
4. **Zero-Retention Delivery:** Results, integer OMS blotters, and dual shadow prices return over TLS 1.3 (or HMAC-SHA256 webhooks) while volatile solve memory is released immediately.

---

## Key Capabilities

| Capability | Endpoint / Interface | Guarantee |
|---|---|---|
| **18 Industry Verticals** | `POST /v1/<vertical>:<action>` | Zero-modeling-tax JSON payloads |
| **`folioquant` v6.1 Exact MIQP/MISOCP** | `POST /v1/portfolio:exact_miqp`, `:exact_misocp`, `:analyze` | `0.77 ms` (`N=200`) · `3.21 ms` (`N=1,000`) · Pure-NumPy dual-tree proof |
| **`folioquant` v6.1 Institutional Desk** | `:cvar:optimize`, `:crb:cross`, `:tax_harvest:optimize`, `:execution:optimize`, `:regime_dro:optimize`, `:risk_parity:optimize`, `:frontier:homotopy`, `/warmstart:*` | `9.03 ms` CVaR (`3.3x` HiGHS) · `10.45 ms` Delage-Ye (`1,035x` PSD) · `0.64 ms` 50-pt Frontier (`761x` PyPortfolioOpt) |
| **10,000-Account Rebalance & CRB** | `POST /v1/portfolio:batch_rebalance_and_cross`, `:central_risk_book` | `241.2 ms` (`44,267 accts/sec`, `85.5%` crossing) · `7.24 ms` CRB |
| **Raw Math & Binary CSC** | `POST /v1/models:solveBinary` | Zero-JSON binary sparse transport |
| **Certify-KKT & Heal-IIS** | Every solve + `POST /v1/models/{id}:diagnose` | Unscaled primal/dual residuals $\le 10^{-9}$ + minimal conflict repair |
| **DecisionOps & AI Agents** | `/v1/decisionops/*` & `/mcp` | Scenario compare, shadow replay, signed webhooks & native MCP server |

---

## Quick Links

- [30-Second Quickstart](quickstart.md) — Mint your free API key and execute your first solve.
- [`folioquant` (Quantitative Finance · conicfolio)](folioquant.md) — Portfolio X-Ray up to `N=10,000`, Exact Cardinality MIQP, Causal Regime DRO, and verifiable proofs.
- [Technical Articles](articles/folioquant-institutional-portfolio-architecture.md) — Deep dives on `folioquant`, `Certify-KKT` / `Heal-IIS` trust, all 18 industry verticals, and `/mcp` AI agents.
- [Python SDK & CLI](sdk/python.md) — Install `pip install conicfolio` with typed sync/async clients.
- [1-Line CVXPY & PuLP Drop-In](sdk/cvxpy-pulp.md) — Route existing Python models to `conicfolio` in one line.
- [18 Industry Verticals & `folioquant` v6.1](api/verticals.md) — Complete endpoint schemas and sample payloads.
- **Verified Benchmarks (`v6.1.0`):** [benchmarks.md](benchmarks.md) — Live-measured Apple Silicon ARM64 CPU benchmarks.

---

*`conicfolio` is a deterministic mathematical optimization API (`https://conicfolio.com`). It does not redistribute licensed market data and does not provide investment, financial, or trading advice.*
