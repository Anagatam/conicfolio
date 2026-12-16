# folioquant Cookbooks — Full Institutional Recipes

This cookbook collects copy-pasteable recipes for every major **folioquant** capability beyond the 6 core quickstart workflows shown on the website. All portfolio calculations are strictly deterministic computation (`caller_supplied_byod`), returning numeric solution vectors, risk decompositions, and independent mathematical certificates.

---

## 1. Lot-Level Tax-Loss Harvesting & 30-Day Wash-Sale MILP

Optimize tax-lot liquidation (`HIFO`/`SpecID`), short-term vs long-term capital-gains rates, hard 30-day wash-sale exclusions, and correlated substitute-group constraints while capping tracking error to `target_w`.

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    res = client.optimize_tax_harvest({
        "lot_asset": [0, 0, 1, 2],
        "lot_shares": [1200.0, 800.0, 1500.0, 900.0],
        "lot_basis": [145.0, 112.0, 88.0, 210.0],
        "lot_days": [190, 420, 95, 510],
        "prices": [118.0, 94.0, 185.0],
        "target_w": [0.35, 0.35, 0.30],
        "b_mat": b_loadings,
        "f_diag": f_factor_var_diag,
        "d_diag": idio_var_d,
        "spread_bps": [2.0, 2.5, 1.8],
        "lookback_30d_buy": [0, 0, 1],
        "sub_group": [1, 1, 0],
        "tau_st": 0.37,
        "tau_lt": 0.20,
        "max_active_dev": [0.05, 0.05, 0.05],
        "max_factor_dev": 0.02,
    })
    print("Tax alpha:", res.raw["tax_alpha"], "Violations:", res.raw["violations"])
```

---

## 2. Multi-Pod Central Risk Book (CRB) Internal Crossing

Aggregate proposed trades from multiple PM pods (`pod_trades`: shape `P x N`), maximize internal netting across offsetting orders, price residual `3/2` power-cone impact + factor hedging, and attribute exact dual costs back per PM pod.

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    crb = client.optimize_crb_crossing({
        "pod_trades": pod_trades_p_x_n,
        "b_mat": b_loadings,
        "f_mat": f_cov,
        "d_diag": idio_var_d,
        "spread": spread_vec,
        "kappa": kappa_vec,
        "sigma": vol_vec,
        "adv": adv_notional_vec,
        "crb_risk_aversion": 2.0,
        "max_crb_gross": 0.50,
    })
    print("Cross ratio:", crb.raw["cross_ratio"], "Pod attribution:", crb.raw["pod_cost_attribution"])
```

---

## 3. Multi-Period 3/2 Power-Cone & Obizhaeva–Wang Transient MPC

Schedule an execution trajectory across horizon `H` balancing expected alpha decay against permanent/temporary `3/2` power-cone market impact (`folio_impact_mpc_rust`) or Obizhaeva–Wang exponential book resilience (`FolioDynamic.transient_impact_mpc` locally).

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    mpc = client.optimize_rebalance_mpc({
        "alpha_traj": alpha_h_x_n,
        "b_mat": b_loadings,
        "f_mat": f_cov,
        "d_diag": idio_var_d,
        "w0": current_weights,
        "lb": w_lb,
        "ub": w_ub,
        "adv": adv_notional_vec,
        "spread": spread_vec,
        "kappa": kappa_vec,
        "sigma": vol_vec,
        "max_pov": 0.15,
        "risk_aversion": 2.0,
    })
    print("Day-1 weight vector:", mpc.weights)
```

---

## 4. Parametric Homotopy Frontier & Implicit KKT Sensitivities

Trace an entire 50-point constrained efficient frontier analytically in sub-millisecond time while computing exact KKT Jacobian sensitivities with respect to constraints and weights (`dl/dw`).

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    homotopy = client.optimize_homotopy_frontier({
        "b_mat": b_loadings,
        "f_mat": f_cov,
        "d_diag": idio_var_d,
        "mu": mu_vec,
        "lb": w_lb,
        "ub": w_ub,
        "lambda_min": 0.25,
        "lambda_max": 25.0,
        "n_points": 50,
    })
    print("Frontier points:", len(homotopy.raw["frontier"]))
```

---

## 5. Intraday Cached Warm-Start Handle (`< 100 us` Tick Re-Solve)

Pre-factor the Woodbury KKT system once at market open (`create_warmstart_session`), then stream updated intraday expected-return vectors (`update_warmstart_session`) without refactoring covariance.

```python
from conicfolio import ConicfolioClient

with ConicfolioClient(api_key="cf_live_your_api_key") as client:
    session = client.create_warmstart_session({
        "b_mat": b_loadings,
        "f_mat": f_cov,
        "d_diag": idio_var_d,
        "mu": initial_mu,
        "w0": initial_w,
        "lb": w_lb,
        "ub": w_ub,
        "risk_aversion": 2.0,
    })
    handle_id = session.raw["handle_id"]

    tick = client.update_warmstart_session({
        "handle_id": handle_id,
        "mu": updated_intraday_mu,
    })
    print("Updated weights:", tick.weights)
```

---

## 6. Large-Scale PDHG → Clarabel Crossover, Impact Calibrator & Data Hygiene

For high-dimensional quantitative research pipelines in Python (`conicfolio` module helpers):

```python
import numpy as np
from conicfolio.solutions.portfolio import FolioExecution, FolioRisk, FolioValidate

# A. Audit messy BYOD market returns before optimization (stale quotes, splits, NaNs)
hygiene = FolioValidate.audit_market_data(
    returns_mat=raw_returns_mat,
    adv_values=adv_notional_vec,
    sanitize=True,
)
clean_returns = hygiene["sanitized_returns"]

# B. Solve large-scale CVaR + L1 turnover via PDHG -> Active-Tail Clarabel Crossover
cvar_res = FolioRisk.pdhg_cvar_crossover(
    returns_mat=clean_returns,
    alpha=0.95,
    return_weight=0.5,
    w_min=0.0,
    w_max=0.20,
)

# C. Calibrate 3/2 temporary impact + Obizhaeva-Wang resilience from live execution fills
cal = FolioExecution.calibrate_impact(
    realized_slippage_bps=realized_slippage_bps,
    order_pov=order_participation,
    daily_vol_bps=daily_vol_bps,
    duration_frac=order_duration_days,
)
print("Calibrated kappa & R2:", cal["kappa_temp"], cal["r_squared"])
```

---

## 7. Multi-Stage SDDP & Zero-JSON Binary CSC Wire Protocol

* **Multi-Stage Stochastic Dual Dynamic Programming:** `client.portfolio_sddp(payload)` solves scenario-tree recourse across rebalance stages.
* **Zero-JSON Binary Sparse CSC (`application/octet-stream`):** `client.solve_binary_csc(c=..., P=..., A=..., b=..., cones=...)` eliminates JSON serialization overhead on high-frequency large matrices. See [Raw Math & Binary CSC](../api/raw-math.md).
