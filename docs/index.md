# conicfolio Documentation

**Certified decision intelligence across 18 canonical industry verticals (`315` live REST paths · `76` MCP tools · CalVer `2026.12.2`).**

`conicfolio` is built around **two core products** — **Krama** (Conformal Forecasting & Sequence Intelligence) and **Parama** (Certified Mathematical Optimization) — powering **18 canonical industry verticals** (`OrbitSat`, `AeroLink`, `GridPulse`, `ChainFlow`, `FlowNet`, `SwiftRoute`, `VoltRoute`, `PackCube`, `RefinOpt`, `ShiftPulse`, `JobForge`, `SurgFlow`, `PodPack`, `PriceCurve`, `MediaCone`, `WaveSlice`, `TransitSync`, and `FolioQuant`) behind one stateless HTTPS API and native `/mcp` server.

Send structured JSON, CSV matrices, or compact binary CFPB v2 payloads over HTTPS and receive **independently verified forecasts and globally optimal decisions** sealed with deterministic `SHA-256` receipts in milliseconds.

![conicfolio unified closed-loop decision architecture](assets/fig1-closed-loop-architecture.png)

---

## Core Architecture

Every request to `https://api.conicfolio.com` runs through four deterministic stages:

1. **Ingest & Validate:** Strict Pydantic v2 (`extra="forbid"`) schema checks, finiteness (`NaN` / `Inf`) rejection, dimension checks, and automatic numerical scaling.
2. **Isolated Execution:** Dispatched across **Krama** (10 forecasting engines) and **Parama** (18 canonical industry verticals) on a pure-safe-Rust core (`#![deny(unsafe_code)]`) inside OS-isolated workers.
3. **Certify or Heal:** Every output passes an independent proof gate (`Certify-Forecast` or `Certify-Parama`) sealed with `SHA-256`; infeasible optimization models invoke `Heal-IIS` to isolate minimal conflicting constraints.
4. **Zero-Retention Delivery:** Results return over TLS 1.3 while volatile compute memory is released immediately (**0 B** retained).

---

## The Two Core Products

| Product | Live Engines | Core Capabilities | Proof Gate |
|---|---:|---|---|
| **[Krama](api/krama.md)** (Forecasting & Sequence Intelligence) | 10 | Time-series & exogenous forecasting, adaptive high-accuracy mode (`deep`), calibrated 9-decile non-crossing bands, hierarchical reconciliation, drift monitoring | `Certify-Forecast` |
| **[Parama](api/parama.md)** (Certified Optimization) | 18 verticals | Conic LP/QP/SOCP/EXP/SDP, exact MIQP/MISOCP, CP-SAT scheduling, LCvx guidance, HGS/ALNS routing, and resource allocation | `Certify-Parama` + `Heal-IIS` |

---

## Industry Verticals (Built on Krama & Parama)

- **[Space, Aerospace & Defense (`OrbitSat` · `AeroLink`)](api/verticals.md)** — Mars MSL LCvx powered descent, 24-node Walker-Delta OISL laser routing, Ka-band anti-jam RF SatCom, boom-vs-drogue aerial tanker refueling, RAND METRIC spares readiness, crew pairing, and eVTOL UTM corridors.
- **[Energy, Process, Telecom & Cloud (`GridPulse` · `RefinOpt` · `WaveSlice` · `PodPack`)](api/verticals.md)** — IEEE 14-Bus SOCP AC-OPF, 24h BESS arbitrage, refinery crude blending, 5G SLA-fair slicing, and GPU cluster bin-packing.
- **[Supply Chain, Cold-Chain, Fleet, Packing & Operations](solutions/industry-outcomes.md)** — Multi-echelon MEIO, Arrhenius spoilage cold-chain & India dark-store Q-commerce (`FlowNet`), CVRPTW/EV routing (`SwiftRoute`, `VoltRoute`), 3D container packing & cutting stock (`PackCube`), surgical OR (`SurgFlow`), workforce rostering (`ShiftPulse`), FJSP (`JobForge`), retail markdown & MMM (`PriceCurve`, `MediaCone`), and transit timetabling (`TransitSync`).
- **[FolioQuant — Institutional Buy-Side Finance](solutions/institutional-finance.md)** — Sub-millisecond Factor QP, Exact Cardinality MIQP, 10-tab live-formula Excel valuation, 19-model options & Dealer GEX analytics, 3,480-item factor library, CPCV backtesting, and 8 institutional OS engines *(computation-only)*.

---

## Quick Links

- [Real-Data API Visual Gallery (24 Verified Charts)](gallery/index.md) — 6 industry domains × 2 core products × 2 real-data charts with reproducible BYOD Python API code.
- [30-Second Quickstart](quickstart.md) — Mint your free API key and execute your first call.
- [Core Product APIs (Krama · Parama)](api/krama.md) — Explore both core products.
- [All 18 Industry Verticals](api/verticals.md) — Complete endpoint directory across all 18 canonical verticals.
- [Python SDK & CLI](sdk/python.md) — Install `pip install conicfolio` (Apache-2.0 thin client).
- [AI Agents & MCP (`76` Tools)](ai/mcp.md) — Connect Claude, Cursor, Windsurf, VS Code, OpenAI, or Gemini via `https://api.conicfolio.com/mcp`.
- [Verified Benchmarks](benchmarks.md) — Live-measured production and kernel benchmarks.
- [Security & Zero-Retention Architecture](security.md) — Stateless cloud execution, TLS 1.3, SLSA Level 3, and OpenSSF Scorecard.

---

*`conicfolio` is a cloud decision intelligence platform (`https://conicfolio.com`) operated by Anagatam Technologies Private Limited (DPIIT Recognized Startup, Certificate No. `DIPP158593`, Ministry of Commerce & Industry, Government of India). It is strictly a computational software service and does not provide investment, financial, legal, or trading advice.*
