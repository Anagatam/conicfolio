# FolioQuant — Institutional Buy-Side Finance Solution

**`FolioQuant`** is `conicfolio`'s dedicated buy-side finance solution—built on top of our three core products (**`Krama`** for forecasting & regime cones, **`Sankhya`** for volatility, factor & causal inference, and **`Parama`** for certified mathematical optimization)—serving **Mutual Funds & AMCs, ETF Issuers, Hedge Funds, Private Equity & Private Credit, Venture Capital, and Family Offices & Endowments** through `https://api.conicfolio.com` and `pip install conicfolio`.

> **Computation-Only Notice:** All `folioquant` endpoints perform deterministic mathematical optimization and quantitative computation exclusively on caller-supplied BYOD inputs. `conicfolio` does not provide investment, financial, legal, or tax advice.

---

## Live Institutional Endpoints & Measured Benchmarks

Every endpoint returns independently verified primal constraint residuals, deterministic SHA-256 audit receipts, and structured `Heal-IIS` conflict reports when mandate rules collide.

| Buy-Side Segment | Live Endpoint (`POST`) | Python SDK Method | Measured Speed & Proof |
| :--- | :--- | :--- | :--- |
| **Mutual Funds & AMCs** | `/v1/portfolio:index_tracking` | `client.portfolio_index_tracking(...)` | `N=500` in **12.2 ms** (`54×` vs SLSQP at `N=100`); buy-only SIP inflows, SEBI MF/PMS/AIF caps, ADV bounds |
| **Debt & Target-Maturity Funds** | `/v1/portfolio:fixed_income` | `client.portfolio_fixed_income(...)` | `N=500` in **77.3 ms** (`257.8×` vs SLSQP); YTM, DTS, KRD curve matching, AAA/Sov & 10% liquid floor |
| **SEBI Fund Liquidity & Risk** | `/v1/portfolio:liquidity_stress` | `client.portfolio_liquidity_stress(...)` | `N=2,000` in **0.55 ms**; 25% & 50% days-to-liquidate, 5 buckets, pro-rata vs waterfall swing pricing |
| **Attribution & Active Risk** | `/v1/portfolio:attribution` | `client.portfolio_attribution(...)` | `T=24, N=500` in **0.06 ms**; Carino-linked Brinson–Fachler (`<1e-11 bps` residual) + factor/specific MCTE |
| **Dynamic Volatility Risk** | `/v1/portfolio:dcc_garch` | `client.portfolio_dcc_garch(...)` | `T=252, N=200` in **13.1 ms**; asymmetric GJR-GARCH(1,1) + DCC(1,1) regime-responsive SPD covariance |
| **ETF Issuers & AP Desks** | `/v1/portfolio:etf_basket` | `client.portfolio_etf_basket(...)` | `N=500` in **0.097 ms**; exact integer-lot custom baskets + tax-free in-kind gain purge ("heartbeat") |
| **Hedge Funds (Multi-Pod / L/S)** | `/v1/portfolio:multi_prime` | `client.portfolio_multi_prime(...)` | `500 pos × 4 PBs` in **406 ms**; borrow/spread minimization with sector cross-margin netting & locates |
| **Private Equity & Private Credit** | `/v1/portfolio:pe_pacing` | `client.portfolio_pe_pacing(...)` | `10Y × 4 strategies` in **1.58 ms**; J-curve pacing, denominator-effect caps, Geltner desmoothing, PME & waterfall |
| **Venture Capital** | `/v1/portfolio:vc_reserves` | `client.portfolio_vc_reserves(...)` | `48,000` power-law funds in **5.64 ms**; optimal deal count & reserve ratio + live pro-rata allocation MILP |
| **Family Offices & Endowments** | `/v1/portfolio:family_office` | `client.portfolio_family_office(...)` | `4 entities × 15 assets` + `2,000×30Y` MC in **6.63 ms**; multi-entity tax-location alpha, founder collar & survival |

---

## Copy-Paste Institutional SDK Recipes

```python
from conicfolio import ConicFolioClient

client = ConicFolioClient(api_key="cf_live_your_api_key")

# 1) Mutual Fund / AMC: SEBI Debt Fund Ladder (YTM + KRD + AAA>=80% + Liquid>=10%)
debt = client.portfolio_fixed_income({
    "yield_to_maturity": [0.071, 0.073, 0.077, 0.079, 0.086],
    "modified_durations": [1.5, 3.2, 2.8, 4.1, 3.5],
    "is_aaa_or_sov": [True, True, True, True, False],
    "is_liquid": [True, True, False, False, False],
    "w_max": [0.25, 0.25, 0.10, 0.10, 0.08],
    "min_duration": 2.0,
    "max_duration": 3.5,
    "min_aaa_sov": 0.80,
    "min_liquid_buffer": 0.10,
})

# 2) AMC / ETF Issuer: Custom In-Kind Redemption Basket (Exact 10-Share Lots)
basket = client.portfolio_etf_basket({
    "operation": "redemption",
    "current_shares": [40000, 35000, 30000, 25000],
    "prices": [120.0, 85.0, 210.0, 64.0],
    "benchmark_weights": [0.28, 0.22, 0.35, 0.15],
    "cost_basis": [55.0, 80.0, 110.0, 60.0],
    "lot_sizes": [10, 10, 10, 10],
    "basket_notional": 1_500_000.0,
    "tax_purge_weight": 0.8,
})

# 3) Private Equity & Private Credit: 10-Year J-Curve Pacing + Denominator-Effect Cap
pe = client.portfolio_pe_pacing({
    "horizon_years": 10,
    "initial_total_nav": 1_000_000_000.0,
    "target_private_alloc": 0.25,
    "max_stressed_private_alloc": 0.34,
    "public_crash_shock": 0.35,
})

# 4) Venture Capital: Power-Law Fund Construction + Pro-Rata Reserve Allocation
vc = client.portfolio_vc_reserves({
    "fund_size": 100_000_000.0,
    "target_moic": 3.0,
    "n_deals_grid": [20, 35, 50],
    "reserve_ratio_grid": [0.35, 0.45, 0.55],
    "remaining_reserves": 8_000_000.0,
    "live_companies": [
        {"name": "AlphaAI", "pro_rata_check": 3_000_000.0, "super_pro_rata_check": 5_000_000.0,
         "expected_exit_multiple": 9.0, "graduation_prob": 0.65},
        {"name": "StalledCo", "pro_rata_check": 2_500_000.0,
         "expected_exit_multiple": 1.3, "graduation_prob": 0.30},
    ],
})

# 5) Family Office: Multi-Entity Asset Location + Spending Survival
fo = client.portfolio_family_office({
    "entities": [
        {"name": "TaxableIndividual", "capital": 60_000_000.0, "income_tax_rate": 0.39, "cap_gains_tax_rate": 0.20, "can_hold_illiquid": True},
        {"name": "Foundation", "capital": 15_000_000.0, "income_tax_rate": 0.0, "cap_gains_tax_rate": 0.0, "can_hold_illiquid": False},
    ],
    "expected_returns": [0.095, 0.105, 0.065, 0.045],
    "yield_shares": [0.15, 0.90, 0.95, 1.00],
    "is_illiquid": [False, True, False, False],
    "is_liquid_cash": [False, False, False, True],
    "cov_matrix": [
        [0.0256, 0.008, 0.001, 0.0],
        [0.008, 0.010, 0.002, 0.0],
        [0.001, 0.002, 0.0025, 0.0001],
        [0.0, 0.0, 0.0001, 0.0001],
    ],
    "annual_spending_rate": 0.035,
    "horizon_years": 20,
})
```
