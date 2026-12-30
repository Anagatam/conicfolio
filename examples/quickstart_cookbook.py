# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Quickstart demonstrating ConicFolio Cookbook conic formulations."""

import numpy as np

from conicfolio.cookbook import (
    BinaryQuadraticSDP,
    DownsideRiskSuite,
    EqualRiskContributionERC,
    PowerConeMarketImpact,
    SecondOrderCone,
)


def main() -> None:
    np.random.seed(42)

    # 1. Rotated SOCP Quadratic Optimization
    Q = np.array([[2.0, 0.5], [0.5, 3.0]])
    c = np.array([-1.0, -2.0])
    socp_res = SecondOrderCone.solve_rotated_quadratic_cone(Q, c, radius_bound=2.0)
    print(f"[Rotated SOCP] status={socp_res['status']}, obj={socp_res['objective_value']:.6f}")

    # 2. 3/2 Power Cone Portfolio Execution
    n = 12
    w0 = np.ones(n) / n
    mu = np.random.uniform(0.04, 0.14, n)
    cov = np.eye(n) * 0.03
    adv = np.random.uniform(1e6, 5e6, n)
    impact_res = PowerConeMarketImpact.execute(w0, mu, cov, adv)
    print(f"[PowerCone 3/2] status={impact_res['status']}, turnover={impact_res['turnover']:.4f}")

    # 3. Coherent EVaR via Exponential Cone
    rets = np.random.randn(60, 5) * 0.02 + 0.004
    evar_res = DownsideRiskSuite.optimize_evar(rets, alpha_confidence=0.95)
    print(f"[ExpCone EVaR] status={evar_res['status']}, evar={evar_res['evar_metric']:.6f}")

    # 4. Exact Spinu Risk Parity
    erc_res = EqualRiskContributionERC.solve_risk_parity(cov[:5, :5])
    print(f"[Risk Parity] status={erc_res['status']}, max_rc_gap={erc_res['max_rc_discrepancy']:.2e}")

    # 5. MAX-CUT SDP + Goemans-Williamson Rounding
    W = np.array([[0.0, 2.0, 1.0], [2.0, 0.0, 3.0], [1.0, 3.0, 0.0]])
    mc_res = BinaryQuadraticSDP.solve_max_cut(W, num_hyperplanes=25)
    print(f"[MAX-CUT SDP] bound={mc_res['sdp_relaxed_upper_bound']:.4f}, cut={mc_res['rounded_cut_value']:.4f}")


if __name__ == "__main__":
    main()
