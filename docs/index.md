# conicfolio Documentation

**Certified decision intelligence across 44 live cloud APIs.**

`conicfolio` is built around **three core products**—**Krama** (Forecasting & Sequence Intelligence), **Sankhya** (Econometrics & Causal Proof), and **Parama** (Certified Mathematical Optimization)—powering **18+ industry solutions** (including **`FolioQuant`** for institutional buy-side finance, **`GridPulse`** for energy, **`FlowNet`/`SwiftRoute`** for supply chain & fleet, and **`SurgFlow`/`ShiftPulse`** for healthcare) behind one stateless HTTPS API.

Send structured JSON, CSV matrices, or compressed sparse column (CSC) arrays over HTTPS and receive **independently verified forecasts, statistical inferences, and optimal operational decisions** sealed with deterministic SHA-256 receipts in milliseconds.

![conicfolio unified closed-loop decision architecture](assets/fig1-closed-loop-architecture.png)

---

## Core Architecture

Every request to `https://api.conicfolio.com` runs through four deterministic stages:

1. **Ingest & Validate:** Schema and finiteness (`NaN` / `Inf`) validation, dimension checks, and automatic numerical scaling.
2. **Isolated Execution:** Dispatched across our three core products—**Krama** (10 forecasting engines), **Sankhya** (16 econometric & statistical engines), and **Parama** (18 industry optimization engines)—inside OS-isolated workers.
3. **Certify or Heal:** Every output passes an independent proof gate (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama`) sealed with SHA-256; infeasible optimization models invoke `Heal-IIS` to isolate minimal conflicting constraints.
4. **Zero-Retention Delivery:** Results return over TLS 1.3 while volatile compute memory is cleared immediately.

---

## The Three Core Products

| Product | Live Engines | Core Capabilities | Proof Gate |
|---|---:|---|---|
| **[Krama](api/krama.md)** (Forecasting & Sequence Intelligence) | 10 | Time-series & tabular forecasting, adaptive high-accuracy mode (`deep`), calibrated 9-decile non-crossing bands, cross-series panel learning, intermittent demand | `Certify-Forecast` |
| **[Sankhya](api/sankhya.md)** (Econometrics & Causal Proof) | 16 | Linear & generalized regression, longitudinal & dynamic panels, causal inference, multivariate time-series, volatility & tail risk, survival, Bayesian inference | `Certify-Stat` |
| **[Parama](api/parama.md)** (Certified Optimization) | 18 | Conic LP/QP/SOCP/SDP, exact MIQP/MISOCP, multi-stage SDDP, routing, scheduling, and resource allocation | `Certify-Parama` + `Heal-IIS` |

---

## Industry Solutions (Built on Krama, Sankhya & Parama)

Call **`Krama`**, **`Sankhya`**, and **`Parama`** directly as standalone products, or deploy our turnkey **Industry Solutions**:

- **[FolioQuant — Institutional Buy-Side Finance](solutions/institutional-finance.md)** — Purpose-built for Mutual Funds & AMCs, ETF Issuers, Hedge Funds, Private Equity & Private Credit, Venture Capital, and Family Offices & Endowments *(computation-only)*.
- **[18-Industry Operational Solutions](solutions/industry-outcomes.md)** — Turnkey decision suites for Energy (`GridPulse`), Supply Chain & Cold-Chain (`FlowNet`, `ColdChain`), Fleet & EV Routing (`SwiftRoute`), Healthcare (`SurgFlow`, `ShiftPulse`), Retail & Pricing (`PriceCurve`, `MediaCone`), Manufacturing, Aviation, SatCom, and 5G Telecom.

---

## Quick Links

- [Real-Data API Visual Gallery (36 Verified Charts)](gallery/index.md) — 6 industry domains × 3 core products × 2 distinct real-data charts with reproducible BYOD Python API code.
- [30-Second Quickstart](quickstart.md) — Mint your free API key and execute your first call.
- [Core Product APIs (Krama · Sankhya · Parama)](api/krama.md) — Explore all live cloud endpoints across all three core products.
- [All 18 Industry Verticals](api/verticals.md) — Complete industry endpoint directory across all 18 verticals.
- [Python SDK & CLI](sdk/python.md) — Install `pip install conicfolio` with typed sync/async clients.
- [Verified Benchmarks](benchmarks.md) — Live-measured product and industry solution benchmarks.
- [Security & Zero-Retention Architecture](security.md) — Stateless cloud execution, TLS 1.3, and supply-chain verification.

---

*`conicfolio` is a cloud decision intelligence platform (`https://conicfolio.com`) operated by Anagatam Technologies Private Limited. It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
