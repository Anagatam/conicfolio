# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""FolioQuant SDK Cookbook: Low-Latency solve_fast, Retained Workspaces & DataFrame Parity.

Run with:
    CONICFOLIO_API_KEY="cf_live_..." python3 examples/folioquant_solve_fast_and_workspaces.py
"""

from __future__ import annotations

import os

import numpy as np
import pandas as pd

from conicfolio import ConicfolioClient


def main() -> None:
    api_key = os.getenv("CONICFOLIO_API_KEY", "cf_live_your_api_key")
    client = ConicfolioClient(api_key=api_key)

    # 1. Retain a structural factor model workspace once (B, F, D, bounds, hard turnover cap)
    rng = np.random.default_rng(42)
    n_assets, n_factors = 250, 12
    b_loadings = rng.normal(0.0, 0.08, size=(n_assets, n_factors))
    f_cov = np.eye(n_factors) * 0.04
    d_specific = rng.uniform(0.15, 0.30, size=n_assets) ** 2
    mu_open = rng.normal(0.08, 0.02, size=n_assets)
    w_current = np.full(n_assets, 1.0 / n_assets)

    initial = client.portfolio.solve_fast(
        expected_returns=mu_open,
        factor_loadings=b_loadings,
        factor_covariance=f_cov,
        specific_variances=d_specific,
        current_weights=w_current,
        w_min=np.zeros(n_assets),
        w_max=np.full(n_assets, 0.05),
        max_turnover=0.10,
        risk_aversion=4.0,
        retain_workspace=True,
    )
    ws_id = initial["workspace_id"]
    print("Initial solve status:", initial["status"], "workspace_id:", ws_id)
    print("KKT verified:", initial["certify_kkt"]["verified"])

    # 2. Stream incremental forecast updates without resending B, F, D or overwriting retained mandates
    mu_intraday = mu_open + rng.normal(0.0, 0.002, size=n_assets)
    rebalance = client.portfolio.solve_fast(
        workspace_id=ws_id,
        expected_returns=mu_intraday,
    )
    w_new = np.asarray(rebalance["weights"], dtype=np.float64)
    realized_turnover = 0.5 * float(np.sum(np.abs(w_new - w_current)))
    print(f"Incremental rebalance: status={rebalance['status']}, turnover={realized_turnover:.4f}")

    # 3. Release retained structural workspace when finished
    released = client.portfolio.release_workspace(ws_id)
    print("Workspace released:", released)

    # 4. Horizon-consistent DataFrame solve (annualized moments for MVO, daily scenarios for CVaR)
    dates = pd.date_range("2025-01-02", periods=60, freq="B")
    prices = pd.DataFrame(
        100.0 * np.cumprod(1.0 + rng.normal(0.0004, 0.012, size=(60, 4)), axis=0),
        index=dates,
        columns=["ASSET_A", "ASSET_B", "ASSET_C", "ASSET_D"],
    )
    mvo_res = client.portfolio.solve_dataframe(
        prices, model="mean_variance", is_prices=True, parameters={"risk_aversion": 4.0}
    )
    cvar_res = client.portfolio.solve_dataframe(
        prices, model="cvar", is_prices=True, parameters={"alpha": 0.95}
    )
    print("MVO allocation:", mvo_res["allocation"])
    print("CVaR allocation:", cvar_res["allocation"])


if __name__ == "__main__":
    main()
