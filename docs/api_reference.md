# Python SDK Client Reference

Install the lightweight, Apache-2.0 thin-client SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

---

## `ConicfolioClient`

```python
import os
from conicfolio import ConicfolioClient

client = ConicfolioClient(
    api_key=os.environ["CONICFOLIO_API_KEY"],
    base_url="https://api.conicfolio.com",
    timeout=30.0,
)
```

### Core Pillar Methods

| Method | Pillar | Description |
| :--- | :--- | :--- |
| `client.krama_forecast(series, horizon, mode="auto", ...)` | **Krama** | Returns calibrated 9-decile non-crossing forecasts (`.forecast`, `.quantiles`, `.certify_report`) |
| `client.krama_forecast(series, horizon=14, ...)` | **Krama** | Calibrated 9-decile uncertainty forecasting with `Certify-Forecast` |
| `client.industries.solve(problem_type, **payload)` | **Parama** | Dispatches directly to any of the 18 industry optimization engines with `Certify-Parama` and `Heal-IIS` |
| `client.portfolio_optimize(expected_returns, covariance_matrix, ...)` | **Parama** | Computation-only quantitative allocation, risk parity, and efficient frontier sweeps |
| `client.portfolio.solve_fast(expected_returns=..., factor_loadings=..., retain_workspace=True, ...)` | **Parama (FolioQuant)** | Low-latency factor QP solver with tenant-isolated retained workspaces, hard turnover mandates, and strict literal KKT verification |
| `client.portfolio.release_workspace(workspace_id)` | **Parama (FolioQuant)** | Explicitly release a tenant-owned retained structural workspace and reclaim memory |
| `client.portfolio.solve_dataframe(df, model="mean_variance" \| "cvar", ...)` | **Parama (FolioQuant)** | Horizon-consistent DataFrame ingestion preserving column order, annualized moments for MVO, and observation-horizon scenarios for CVaR |
| `client.valuation.cost_of_capital(...)` | **Parama (Valuation Suite)** | Bottom-up WACC, Hamada levered beta, synthetic credit rating, country risk premium, R&D & operating-lease capitalization |
| `client.valuation.intrinsic(model=..., ...)` | **Parama (Valuation Suite)** | Certified `fcff_dcf`, `fcfe_dcf`, `dividend_discount`, `excess_return_financial`, `apv`, and `sum_of_the_parts` intrinsic valuation |
| `client.valuation.real_options(...)` / `.relative(...)` / `.monte_carlo(...)` / `.implied_erp(...)` | **Parama (Valuation Suite)** | Black-Scholes real options with Greeks, fundamental & peer-regression multiples, safe-Rust correlated Monte Carlo DCF (up to 100k paths), and Implied ERP |
| `client.valuation.reverse_dcf(...)` / `.lifecycle(...)` | **Parama (Valuation Suite)** | Expectations-investing Reverse DCF market-implied revenue CAGR solver (`< 1e-12` price error) and corporate lifecycle stage & consistency auditor |
| `client.agents.get_tool_schemas(provider="openai" \| "anthropic" \| "gemini" \| "mcp")` | **Parama & Krama (AI Agents)** | Export native function-calling tool schemas + endpoint dispatch map for any autonomous AI agent framework |
| `client.agents.verify_and_repair(...)` | **Parama (AI-Agent Firewall)** | Sub-millisecond safe-Rust audit of any AI-proposed weights against budget, bounds, sectors, and hard turnover + KKT-certified optimal repair |
| `client.agents.valuation_to_portfolio(...)` | **Parama (Merkle Pipeline)** | Closed-loop certified FCFF DCF + Rust Monte Carlo DCF → uncertainty-shrunk alpha → KKT-certified portfolio with chained Merkle SHA-256 proof |
| `client.factors.catalog(...)` / `.scores(...)` | **Parama (Factor Library)** | 12-group, 72-base-factor, 3,480 addressable global equity items + safe AST DSL across all 8 representations (rankings, deciles, Barra exposures, joint country+sector neutral, Rank-Gauss) & Symmetric Löwdin orthogonalization |
| `client.factors.risk_model(...)` / `.alpha(...)` / `.screen(...)` | **Parama (Factor Library)** | Barra-style WLS + EWMA + Newey–West HAC + Eigenfactor-Adjusted + Hybrid Residual PCA risk models, multi-horizon IC decay, and Benjamini–Hochberg FDR + Deflated Sharpe Ratio (DSR) screening |
| `client.factors.monitor(...)` / `.index(...)` / `.pipeline(...)` | **Parama (Factor Library)** | Live Factor Crowding Index (0–100) & regime radar, KKT-certified Smart-Beta indices, and closed-loop Merkle-certified Factor-to-Portfolio optimization |
| `client.backtest.presets()` / `.run(...)` / `.framework(...)` | **Parama (Backtest OS)** | Safe-Rust event-driven OHLCV backtest (corporate actions, T+N settlement, POV partial fills, gap stops, FIFO tax lots, MFE/MAE, block bootstrap) and 5-stage KKT Algorithm Framework |
| `client.backtest.cpcv(...)` / `.capacity(...)` / `.stress(...)` | **Parama (Backtest OS)** | Purged & embargoed CPCV overfitting firewall (PBO & DSR), exact Almgren–Chriss AUM capacity sweep ($1M–$1B+), and 5-regime institutional stress replay |

---

## Direct HTTPS Endpoints

Every SDK method wraps a stateless HTTPS endpoint under `https://api.conicfolio.com/v1/`:

- **Krama:** `POST /v1/krama/forecast`, `/v1/krama/backtest`, `/v1/krama/reconcile`, `/v1/krama/monitor`
- **Parama (FolioQuant Core & Diagnostics):** `POST /v1/portfolio:solveFast` (JSON & CFPB v2 binary), `DELETE /v1/portfolio:workspace/{workspace_id}`, `POST /v1/portfolio:diagnostics`, `GET /v1/portfolio/observability`, `POST /v1/portfolio:optimize`, `/v1/portfolio:xray`, `/v1/portfolio:risk_parity:optimize`
- **Parama (Corporate & Asset Valuation Suite — 13 Models):** `POST /v1/valuation:cost_of_capital`, `/v1/valuation:intrinsic`, `/v1/valuation:real_options`, `/v1/valuation:relative`, `/v1/valuation:monte_carlo`, `/v1/valuation:reverse_dcf`
- **Parama (Global Quant Factor Library — 12 Groups, 3,480 Items + Safe AST DSL):** `GET /v1/factors/catalog`, `POST /v1/factors:scores`, `/v1/factors:risk_model`, `/v1/factors:alpha`, `/v1/factors:screen`, `/v1/factors:monitor`, `/v1/factors:index`, `/v1/factors:pipeline`
- **Parama & Krama (Universal AI-Agent Firewall & Tool Registry):** `GET /v1/agents/tools`, `POST /v1/portfolio:verify_and_repair`, `POST /v1/portfolio:valuation_to_portfolio`, `POST /mcp` (76 deduplicated MCP tools)
- **Parama (Institutional Event-Driven Backtest OS & CPCV):** `GET /v1/backtest/presets`, `POST /v1/backtest:run`, `/v1/backtest:framework`, `/v1/backtest:cpcv`, `/v1/backtest:capacity`, `/v1/backtest:stress`
- **Parama (Institutional Buy-Side & Wealth OS):** `POST /v1/portfolio:hedge_pod_os`, `/v1/portfolio:pe_credit_waterfall`, `/v1/portfolio:vc_preference_os`, `/v1/portfolio:amc_redemption_os`, `/v1/portfolio:wealth_entity_os`
- **Parama (18 Industry Verticals):** `POST /v1/grid/acopf:dispatch`, `/v1/routing/last-mile:dispatch`, `/v1/packing/cutting-stock:solve`, `/v1/scheduling/surgical-or:solve`, `/v1/scheduling/workforce:solve`, `/v1/pricing/markdown:optimize`, `/v1/pricing/media-mix:optimize`, `/v1/manufacturing/job-shop:schedule`

See all 36 working end-to-end BYOD examples in the **[Real-Data API Visual Gallery](gallery/index.md)**.
