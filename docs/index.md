# conicfolio Documentation

**Certified decision intelligence in pure safe Rust (`conicfolio_native v6.2`).**

Human working memory breaks past a handful of coupled variables. `conicfolio` unifies **44 live cloud engines** across three pillars — **Krama** (Forecasting & Predictive Analytics), **Sankhya** (Econometrics & Statistical Inference), and **Parama** (Mathematical Optimization across 18 industries) — compiled in safe Rust (`0 warnings`, `0 unsafe blocks`, `0 GPL/AGPL`).

Send JSON, CSV matrices, or compressed sparse column (CSC) arrays over HTTPS and receive **independently certified predictions, statistical inferences, and optimal decisions** sealed with deterministic SHA-256 receipts in milliseconds.

---

## Core Architecture

Every call to `https://api.conicfolio.com` runs through four deterministic stages:

1. **Ingest & Validate:** Recursive finiteness (`NaN` / `Inf`) checks, dimension verification, automatic numerical equilibration, and factor reduction.
2. **Isolated Execution:** Auto-dispatched across **Krama** (Test-Time Compute, Rust GBDT + Kernel Ridge, 9-decile PAVA conformal cones), **Sankhya** (OLS/GLM, panel Windmeijer GMM, causal IV/DiD/RD/DML, VAR/GARCH/EVT, Bayesian NUTS), and **Parama** (QP/SOCP, Exact MIQP, DistFlow AC-OPF, Bilinear Pooling, Stabilized ColGen, Multi-Cut Benders, SDDP, HGS/EV-RCSP, CP-SAT) inside OS-isolated workers.
3. **Certify or Heal:** Every output passes an independent proof gate (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama` / `Certify-KKT`) sealed with SHA-256; infeasible optimization models invoke `Heal-IIS`.
4. **Zero-Retention Delivery:** Results return over TLS 1.3 while volatile compute memory is cleared immediately.

---

## The Three Pillars

| Pillar | Live Engines | Core Capabilities | Proof Gate |
|---|---:|---|---|
| **Krama** (Forecasting) | 10 | Temporal & tabular forecasting, Test-Time Compute (`deep`), Rust Histogram GBDT, 9-decile non-crossing conformal cones, global panel pooling, intermittent Croston-SBA/TSB | `Certify-Forecast` |
| **Sankhya** (Econometrics) | 16 | Exact linear & GLM, two-way FE & Arellano–Bond Windmeijer GMM, causal IV/DiD/RD/DML, VAR/GARCH/EVT, survival, Bayesian NUTS | `Certify-Stat` |
| **Parama** (Optimization) | 18 | `folioquant` Factor QP & Exact MIQP, `GridPulse` AC-OPF + SDDP, `FlowNet` Benders/HiGHS CFL, `PackCube` ColGen, `RefinOpt` Bilinear Pooling, `SwiftRoute` HGS/EV-RCSP, `ShiftPulse` & `JobForge` | `Certify-Parama` / `Certify-KKT` + `Heal-IIS` |

---

## Quick Links

- [30-Second Quickstart](quickstart.md) — Mint your free API key and execute your first call.
- [`folioquant` (Quantitative Finance · Parama)](folioquant.md) — Portfolio X-Ray up to `N=10,000`, Exact Cardinality MIQP, Causal Regime DRO, and dual-tree proofs.
- [Python SDK & CLI](sdk/python.md) — Install `pip install conicfolio` with typed sync/async clients.
- [1-Line CVXPY & PuLP Drop-In](sdk/cvxpy-pulp.md) — Route existing Python models to `conicfolio` in one line.
- [18 Industry Verticals](api/verticals.md) — Complete Parama endpoint schemas and payloads.
- [Verified Benchmarks](benchmarks.md) — Live-measured Apple Silicon ARM64 CPU benchmarks.
- [Security & Zero-Retention Architecture](security.md) — Stateless cloud execution, TLS 1.3, and supply-chain verification.

---

*`conicfolio` is a deterministic decision intelligence Cloud API platform (`https://conicfolio.com`) operated by Anagatam Technologies Private Limited. It does not redistribute licensed market data and does not provide investment, financial, or trading advice.*
