# conicfolio Documentation

**Certified decision intelligence across 44 live cloud APIs.**

`conicfolio` unifies forecasting (**Krama**), econometrics and statistical inference (**Sankhya**), and mathematical optimization across **18 production industries** (**Parama**) behind a single stateless HTTPS API.

Send structured JSON, CSV matrices, or compressed sparse column (CSC) arrays over HTTPS and receive **independently verified forecasts, statistical inferences, and optimal operational decisions** sealed with deterministic SHA-256 receipts in milliseconds.

![conicfolio unified closed-loop decision architecture](assets/fig1-closed-loop-architecture.png)

---

## Core Architecture

Every request to `https://api.conicfolio.com` runs through four deterministic stages:

1. **Ingest & Validate:** Schema and finiteness (`NaN` / `Inf`) validation, dimension checks, and automatic numerical scaling.
2. **Isolated Execution:** Dispatched across **Krama** (10 forecasting engines), **Sankhya** (16 econometric & statistical engines), and **Parama** (18 industry optimization engines) inside OS-isolated workers.
3. **Certify or Heal:** Every output passes an independent proof gate (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama`) sealed with SHA-256; infeasible optimization models invoke `Heal-IIS` to isolate minimal conflicting constraints.
4. **Zero-Retention Delivery:** Results return over TLS 1.3 while volatile compute memory is cleared immediately.

---

## The Three Pillars

| Pillar | Live Engines | Core Capabilities | Proof Gate |
|---|---:|---|---|
| **Krama** (Forecasting) | 10 | Time-series & tabular forecasting, adaptive high-accuracy mode (`deep`), calibrated 9-decile non-crossing bands, cross-series panel learning, intermittent demand | `Certify-Forecast` |
| **Sankhya** (Econometrics) | 16 | Linear & generalized regression, longitudinal & dynamic panels, causal inference, multivariate time-series, volatility & tail risk, survival, Bayesian inference | `Certify-Stat` |
| **Parama** (Optimization) | 18 | Energy grids, supply chain, fleet & EV routing, cold-chain, 3D packing & cutting stock, chemical/mining, workforce, manufacturing, healthcare OR, transit, cloud compute, pricing, marketing mix, aviation, SatCom, telecom 5G, quantitative finance | `Certify-Parama` + `Heal-IIS` |

---

## Quick Links

- [Real-Data API Visual Gallery (36 Verified Charts)](gallery/index.md) — 6 industry domains × 3 pillars × 2 distinct real-data charts with reproducible BYOD Python API code.
- [30-Second Quickstart](quickstart.md) — Mint your free API key and execute your first call.
- [18 Industry Verticals](api/verticals.md) — Complete Parama endpoint schemas and sample payloads across all 18 industries.
- [Python SDK & CLI](sdk/python.md) — Install `pip install conicfolio` with typed sync/async clients.
- [1-Line CVXPY & PuLP Drop-In](sdk/cvxpy-pulp.md) — Route existing Python optimization models to `conicfolio` in one line.
- [Verified Benchmarks](benchmarks.md) — Live-measured cross-pillar and multi-industry benchmarks.
- [Security & Zero-Retention Architecture](security.md) — Stateless cloud execution, TLS 1.3, and supply-chain verification.

---

*`conicfolio` is a cloud decision intelligence platform (`https://conicfolio.com`) operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
