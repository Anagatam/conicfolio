# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Quantitative portfolio workflow using synthetic multi-factor benchmark data."""

import numpy as np

from conicfolio import load_market_data
from conicfolio.cookbook import (
    DistributionallyRobustPortfolio,
    EqualRiskContributionERC,
    FactorModelPortfolioSOCP,
)


def main() -> None:
    df = load_market_data(n_assets=10, n_sessions=252)
    returns = df.to_numpy(dtype=np.float64)
    cov = np.cov(returns, rowvar=False) * 252.0
    mu = np.mean(returns, axis=0) * 252.0

    # Equal Risk Contribution
    erc = EqualRiskContributionERC.solve_risk_parity(cov)
    print(f"ERC volatility: {erc['portfolio_volatility']:.4f}, max RC gap: {erc['max_rc_discrepancy']:.2e}")

    # Wasserstein-1 Distributionally Robust Portfolio
    dro = DistributionallyRobustPortfolio.optimize(returns, ambiguity_radius=0.01)
    print(f"DRO worst-case risk: {dro['worst_case_risk']:.6f}")

    # Sparse Factor Risk Model SOCP
    B = np.random.default_rng(7).normal(0.0, 0.12, size=(10, 3))
    Om = np.eye(3) * 0.04
    D = np.ones(10) * 0.01
    fac = FactorModelPortfolioSOCP.optimize(mu, B, Om, D, max_volatility=0.20)
    print(f"Factor SOCP return: {fac['expected_return']:.4f}")


if __name__ == "__main__":
    main()
