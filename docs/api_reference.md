# API Reference

Complete Python API reference for the `conicfolio` public SDK, data connectors, CLI, and `conicfolio.cookbook`.

---

## Core Estimators (`conicfolio.client`)

### `conicfolio.RiskParity`
```python
class RiskParity(api_key: Optional[str] = None, covariance_estimator: str = "sample", **params)
```
Equal Risk Contribution (ERC) portfolio solver using the Spinu Newton-Raphson convex engine.

### `conicfolio.HierarchicalRiskParity`
```python
class HierarchicalRiskParity(linkage: str = "ward", api_key: Optional[str] = None, **params)
```
Hierarchical Risk Parity (HRP) using tree clustering and recursive bisection (`"ward"`, `"single"`, `"complete"`).

### `conicfolio.HierarchicalEqualRiskContribution`
```python
class HierarchicalEqualRiskContribution(n_clusters: int = 3, api_key: Optional[str] = None, **params)
```
Hierarchical Equal Risk Contribution (HERC) balancing risk within and across asset clusters.

### `conicfolio.NestedClusteredOptimization`
```python
class NestedClusteredOptimization(n_clusters: int = 3, api_key: Optional[str] = None, **params)
```
Nested Clustered Optimization (NCO) decomposing covariance into block-diagonal structures.

### `conicfolio.ConicPortfolio`
```python
class ConicPortfolio(objective: str = "min_variance", api_key: Optional[str] = None, **params)
```
General conic portfolio estimator supporting `"min_variance"`, `"max_sharpe"`, `"cvar"`, `"mean_variance"`, `"target_return"`, `"target_risk"`, and `"turnover_constrained"`.

### Additional Quantitative Estimators
- `conicfolio.EntropicValueAtRiskPortfolio(alpha=0.05, ...)` — Exponential-cone EVaR allocation
- `conicfolio.RelativisticValueAtRiskPortfolio(...)` — Relativistic tail risk allocation
- `conicfolio.EntropicDrawdownAtRiskPortfolio(...)` — EDaR drawdown protection
- `conicfolio.WassersteinDRO(epsilon=0.02, ...)` — Wasserstein-1 Distributionally Robust optimization
- `conicfolio.EntropyPoolingPortfolio(...)` — Posterior scenario reweighting
- `conicfolio.KellyPortfolio(...)`, `conicfolio.CriticalLineAlgorithm(...)`
- `conicfolio.MaximumDiversification(...)`, `conicfolio.MaximumDecorrelation(...)`
- `conicfolio.OnlinePortfolioSelection(...)`, `conicfolio.BenchmarkTracking(...)`
- `conicfolio.BlackLittermanPortfolio(...)`, `conicfolio.NonConvexPortfolio(...)`

---

## Unified REST, Async & Cross-Industry Clients

### `conicfolio.ConicFolioClient` & `conicfolio.AsyncConicClient`
Unified synchronous and `asyncio` resource-namespaced clients (`client.portfolio`, `client.industries`, `client.studies`, `client.catalog`, `client.telemetry`).

### `conicfolio.CrossIndustryClient`
Solves operational optimization models (`"vrp_alns"`, `"astar_grid"`, `"bin_packing"`, `"scheduling_neh"`, `"linear_mpc"`, `"truss_sizing"`, `"economic_dispatch"`, etc.) and queries `recommend()`.

### `conicfolio.OptimizationStudyClient`
Ask/Tell Bayesian & black-box optimizer client supporting `"gp_ei"`, `"gp_ucb"`, `"tpe"`, and `"cmaes"`.

---

## Data Connectors & Preparation (`conicfolio.data`)

Third-party market feeds are never redistributed; use the connectors below to load synthetic benchmarks or your own licensed data:

- `conicfolio.load_market_data(n_assets=15, n_sessions=1257, seed=42) -> pd.DataFrame` — Deterministic 5-factor synthetic institutional returns.
- `conicfolio.prepare_market_inputs(df, is_prices=True, annualize_days=252)` — Converts price/return DataFrames to JSON-ready covariance & return payloads.
- `conicfolio.load_from_sql(connection, query, ...)` — Pivots SQLite/PostgreSQL/DuckDB/SQLAlchemy results directly into API payloads.
- `conicfolio.load_from_parquet(path, is_prices=True)` — Loads Parquet tables (requires optional `pyarrow`).
- `conicfolio.load_from_csv(path, date_col="date", is_prices=True)` — Loads CSV tables.
- `conicfolio.load_from_yfinance(tickers, start="2023-01-01", ...)` — Fetches user-initiated Yahoo Finance data on demand (requires optional `yfinance`).

---

## Local Conic Cookbook & CLI

- **Cookbook (`pip install "conicfolio[cookbook]"`):** Import 29 local recipes from `conicfolio.cookbook` (see [Conic Optimization Cookbook](cookbook.md)).
- **CLI:** Run `conicfolio info`, `conicfolio doctor`, or `conicfolio cookbook`.
