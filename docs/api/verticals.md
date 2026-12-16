# All 18 Production Industry Verticals & `folioquant` v6.1 Suite

Send domain JSON directly to any of `conicfolio`'s 18 specialized vertical models—from `folioquant` for quantitative finance to `gridpulse`, `swiftroute`, `flownet`, and `packcube`—with no manual matrix canonicalization required.

> **BYOD & Client-Side Market Connectors:** Bring your own OHLCV, returns, or factor matrices—or connect your own licensed data provider key (`polygon`, `tiingo`, `alpaca`, `databento` via `X-Market-Data-Key`, processed strictly in request-scoped memory and never stored). `conicfolio` is a deterministic mathematical optimization API. It does not redistribute licensed market data and does not provide investment, financial, or trading advice.

---

## `folioquant` v6.1 Institutional Portfolio API (`POST`)

| Endpoint | Engine / Math Class | Minimum Tier |
|---|---|---|
| `/v1/portfolio:optimize` | Markowitz QP, 3/2 Power Cone impact, DRO CVaR, Risk Parity, Long-Short PB, Multi-Asset Overlay, Gelbrich DRO, Conic-NCO, Derivatives Hedge | Free Sandbox (Frontier/Institutional modes per tier) |
| `/v1/portfolio:exact_miqp` | Parallel Rust B&B exact cardinality + semi-continuous + sector + wash-sale MIQP with pure-NumPy dual-tree proof | Free (`N<=50`), Builder (`N<=400`), Pro (`N<=2k`), Scale (`N<=10k`) |
| `/v1/portfolio:exact_misocp` | Exact cardinality + 3/2-power market impact, Rockafellar-Uryasev CVaR cuts & tax-lot harvesting | Builder+ |
| `/v1/portfolio:analyze` | Strict BYOD OHLCV / returns / factor inputs (or per-request `X-Market-Data-Key`), RMT factor model, Exact MIQP/MISOCP, integer blotter & walk-forward OOS | Free (`N<=50`), Builder+ |
| `/v1/portfolio:max_sharpe` | Exact Charnes-Cooper Max-Sharpe & Max-CVaR-Sharpe (single conic solve) | Free Sandbox |
| `/v1/portfolio:kelly` | Exact Fractional Kelly log-growth (`ExponentialConeT`) | Builder+ |
| `/v1/portfolio:cdar` | Exact Chekhlov-Uryasev-Zabarankin peak-to-trough CDaR | Builder+ |
| `/v1/portfolio:execute_schedule` | Parallel Almgren-Chriss intraday slicing schedule | Builder+ |
| `/v1/portfolio:capacity_curve` | Parallel Rayon AUM capacity & alpha-decay sweeper | Pro+ |
| `/v1/portfolio:multi_period` | Linear-time $O(T N k)$ coupled multi-period MPC execution | Pro+ |
| `/v1/portfolio:implicit_grad` | Exact implicit KKT Vector-Jacobian Product ($\partial L / \partial \mu$) | Pro+ |
| `/v1/portfolio:batch_rebalance` | Shared-factor multi-account direct indexing (up to 1k accts Pro / 10k Scale, `octet-stream` on Scale) | Pro+ |
| `/v1/portfolio:batch_rebalance_and_cross` | 10,000-account rebalance + midpoint internal order crossing + street block netting | Scale+ |
| `/v1/portfolio:central_risk_book` | Multi-pod Central Risk Book warehousing + 3/2-power street impact | Scale+ |
| `/v1/portfolio:cvar:optimize` | Active-tail Kelley cutting-plane CVaR, Exponential-Cone EVaR & Wasserstein-1 DRO | Builder+ |
| `/v1/portfolio:rebalance:multi_period` | H-period MPC with exact 3/2 Power-Cone market impact & POV caps | Pro+ |
| `/v1/portfolio:crb:cross` | Multi-PM CRB internal crossing + liquid ETF/futures hedge + dual attribution | Scale+ |
| `/v1/portfolio:tax_harvest:optimize` | Lot-level tax-loss harvesting + hard 30-day wash-sale & substitute-group MILP | Builder+ |
| `/v1/portfolio:execution:optimize` | Round-lot integer shares, 3-tier HTB borrow, 130/30 neutrality & stress margin MIQP | Pro+ |
| `/v1/portfolio:regime_dro:optimize` | Multi-regime switching minimax SOCP & Delage-Ye moment-ambiguity DRO | Builder+ |
| `/v1/portfolio:risk_parity:optimize` | Spinu CCD general risk budgeting, HRP-Schur & Marchenko-Pastur RMT denoising | Free Sandbox |
| `/v1/portfolio:frontier:homotopy` | Parametric critical-line active-set homotopy frontier & implicit KKT VJP | Pro+ |
| `/v1/portfolio/warmstart:create`, `:update` | Pre-factored intraday active-set polish session cache (`69.8 us` median tick) | Pro+ |

---

## Complete 18-Vertical Endpoint Directory

| # | Industry Vertical | Endpoint (`POST`) | Math Class |
|---:|---|---|---|
| 01 | Quantitative Finance | `/v1/portfolio:optimize` | QP · SOCP · 3/2 Power · Exact MIQP/MISOCP |
| 02 | Power & Energy Grids | `/v1/grid/acopf:dispatch` | SOCP (Jabr) · Sparse LP |
| 03 | Supply Chain Inventory | `/v1/supply-chain/inventory:optimize` | Two-Stage Stochastic LP |
| 04 | Last-Mile Fleet Routing | `/v1/routing/last-mile:dispatch` | EDF Batching · VRPTW |
| 05 | Workforce Rostering | `/v1/scheduling/workforce:solve` | Constraint Programming |
| 06 | Manufacturing Job Shop | `/v1/manufacturing/job-shop:schedule` | Flexible Job-Shop CP |
| 07 | Warehousing 3D Packing | `/v1/packing/container-3d:solve` | Extreme-Point 3D · 2D Cut |
| 08 | Dynamic Markdown Pricing | `/v1/pricing/markdown:optimize` | Exact Global Elasticity NLP |
| 09 | Airlines & Aviation IROPS | `/v1/networks/aviation:allocate` | Second-Order Cone |
| 10 | Aerospace & SatCom | `/v1/networks/space:allocate` | Second-Order Cone |
| 11 | Telecom & 5G Slicing | `/v1/networks/telecom:allocate` | Second-Order Cone |
| 12 | Clinical OR Scheduling | `/v1/scheduling/surgical-or:solve` | Constraint Programming |
| 13 | Cloud Compute Bin-Packing | `/v1/compute/gpu-packing:solve` | Sparse MILP |
| 14 | Oil, Gas & Blending | `/v1/process/blending:solve` | Sparse LP · Conic |
| 15 | EV Fleet Charging Routes | `/v1/routing/ev-fleet:optimize` | EV Routing · CC-CV SoC |
| 16 | Media Mix Modeling | `/v1/pricing/media-mix:optimize` | Exponential Cone |
| 17 | Food, Beverage & Cold Chain | `/v1/food/coldchain:optimize`, `/v1/food/recipe:blend`, `/v1/food/route:optimize`, `/v1/food/schedule:optimize` (legacy alias `/v1/supply-chain/cold-chain:optimize`) | Cohort MILP+CVaR · Clarabel SOCP · Multi-Zone VRP · CP-SAT CIP |
| 18 | Municipal Public Transit | `/v1/scheduling/transit:solve` | Constraint Programming |

---

## Sample Payloads

=== "Exact Cardinality MIQP (`v6.1.0`)"

    ```json
    {
      "universe": ["AAPL", "MSFT", "NVDA", "JNJ", "KO", "XOM"],
      "expected_returns": [0.14, 0.13, 0.21, 0.08, 0.07, 0.09],
      "covariance_matrix": [
        [0.050, 0.025, 0.032, 0.008, 0.006, 0.010],
        [0.025, 0.045, 0.030, 0.007, 0.005, 0.009],
        [0.032, 0.030, 0.120, 0.005, 0.004, 0.011],
        [0.008, 0.007, 0.005, 0.022, 0.010, 0.007],
        [0.006, 0.005, 0.004, 0.010, 0.018, 0.006],
        [0.010, 0.009, 0.011, 0.007, 0.006, 0.048]
      ],
      "w_min": 0.05,
      "w_max": 0.40,
      "k_min": 3,
      "k_max": 4,
      "gamma": 2.0
    }
    ```

=== "Clinical OR (`#12`)"

    ```json
    {
      "rooms": ["OR_ALPHA", "OR_BETA"],
      "turnover_minutes": 25,
      "cases": [
        { "id": "CASE_CARDIAC_01", "duration_min": 140 },
        { "id": "CASE_ORTHO_02", "duration_min": 95 },
        { "id": "CASE_TRAUMA_STAT", "duration_min": 110 }
      ]
    }
    ```

=== "Dynamic Pricing (`#08`)"

    ```json
    {
      "skus": [
        { "sku": "SYN-COAT-01", "base_price": 120, "unit_cost": 42, "base_demand": 250, "elasticity": -1.9, "inventory": 280 },
        { "sku": "SYN-SHOE-09", "base_price": 95, "unit_cost": 34, "base_demand": 400, "elasticity": -2.1, "inventory": 450 }
      ]
    }
    ```

=== "Media Mix (`#16`)"

    ```json
    {
      "total_budget": 250000.0,
      "channels": [
        { "id": "SEARCH", "alpha": 420.0, "beta": 35000.0, "min_spend": 20000.0, "max_spend": 140000.0 },
        { "id": "SOCIAL", "alpha": 310.0, "beta": 28000.0, "min_spend": 15000.0, "max_spend": 110000.0 }
      ]
    }
    ```

=== "Food, Beverage & Cold Chain (`#17`)"

    All 4 endpoints verify constraints via pure-NumPy `Certify-Food` + `Heal-IIS`:

    - `POST /v1/food/coldchain:optimize` (`FlowNet-ColdChain` age-cohort MILP, FEFO, markdowns, donations, stochastic CVaR, MGA alternatives)
    - `POST /v1/food/recipe:blend` (`ChemBlend-Recipe` allergen-safe MILP + Clarabel SOCP chance-constrained lot blending)
    - `POST /v1/food/route:optimize` (`FlowNet-ColdChain Route` multi-compartment VRP with exponential freshness decay, cooling energy & CO2)
    - `POST /v1/food/schedule:optimize` (`FoodLine-Schedule` CP-SAT asymmetric allergen CIP washdown & WIP hold-time scheduling)

    ```json
    {
      "horizon_days": 5,
      "fefo_mode": "priority",
      "generate_alternatives": true,
      "zone_capacities": { "frozen": 120, "chilled": 200, "ambient": 250 },
      "skus": [
        {
          "sku_id": "GREEK-YOGURT-1L",
          "zone": "chilled",
          "shelf_life_days": 4,
          "demand_by_day": [30, 35, 40, 35, 30],
          "unit_purchase_cost": 2.4,
          "selling_price": 5.5,
          "holding_cost_per_day": 0.12,
          "stockout_penalty": 9.0,
          "disposal_cost": 0.8,
          "weight_kg": 1.0,
          "markdown_window_days": 1,
          "markdown_price": 3.4,
          "markdown_demand_uplift": 10.0
        }
      ]
    }
    ```
