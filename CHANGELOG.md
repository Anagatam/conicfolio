# Changelog

All notable changes to the `conicfolio` public SDK & Cookbook will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Starting with **`2026.12.0`**, `conicfolio` uses **Calendar Versioning (`YYYY.MM.PATCH`)** across PyPI, the Cloud API, Rust `conicfolio_native`, and the Official MCP Registry (HTTP routes remain stable at `/v1/...`). Earlier `6.x` releases (`6.0.1`–`6.2.0`) marked the initial public launch of the unified compiled-Rust Parama + Krama architecture following the legacy Python-only `2.9.0` SDK.

## [2026.12.2] - 2026-12-30

### Added
- **Supply-Chain & Governance Hardening:** Earned **OpenSSF Best Practices Silver (`235%`, `#19058`)**; added `GOVERNANCE.md`, `ROADMAP.md`, `docs/architecture.md` (with verified bit-for-bit reproducible wheel build SHA-256), `REUSE.toml`, `LICENSES/Apache-2.0.txt`, `.zenodo.json` (for CERN Zenodo DOI minting), and JOSS submission manuscript (`paper/paper.md`, `paper/paper.bib`).
- **Automated Security Scanners:** Added SHA-pinned **FSFE REUSE**, **Zizmor**, and **Google OSV-Scanner** workflow (`.github/workflows/security-scanners.yml`), 7-day Dependabot cooldowns, and `SCORECARD_TOKEN` fallback in `scorecard.yml`.
- **License Headers & Coverage:** Added `# Copyright 2026 Anagatam Technologies Private Limited` and `# SPDX-License-Identifier: Apache-2.0` across all 34 Python files, enabled strict Ruff rules (`E, F, W, B, I, UP, SIM, C4, PIE, PT, RUF`), and reached **100.0% statement coverage (`1,793/1,793`) / 95.0% branch coverage** (`79 passed, 1 skipped`).

## [2026.12.1] - 2026-12-28

### Changed
- **Balanced 18-Industry PyPI, README & ReadTheDocs Positioning:** Rebalanced `README.md`, `pyproject.toml` description & classifiers (adding Manufacturing, Healthcare, Telecommunications, AI, and Physics), `CITATION.cff`, `llms.txt`, and `docs/api_reference.md` to showcase all 18 Parama verticals (`OrbitSat`, `AeroLink`, `GridPulse`, `RefinOpt`, `WaveSlice`, `PodPack`, `FlowNet`, `ChainFlow`, `SwiftRoute`, `VoltRoute`, `PackCube`, `SurgFlow`, `JobForge`, `ShiftPulse`, `PriceCurve`, `MediaCone`, `TransitSync`, `FolioQuant`) alongside `Krama`.
- **Live-Solved Cross-Industry Charts & PyPI Rendering:** Added live-generated OrbitSat Mars MSL LCvx and AeroLink Boom-vs-Drogue Tanker Refueling PNG dashboards plus SurgFlow & JobForge Gantt charts, and converted all README image URLs to absolute HTTPS URLs for crisp rendering on PyPI.

## [2026.12.0] - 2026-12-28

### Changed
- **Calendar Versioning (`YYYY.MM.PATCH`):** Adopted `2026.12.0` across PyPI, `conicfolio.__version__`, `CITATION.cff`, `server.json` (Official MCP Registry `io.github.Anagatam/conicfolio`), and the Cloud API (`/health`, OpenAPI, `/mcp`).
- **18-Industry Discovery & Benchmarks:** Updated `README.md`, `llms.txt`, and `pyproject.toml` metadata with live verified benchmarks across all 18 canonical Parama verticals (OrbitSat Mars LCvx `1.22 s`, OISL 24-node routing `40.1 ms`, Ka-band RF SatCom `1.33 ms`, RefinOpt LP `0.00e+00` vs SciPy HiGHS, FolioQuant Factor QP `0.126 ms`, and Krama pooled deep forecasting) plus `76` deduplicated MCP tools.
- **Dynamic SLSA Provenance Naming:** Updated `.github/workflows/release-provenance.yml` to derive the `.intoto.jsonl` bundle filename dynamically from `pyproject.toml`.

## [6.2.0] - 2026-12-25

### Added
- **Corporate & Asset Valuation Suite (`client.valuation` — 13 Certified Models):** Added `cost_of_capital` (WACC, Hamada re-levering, synthetic credit rating, country risk premium, R&D & lease capitalization), `intrinsic` (`fcff_dcf`, `fcfe_dcf`, `dividend_discount`, `excess_return_financial`, `apv`, `sum_of_the_parts`, `reverse_dcf`, `corporate_lifecycle`), `real_options` (Black–Scholes–Merton with Greeks), `relative` (fundamental multiples & OLS peer regression), `monte_carlo` (safe-Rust Cholesky DCF up to 100k paths), `implied_erp`, `reverse_dcf`, and `lifecycle`.
- **Universal AI-Agent Verification Firewall & Pipeline (`client.agents`):** Added `get_tool_schemas(provider="openai" | "anthropic" | "gemini" | "mcp")`, `verify_and_repair(...)` (independent constraint/hallucination audit + KKT-certified repair), and `valuation_to_portfolio(...)` (closed-loop DCF + Monte Carlo uncertainty-shrunk alpha → KKT-certified portfolio with chained Merkle SHA-256 receipt).
- **Runnable Cookbooks & Tests:** Added `examples/corporate_valuation_cookbook.py`, `examples/agent_firewall_and_valuation_pipeline.py`, `tests/test_valuation_client.py`, and live benchmark charts.

## [6.1.0] - 2026-12-25

### Added
- **FolioQuant v7 Low-Latency API (`client.portfolio.solve_fast` & `client.portfolio.release_workspace`):** Supports full factor models, hard turnover limits, turnover penalties, sector caps, tenant-isolated retained workspaces, omitted-parameter preservation on incremental updates, and optional single-replay recovery on `404 WORKSPACE_NOT_FOUND`.
- **Strict KKT Certificate Guard:** Rejects missing, null, malformed, or non-literal-boolean `certify_kkt.verified` payloads, non-finite residuals, unrecognized statuses, and dimension mismatches.
- **Runnable Example:** Added `examples/folioquant_v7_solve_fast_and_workspaces.py`.
- **Policy Documentation:** Added repository-root `AGENTS.md` with language-native naming and quantitative engineering standards.

### Fixed
- **Horizon Parity (`prepare_market_inputs` & `solve_dataframe`):** Sample-moment models now consistently pair annualized covariance with annualized expected returns (`annualize_days`), reject non-positive `annualize_days`, duplicate tickers/timestamps, non-positive prices, implicit forward-fills, and residual NaNs under `dropna_how="all"`.
- **CVaR Scenario Dispatch (`_uses_covariance`):** Historical tail-risk models always dispatch observation-horizon `returns_matrix` panels without misclassifying square $T = n$ matrices as covariance.

## [2.9.0] - 2026-12-01

### Added
- **`conicfolio.cookbook` Optional Extra (`pip install "conicfolio[cookbook]"`):** 29 canonical conic optimization, quantitative portfolio, industrial engineering, and convex ML recipes using `numpy`, `scipy`, `cvxpy`, and `clarabel`.
- **Extended Cloud & Quantitative Wrappers:** `ConicFolioClient`, `AsyncConicClient`, `EntropicValueAtRiskPortfolio`, `RelativisticValueAtRiskPortfolio`, `EntropicDrawdownAtRiskPortfolio`, `WassersteinDRO`, `EntropyPoolingPortfolio`, `CrossIndustryClient`, and `OptimizationStudyClient`.
- **Bring-Your-Own-Data Connectors (`conicfolio.data`):** `prepare_market_inputs`, `load_from_sql`, `load_from_parquet`, `load_from_csv`, and on-demand `load_from_yfinance` (keeping third-party market datasets unbundled).
- **CLI & Packaging:** Added `conicfolio` CLI entrypoint (`conicfolio info`, `conicfolio cookbook`, `conicfolio doctor`), PEP 561 `py.typed` marker, `CITATION.cff`, `CODE_OF_CONDUCT.md`, GitHub issue/PR templates, Dependabot, `ruff`, and `mypy` CI enforcement.
- **Examples:** Added runnable example scripts under `examples/`.

### Changed
- `load_market_data()` now returns deterministic multi-factor synthetic benchmark returns without bundling or redistributing third-party market data files.
