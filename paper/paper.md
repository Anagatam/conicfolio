---
title: 'conicfolio: A Strictly Typed Python SDK and Cloud Interface for Certified Mathematical Optimization and Conformal Forecasting'
tags:
  - Python
  - mathematical optimization
  - conic optimization
  - conformal prediction
  - operations research
  - quantitative finance
  - model context protocol
authors:
  - name: Rakesh R. Bag
    affiliation: 1
affiliations:
  - name: Anagatam Technologies Private Limited, Gujarat, India
    index: 1
date: 30 December 2026
bibliography: paper.bib
---

# Summary

`conicfolio` is an Apache-2.0, strictly typed (`py.typed`) Python SDK, command-line interface, and educational optimization cookbook providing a unified thin-client interface to a stateless HTTPS and Model Context Protocol (MCP) decision-intelligence platform. The platform combines two complementary computational engines: **Krama** (calibrated probabilistic time-series forecasting with non-crossing decile bands and adaptive conformal inference coverage) and **Parama** (deterministic LP, QP, SOCP, exponential-cone, power-cone, MIQP, CVaR, and distributionally robust optimization) across 18 canonical industry verticals spanning quantitative finance, aerospace powered descent, power-grid AC-OPF, vehicle routing, cold-chain scheduling, manufacturing, and telecom slicing.

Every optimization call returns structured feasibility and optimality certificates (`Certify-KKT` residuals, `Heal-IIS` conflict diagnostics when constraints are infeasible, and deterministic `SHA-256` digests) under volatile RAM-only execution (`0 B` payload retention).

# Statement of Need

Practitioners and researchers routinely struggle to connect probabilistic forecasting with constrained mathematical optimization in production software. Common failure modes include:

1. **Fragmented solver stacks:** Teams stitch together disparate modeling wrappers, incompatible matrix-horizon conventions, and slow desktop solvers that stall under cardinality, integer-lot, or multi-period constraints.
2. **Uncalibrated point forecasts:** Passing single-point averages downstream ignores tail risk, skewness, and distribution shift, triggering brittle allocations during regime transitions.
3. **Unreliable generative AI math:** Large language model (LLM) agents frequently fabricate weights or violate hard regulatory and physical constraints when asked to perform numerical optimization directly.

`conicfolio` addresses these gaps with a minimal, auditable Python client (`numpy`, `requests`, and `pandas` only), strict client-side response validation (`_validate_api_response` enforcing finite 1-D weight vectors, recognized statuses, and literal boolean `certify_kkt.verified` flags), a reproducible local CVXPY cookbook (`conicfolio.cookbook`), and 76 deduplicated MCP tool definitions (`server.json`) for deterministic AI-agent invocation.

# Key Features

- **Minimal Thin-Client Architecture:** Core runtime depends strictly on `numpy`, `requests`, and `pandas`, with zero bundled datasets and zero GPL dependencies.
- **18 Typed Industry Namespaces:** Clean resource namespaces covering `FolioQuant` (finance), `FlowNet` (food & cold-chain), `OrbitSat` (space & SatCom), `AeroLink` (aviation & defense), `GridPulse` (energy & BESS), `SwiftRoute` (last-mile logistics), `VoltRoute` (EV fleets), `ChainFlow` (multi-echelon supply chain), `RefinOpt` (refining & mining), `WaveSlice` (5G slicing), `PodPack` (AI GPU clusters), `PackCube` (3D packing & cutting), `JobForge` (manufacturing FJSP), `SurgFlow` (operating-room scheduling), `ShiftPulse` (workforce rostering), `TransitSync` (public transit), `PriceCurve` (retail pricing), and `MediaCone` (marketing mix modeling).
- **BYOD Data Connectors & Horizon Parity:** `conicfolio.data` provides `prepare_market_inputs`, `load_from_csv`, `load_from_parquet`, `load_from_sql`, and `load_from_yfinance`, enforcing strict positive prices, unique timestamps/tickers, no silent forward-fill imputation, and consistent annualization.
- **Educational Conic Cookbook:** `conicfolio.cookbook` ships runnable local CVXPY formulations across second-order, exponential, power, and semidefinite cones, plus portfolio, industrial engineering, and statistical learning recipes.
- **Supply-Chain & Engineering Quality:** Strictly linted (`ruff` with `E, F, W, B, I, UP, SIM, C4, PIE, PT, RUF`), statically typed (`mypy`), **100.0% statement coverage** (`1,793/1,793`) / **95.0% branch coverage**, fuzzed with `Atheris`, audited via `CodeQL`, `Zizmor`, `Google OSV-Scanner`, `OpenSSF Scorecard`, and `OpenSSF Best Practices (Silver, #19058)`, with bit-for-bit reproducible wheels and `SLSA Level 3` / `PEP 740` provenance.

# Reproducible Performance Highlights

Publicly documented benchmarks executed against the production engine (Apple Silicon ARM64 CPU, verified via independent KKT, SciPy HiGHS, or Clarabel parity checks) include:

- **Factor Mean-Variance QP (`N=200`, box bounds):** `0.126 ms` (`315.5×` faster than `PyPortfolioOpt`, KKT residual `1.37e-14`)
- **Exact Cardinality MIQP (`N=500, K=25`):** `5.68 ms` (`1,711×` faster than `highspy` outer-approximation baseline, `0.0000%` gap)
- **Delage-Ye Moment-Ambiguity DRO (`N=60`):** `10.45 ms` (`1,035.4×` faster than `CVXPY` + `Clarabel` PSD cone, obj diff `2.25e-06`)
- **Homotopy Frontier (50 pts, `N=100`):** `0.64 ms` (`761.0×` faster than 50× `PyPortfolioOpt`, `5 µs` KKT VJP)

Full benchmark definitions and related quantitative risk research are documented in the repository and companion Zenodo publications [@bag2026regime; @bag2026behavioral].

# Acknowledgements

`conicfolio` is developed and maintained by Anagatam Technologies Private Limited (DPIIT Recognized Startup `DIPP158593`, MSME / Udyam `UDYAM-GJ-11-0012056`). The local cookbook builds on the open-source `CVXPY` [@diamond2016cvxpy] and `Clarabel` [@goulart2024clarabel] ecosystems.

# References
