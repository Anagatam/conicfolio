# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO OPTIMIZATION ECOSYSTEM MATRIX & COOKBOOK CATALOG
===============================================================================
Structured capability comparison across major open-source optimization libraries
and algebraic modeling frameworks (Clarabel, SciPy/HiGHS, OSQP, SCS, ECOS,
CVXPY, Pyomo, Convex.jl) paired with ConicFolio's unified cookbook registry.
===============================================================================
"""

from typing import Any, Dict, List

LIBRARY_CAPABILITY_MATRIX: List[Dict[str, Any]] = [
    {
        "library": "ConicFolio Enterprise",
        "language": "Python / Rust / C++ Backend",
        "algorithm_class": "Homogeneous Primal-Dual Conic IPM + B&B + ADMM",
        "cones_and_domains": [
            "LP", "QP", "SOCP", "Rotated-SOCP", "3D Power Cone",
            "Generalized n-D Power Cone", "Exponential Cone", "PSD / LMI",
            "MILP", "MISOCP", "MISDP", "Disjunctive (DJC)",
        ],
        "portfolio_and_dro_natives": True,
        "iis_and_sensitivity": True,
        "notes": "Unified conic modeling cookbook, algebraic modeling layer, and scalable backend API.",
    },
    {
        "library": "Clarabel",
        "language": "Rust / Python / Julia",
        "algorithm_class": "Homogeneous Interior-Point (Chordal SDP)",
        "cones_and_domains": ["LP", "QP", "SOCP", "Power Cone", "Exponential Cone", "PSD"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Native non-symmetric Power & Exponential cones with quadratic objective support.",
    },
    {
        "library": "SciPy / HiGHS",
        "language": "C++ / Python",
        "algorithm_class": "Dual Simplex / IPM / Branch-and-Cut",
        "cones_and_domains": ["LP", "QP (continuous)", "MILP"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "High-throughput simplex & MILP solver; lacks native SOCP, Exp, Power, or SDP cones.",
    },
    {
        "library": "OSQP",
        "language": "C / Python",
        "algorithm_class": "First-Order ADMM Operator Splitting",
        "cones_and_domains": ["LP", "QP"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Fast warm-starting for box-constrained QPs; no nonlinear cones or integer variables.",
    },
    {
        "library": "SCS",
        "language": "C / Python",
        "algorithm_class": "Homogeneous Self-Dual ADMM Splitting",
        "cones_and_domains": ["LP", "QP", "SOCP", "Power Cone", "Exponential Cone", "PSD"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Broad cone coverage via operator splitting; slower high-accuracy convergence than IPM.",
    },
    {
        "library": "ECOS",
        "language": "C / Python",
        "algorithm_class": "Embedded Primal-Dual Interior-Point",
        "cones_and_domains": ["LP", "SOCP", "Exponential Cone"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Lightweight embedded SOCP/Exp solver; no Power Cone or SDP support.",
    },
    {
        "library": "CVXPY",
        "language": "Python (Modeling DSL)",
        "algorithm_class": "Disciplined Convex Programming (DCP) Canonicalizer",
        "cones_and_domains": ["LP", "QP", "SOCP", "Power", "Exp", "PSD (via external solvers)"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Algebraic canonicalization frontend routing to Clarabel, HiGHS, SCS, or OSQP.",
    },
    {
        "library": "Pyomo",
        "language": "Python (Modeling DSL)",
        "algorithm_class": "General Algebraic & MINLP Modeling",
        "cones_and_domains": ["LP", "QP", "MILP", "NLP", "MINLP", "Disjunctive (GDP)"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Strong generalized disjunctive programming; nonlinear problems rely on local NLP solvers.",
    },
    {
        "library": "Convex.jl",
        "language": "Julia (Modeling DSL)",
        "algorithm_class": "Disciplined Convex Programming over MathOptInterface",
        "cones_and_domains": ["LP", "SOCP", "Exponential Cone", "PSD"],
        "portfolio_and_dro_natives": False,
        "iis_and_sensitivity": False,
        "notes": "Julia DCP layer targeting MathOptInterface conic backends.",
    },
]


COOKBOOK_CATALOG: Dict[str, List[Dict[str, str]]] = {
    "canonical_cones": [
        {"class": "SecondOrderCone", "cone": "Q^n, Q_r^n", "summary": "Ball constraints and rotated quadratic cone solving"},
        {"class": "PowerConeRecipes", "cone": "PowCone3D", "summary": "Exact multi-norm p-norm regression and epigraph decomposition"},
        {"class": "ExponentialConeRecipes", "cone": "ExpCone", "summary": "Maximum Shannon entropy and log-sum-exp minimization"},
        {"class": "SemidefiniteConeRecipes", "cone": "S_+^n", "summary": "Nearest valid correlation matrix and log-determinant SDP"},
        {"class": "GeometricAndHarmonicMeanRecipes", "cone": "SOCP / GeoMean", "summary": "Conic geometric mean tower and polyhedron Chebyshev center"},
    ],
    "portfolio_recipes": [
        {"class": "MeanVarianceSOCP", "cone": "SOCP", "summary": "Robust Markowitz allocation under ellipsoidal return uncertainty"},
        {"class": "PowerConeMarketImpact", "cone": "PowCone3D (alpha=2/3)", "summary": "Exact 3/2 power-law Almgren-Chriss transaction cost execution"},
        {"class": "DownsideRiskSuite", "cone": "LP / ExpCone", "summary": "Coherent CVaR and exact Entropic Value-at-Risk (EVaR)"},
        {"class": "EqualRiskContributionERC", "cone": "ExpCone / SOCP", "summary": "Exact Spinu logarithmic barrier risk parity budgeting"},
        {"class": "DistributionallyRobustPortfolio", "cone": "SOCP", "summary": "Wasserstein-1 DRO exact Kantorovich-Rubinstein dual reformulation"},
        {"class": "TaxAwareTurnoverMILP", "cone": "MILP", "summary": "Discrete asset cardinality, round lots, and single-sided turnover rebalancing"},
        {"class": "FactorModelPortfolioSOCP", "cone": "SOCP", "summary": "Statistical factor model decomposition reducing dense O(N^2) risk"},
        {"class": "MultiPeriodDynamicPortfolio", "cone": "SOCP / LP", "summary": "Multi-period trajectory rebalancing with transaction costs"},
    ],
    "industrial_engineering_recipes": [
        {"class": "PowerSystemsUnitCommitment", "cone": "MILP", "summary": "Day-ahead thermal generator scheduling with ramp and reserve limits"},
        {"class": "GeometricProgrammingToolbox", "cone": "ExpCone", "summary": "Posynomial log-domain magnetic transformer core & wire optimization"},
        {"class": "WirelessSINROptimization", "cone": "ExpCone", "summary": "Cellular transmit power allocation maximizing worst-case link SINR"},
        {"class": "StructuralTrussTopology", "cone": "SOCP / SDP", "summary": "Minimum-mass nodal equilibrium truss layout under external loads"},
        {"class": "SpringMassMechanicalEquilibrium", "cone": "SOCP", "summary": "Minimum potential energy equilibrium of mass-spring mechanical systems"},
        {"class": "GeometricFacilityLocation", "cone": "MISOCP", "summary": "Multi-facility smallest enclosing Euclidean disks"},
        {"class": "LownerJohnEnclosingEllipsoid", "cone": "SDP", "summary": "Minimum-volume enclosing ellipsoid via log-det matrix optimization"},
        {"class": "InfeasibilityDiagnosticsIIS", "cone": "LP / Conic Dual", "summary": "Dual Farkas certificates and deletion filter minimal IIS extraction"},
        {"class": "SurfaceHomologyShortestCycle", "cone": "LP", "summary": "Triangulated surface homology minimum-weight cycle"},
    ],
    "machine_learning_recipes": [
        {"class": "MultiNormRegression", "cone": "LP / SOCP / PowCone3D", "summary": "Uniform L1, L2, L-inf, L_p, and deadzone linear regression"},
        {"class": "SparseRankOneRegression", "cone": "MISOCP", "summary": "Exact L0 cardinality sparse regression via perspective convexification"},
        {"class": "NonparametricConvexDensity", "cone": "ExpCone", "summary": "Maximum-likelihood log-concave density estimation"},
        {"class": "PiecewiseLinearConvexFitting", "cone": "QP / LP", "summary": "Convex piecewise-linear regression with subgradient monotonicity"},
        {"class": "ConicClustering", "cone": "MILP / SDP", "summary": "Exact within-cluster deviation clustering"},
        {"class": "BinaryQuadraticSDP", "cone": "SDP", "summary": "MAX-CUT semidefinite relaxation with Goemans-Williamson rounding"},
        {"class": "OptimalTransportWasserstein", "cone": "LP / ExpCone", "summary": "Exact discrete Wasserstein barycenters and entropic Sinkhorn transport"},
    ],
}


def get_ecosystem_comparison() -> List[Dict[str, Any]]:
    """Return the full open-source optimization library capability comparison matrix."""
    return LIBRARY_CAPABILITY_MATRIX


def get_cookbook_catalog() -> Dict[str, List[Dict[str, str]]]:
    """Return the structured registry of all ConicFolio Cookbook formulation modules."""
    return COOKBOOK_CATALOG
