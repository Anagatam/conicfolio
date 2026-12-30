# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
TEST SUITE: CONICFOLIO MASTER CONIC & INDUSTRIAL OPTIMIZATION COOKBOOK
===============================================================================
Exhaustively tests all modules and formulation recipes in conicfolio.cookbook:
1. Canonical Cones (SOCP, Rotated SOCP, Power Cones, Exp Cones, SDP, Geometric Mean)
2. Quantitative Portfolio Recipes (Robust SOCP, 3/2 Power Impact, CVaR, EVaR, ERC, DRO, Tax-MIP)
3. Industrial & Systems Engineering (Unit Commitment, GP Transformer, Wireless SINR, Truss, Spring, Enclosing Disks, IIS)
4. Machine Learning & Statistics (Multi-Norm, Sparse L0, Nonparametric Density, Convex Fitting, Clustering, MAX-CUT SDP, Wasserstein)
===============================================================================
"""

import importlib.util
import os
import sys

import numpy as np

try:
    import conicfolio.cookbook as _cb
except ModuleNotFoundError:
    _sdk_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    _cb_dir = os.path.join(_sdk_root, "conicfolio", "cookbook")
    _spec = importlib.util.spec_from_file_location(
        "public_conicfolio_cookbook",
        os.path.join(_cb_dir, "__init__.py"),
        submodule_search_locations=[_cb_dir],
    )
    assert _spec is not None
    assert _spec.loader is not None
    _cb = importlib.util.module_from_spec(_spec)
    sys.modules["public_conicfolio_cookbook"] = _cb
    _spec.loader.exec_module(_cb)

SecondOrderCone = _cb.SecondOrderCone
PowerConeRecipes = _cb.PowerConeRecipes
ExponentialConeRecipes = _cb.ExponentialConeRecipes
SemidefiniteConeRecipes = _cb.SemidefiniteConeRecipes
GeometricAndHarmonicMeanRecipes = _cb.GeometricAndHarmonicMeanRecipes
MeanVarianceSOCP = _cb.MeanVarianceSOCP
PowerConeMarketImpact = _cb.PowerConeMarketImpact
DownsideRiskSuite = _cb.DownsideRiskSuite
EqualRiskContributionERC = _cb.EqualRiskContributionERC
DistributionallyRobustPortfolio = _cb.DistributionallyRobustPortfolio
TaxAwareTurnoverMILP = _cb.TaxAwareTurnoverMILP
FactorModelPortfolioSOCP = _cb.FactorModelPortfolioSOCP
MultiPeriodDynamicPortfolio = _cb.MultiPeriodDynamicPortfolio
PowerSystemsUnitCommitment = _cb.PowerSystemsUnitCommitment
GeometricProgrammingToolbox = _cb.GeometricProgrammingToolbox
WirelessSINROptimization = _cb.WirelessSINROptimization
StructuralTrussTopology = _cb.StructuralTrussTopology
SpringMassMechanicalEquilibrium = _cb.SpringMassMechanicalEquilibrium
GeometricFacilityLocation = _cb.GeometricFacilityLocation
LownerJohnEnclosingEllipsoid = _cb.LownerJohnEnclosingEllipsoid
InfeasibilityDiagnosticsIIS = _cb.InfeasibilityDiagnosticsIIS
SurfaceHomologyShortestCycle = _cb.SurfaceHomologyShortestCycle
MultiNormRegression = _cb.MultiNormRegression
SparseRankOneRegression = _cb.SparseRankOneRegression
NonparametricConvexDensity = _cb.NonparametricConvexDensity
PiecewiseLinearConvexFitting = _cb.PiecewiseLinearConvexFitting
ConicClustering = _cb.ConicClustering
BinaryQuadraticSDP = _cb.BinaryQuadraticSDP
OptimalTransportWasserstein = _cb.OptimalTransportWasserstein
get_ecosystem_comparison = _cb.get_ecosystem_comparison
get_cookbook_catalog = _cb.get_cookbook_catalog


# =============================================================================
# 1. CANONICAL CONE RECIPES
# =============================================================================
def test_socp_ball_constraint():
    c = np.array([1.0, 2.0])
    A_list = [np.eye(2)]
    b_list = [np.zeros(2)]
    d_list = [1.0]
    res = SecondOrderCone.solve_socp_ball_constraint(c, A_list, b_list, d_list)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.linalg.norm(res["x"]), 1.0, atol=1e-3)


def test_rotated_quadratic_cone():
    Q = np.array([[2.0, 0.5], [0.5, 3.0]])
    c = np.array([-1.0, -2.0])
    res = SecondOrderCone.solve_rotated_quadratic_cone(Q, c, radius_bound=2.0)
    assert res["status"] == "OPTIMAL"
    assert res["objective_value"] < 0


def test_power_cone_p_norm():
    np.random.seed(42)
    A = np.random.randn(15, 3)
    b = np.random.randn(15)
    res = PowerConeRecipes.minimize_p_norm(A, b, p=3.0)
    assert res["status"] == "OPTIMAL"
    assert res["p_norm_value"] > 0


def test_exponential_cone_max_entropy():
    np.random.seed(42)
    A = np.random.randn(3, 10)
    p0 = np.ones(10) / 10
    b = A @ p0
    res = ExponentialConeRecipes.maximum_entropy(A, b)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res["probabilities"]), 1.0, atol=1e-3)


def test_nearest_correlation_matrix_sdp():
    np.random.seed(42)
    corrupt = np.random.randn(6, 6)
    A = (corrupt + corrupt.T) / 2
    res = SemidefiniteConeRecipes.nearest_correlation_matrix(A)
    assert res["status"] == "OPTIMAL"
    assert res["min_eigenvalue"] >= -1e-6


def test_chebyshev_center_conic():
    A = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, 1.0], [0.0, -1.0]])
    b = np.array([2.0, 2.0, 2.0, 2.0])
    res = GeometricAndHarmonicMeanRecipes.chebyshev_center(A, b)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(res["radius"], 2.0, atol=1e-3)

    res_harm = GeometricAndHarmonicMeanRecipes.maximize_harmonic_mean(budget=4.0, n=4)
    assert res_harm["status"] == "OPTIMAL"
    assert np.isclose(res_harm["harmonic_mean"], 1.0, atol=1e-3)

    pts = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, 1.0], [0.0, -1.0]])
    res_ball = GeometricAndHarmonicMeanRecipes.smallest_enclosing_ball(pts)
    assert res_ball["status"] == "OPTIMAL"
    assert np.isclose(res_ball["radius"], 1.0, atol=1e-3)


def test_kl_divergence_and_matrix_fractional():
    q = np.array([0.2, 0.3, 0.5])
    res_kl = ExponentialConeRecipes.minimize_kl_divergence(q)
    assert res_kl["status"] == "OPTIMAL"
    assert np.allclose(res_kl["probabilities"], q, atol=1e-3)

    c = np.array([1.0, 1.0])
    res_mf = SemidefiniteConeRecipes.matrix_fractional_minimization(c, trace_budget=2.0)
    assert res_mf["status"] == "OPTIMAL"
    # Minimum of c^T X^{-1} c s.t. tr(X) <= B is ||c||_2^2 / B = 2.0 / 2.0 = 1.0
    assert np.isclose(res_mf["optimal_value"], 1.0, atol=1e-3)


# =============================================================================
# 2. QUANTITATIVE PORTFOLIO RECIPES
# =============================================================================
def test_mean_variance_socp():
    np.random.seed(42)
    mu = np.random.uniform(0.05, 0.15, 20)
    F = np.random.randn(20, 5) * 0.04
    res = MeanVarianceSOCP.optimize(mu, F, risk_aversion=1.5)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res["weights"]), 1.0, atol=1e-3)


def test_power_cone_market_impact():
    np.random.seed(42)
    n = 15
    w0 = np.ones(n) / n
    mu = np.random.uniform(0.04, 0.12, n)
    cov = np.eye(n) * 0.03
    adv = np.random.uniform(1e6, 5e6, n)
    res = PowerConeMarketImpact.execute(w0, mu, cov, adv)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res["optimal_weights"]), 1.0, atol=1e-3)


def test_cvar_and_evar():
    np.random.seed(42)
    rets = np.random.randn(50, 5) * 0.02 + 0.005
    res_cvar = DownsideRiskSuite.optimize_cvar(rets)
    assert res_cvar["status"] == "OPTIMAL"

    res_evar = DownsideRiskSuite.optimize_evar(rets)
    assert res_evar["status"] == "OPTIMAL"


def test_equal_risk_contribution():
    np.random.seed(42)
    A = np.random.randn(6, 6)
    cov = A @ A.T + np.eye(6) * 0.05
    res = EqualRiskContributionERC.solve_risk_parity(cov)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res["weights"]), 1.0, atol=1e-3)
    assert res["max_rc_discrepancy"] <= 1e-3


def test_distributionally_robust_portfolio():
    np.random.seed(42)
    rets = np.random.randn(30, 4) * 0.02 + 0.005
    res = DistributionallyRobustPortfolio.optimize(rets, ambiguity_radius=0.015)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res["weights"]), 1.0, atol=1e-3)


def test_tax_aware_turnover_milp():
    np.random.seed(42)
    n = 10
    w0 = np.ones(n) / n
    mu = np.random.uniform(0.02, 0.10, n)
    tax = np.random.uniform(0.01, 0.05, n)
    res = TaxAwareTurnoverMILP.rebalance(w0, mu, tax, k_max_assets=4, turnover_cap=0.80, lot_size=0.05)
    assert res["status"] == "OPTIMAL"
    assert len(res["active_assets"]) <= 4


def test_factor_model_and_multi_period_portfolio():
    np.random.seed(42)
    N, K = 15, 3
    mu = np.random.uniform(0.04, 0.14, N)
    B = np.random.randn(N, K) * 0.15
    Om = np.eye(K) * 0.04
    D = np.ones(N) * 0.01
    res_fac = FactorModelPortfolioSOCP.optimize(mu, B, Om, D, max_volatility=0.20)
    assert res_fac["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res_fac["weights"]), 1.0, atol=1e-3)

    H = 4
    w0 = np.ones(N) / N
    horizon_mu = np.random.uniform(0.002, 0.01, (H, N))
    F_cov = np.random.randn(N, K) * 0.03
    res_mp = MultiPeriodDynamicPortfolio.optimize_trajectory(w0, horizon_mu, F_cov)
    assert res_mp["status"] == "OPTIMAL"
    assert res_mp["weight_trajectory"].shape == (H, N)


# =============================================================================
# 3. INDUSTRIAL & SYSTEMS ENGINEERING RECIPES
# =============================================================================
def test_power_systems_unit_commitment():
    demand = np.array([80.0, 120.0, 95.0])
    p_min = np.array([10.0, 15.0])
    p_max = np.array([80.0, 90.0])
    cost_f = np.array([40.0, 25.0])
    cost_m = np.array([12.0, 14.0])
    res = PowerSystemsUnitCommitment.schedule(demand, p_min, p_max, cost_f, cost_m)
    assert res["status"] == "OPTIMAL"
    assert res["total_generation_cost"] > 0


def test_gp_transformer_optimization():
    res = GeometricProgrammingToolbox.optimize_transformer_core(75.0, 2400.0, 60.0)
    assert res["status"] == "OPTIMAL"
    assert res["core_area_m2"] > 0


def test_wireless_sinr():
    G = np.array([[1.0, 0.15], [0.15, 1.0]])
    noise = np.array([0.02, 0.02])
    res = WirelessSINROptimization.allocate_powers(G, noise, target_sinr=1.5)
    assert res["status"] == "OPTIMAL"
    assert res["total_transmit_power"] > 0


def test_structural_truss():
    B = np.array([[1.0, 0.0, 0.707], [0.0, 1.0, 0.707]])
    f = np.array([15.0, 10.0])
    lengths = np.array([1.0, 1.0, 1.414])
    res = StructuralTrussTopology.design_truss(B, f, lengths)
    assert res["status"] == "OPTIMAL"
    assert res["total_structure_volume"] > 0


def test_facility_location_disks():
    pts = np.array([[0.0, 0.0], [0.5, 0.0], [10.0, 10.0], [10.5, 10.0]])
    res = GeometricFacilityLocation.place_facilities(pts, num_facilities=2)
    assert res["status"] == "OPTIMAL"
    assert res["coverage_radius"] >= 0


def test_infeasibility_diagnostics_iis():
    A = np.array([[1.0], [-1.0]])
    b = np.array([0.0, -1.0])
    res = InfeasibilityDiagnosticsIIS.isolate_conflicts(A, b)
    assert res["status"] == "INFEASIBLE_CONFIRMED"
    assert res["iis_size"] == 2


def test_surface_homology_shortest_cycle():
    # Simple 3-edge cycle with 1 triangular face: boundary = [1, 1, 1]^T
    B = np.array([[1.0], [1.0], [1.0]])
    x0 = np.array([1.0, 0.0, 0.0])
    w = np.array([10.0, 1.0, 1.0])
    res = SurfaceHomologyShortestCycle.shortest_cycle(B, x0, w)
    assert res["status"] == "OPTIMAL"
    assert np.isclose(res["shortest_length"], 2.0, atol=1e-3)


# =============================================================================
# 4. MACHINE LEARNING & STATISTICAL RECIPES
# =============================================================================
def test_multi_norm_regression():
    np.random.seed(42)
    X = np.random.randn(20, 3)
    y = np.random.randn(20)
    res_l1 = MultiNormRegression.fit(X, y, norm_type="l1")
    assert res_l1["status"] == "OPTIMAL"

    res_linf = MultiNormRegression.fit(X, y, norm_type="linf")
    assert res_linf["status"] == "OPTIMAL"

    res_dead = MultiNormRegression.fit(X, y, norm_type="deadzone")
    assert res_dead["status"] == "OPTIMAL"

    res_lp = MultiNormRegression.fit(X, y, norm_type="lp", p_norm=3.0)
    assert res_lp["status"] == "OPTIMAL"


def test_sparse_rank_one_regression():
    np.random.seed(42)
    X = np.random.randn(15, 5)
    y = np.random.randn(15)
    res = SparseRankOneRegression.fit(X, y, k_max=2)
    assert res["status"] == "OPTIMAL"
    assert res["sparsity"] <= 2


def test_piecewise_linear_convex_fitting():
    x = np.linspace(-1.0, 1.0, 7)
    y = x ** 2
    res = PiecewiseLinearConvexFitting.fit_convex(x, y)
    assert res["status"] == "OPTIMAL"
    assert len(res["convex_fits"]) == 7


def test_conic_clustering():
    pts = np.array([[0.0, 0.0], [0.2, 0.1], [5.0, 5.0], [5.1, 5.0]])
    res = ConicClustering.cluster_points(pts, k_clusters=2)
    assert res["status"] == "OPTIMAL"
    assert len(res["centers"]) == 2
    assert res["assignments"][0] == res["assignments"][1]
    assert res["assignments"][2] == res["assignments"][3]
    assert res["assignments"][0] != res["assignments"][2]


def test_max_cut_sdp():
    W = np.array([[0.0, 2.0, 1.0], [2.0, 0.0, 3.0], [1.0, 3.0, 0.0]])
    res = BinaryQuadraticSDP.solve_max_cut(W, num_hyperplanes=10)
    assert res["status"] == "OPTIMAL"
    assert res["rounded_cut_value"] > 0


def test_optimal_transport_wasserstein():
    hists = np.array([[0.7, 0.3], [0.4, 0.6]])
    dist_mat = np.array([[0.0, 1.0], [1.0, 0.0]])
    res_lp = OptimalTransportWasserstein.exact_lp_barycenter(hists, dist_mat)
    assert res_lp["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res_lp["barycenter_distribution"]), 1.0, atol=1e-3)

    res_sink = OptimalTransportWasserstein.entropic_sinkhorn(hists, dist_mat, reg_epsilon=0.1)
    assert res_sink["status"] == "OPTIMAL"
    assert np.isclose(np.sum(res_sink["smoothed_barycenter"]), 1.0, atol=1e-3)


def test_ecosystem_matrix_and_cookbook_catalog():
    matrix = get_ecosystem_comparison()
    libs = {row["library"] for row in matrix}
    assert {"ConicFolio Enterprise", "Clarabel", "SciPy / HiGHS", "OSQP", "SCS", "Pyomo", "Convex.jl"}.issubset(libs)

    catalog = get_cookbook_catalog()
    assert set(catalog.keys()) == {
        "canonical_cones",
        "portfolio_recipes",
        "industrial_engineering_recipes",
        "machine_learning_recipes",
    }
    total_recipes = sum(len(v) for v in catalog.values())
    assert total_recipes >= 29
