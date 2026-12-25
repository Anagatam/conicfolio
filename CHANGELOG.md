# Changelog

All notable changes to the `conicfolio` public SDK & Cookbook will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
