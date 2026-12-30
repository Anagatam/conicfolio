# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO CONIC & INDUSTRIAL OPTIMIZATION COOKBOOK
===============================================================================
A unified mathematical optimization cookbook of canonical recipes spanning:
- Canonical Cones: Second-order, rotated quadratic, 3D power, exponential,
  semidefinite cones, and geometric/harmonic mean towers.
- Quantitative Portfolio Optimization: Robust mean-variance, 3/2 power-law
  market impact, coherent downside risk (CVaR, EVaR), risk parity (ERC),
  Wasserstein-1 DRO, and tax-aware discrete rebalancing.
- Industrial & Systems Engineering: Unit commitment, geometric programming
  transformer design, wireless SINR allocation, structural truss topology,
  spring-mass equilibrium, and smallest enclosing disks.
- Machine Learning & Statistics: Multi-norm regression, sparse L0 regression,
  log-concave density estimation, piecewise-linear convex fitting,
  conic clustering, MAX-CUT SDP, and optimal transport Wasserstein barycenters.
===============================================================================
"""

from .canonical_cones import (
    ExponentialConeRecipes,
    GeometricAndHarmonicMeanRecipes,
    PowerConeRecipes,
    SecondOrderCone,
    SemidefiniteConeRecipes,
)
from .ecosystem_matrix import (
    COOKBOOK_CATALOG,
    LIBRARY_CAPABILITY_MATRIX,
    get_cookbook_catalog,
    get_ecosystem_comparison,
)
from .industrial_engineering_recipes import (
    GeometricFacilityLocation,
    GeometricProgrammingToolbox,
    InfeasibilityDiagnosticsIIS,
    LownerJohnEnclosingEllipsoid,
    PowerSystemsUnitCommitment,
    SpringMassMechanicalEquilibrium,
    StructuralTrussTopology,
    SurfaceHomologyShortestCycle,
    WirelessSINROptimization,
)
from .machine_learning_recipes import (
    BinaryQuadraticSDP,
    ConicClustering,
    MultiNormRegression,
    NonparametricConvexDensity,
    OptimalTransportWasserstein,
    PiecewiseLinearConvexFitting,
    SparseRankOneRegression,
)
from .portfolio_recipes import (
    DistributionallyRobustPortfolio,
    DownsideRiskSuite,
    EqualRiskContributionERC,
    FactorModelPortfolioSOCP,
    MeanVarianceSOCP,
    MultiPeriodDynamicPortfolio,
    PowerConeMarketImpact,
    TaxAwareTurnoverMILP,
)

__all__ = [
    "COOKBOOK_CATALOG",
    # Ecosystem Matrix & Catalog
    "LIBRARY_CAPABILITY_MATRIX",
    "BinaryQuadraticSDP",
    "ConicClustering",
    "DistributionallyRobustPortfolio",
    "DownsideRiskSuite",
    "EqualRiskContributionERC",
    "ExponentialConeRecipes",
    "FactorModelPortfolioSOCP",
    "GeometricAndHarmonicMeanRecipes",
    "GeometricFacilityLocation",
    "GeometricProgrammingToolbox",
    "InfeasibilityDiagnosticsIIS",
    "LownerJohnEnclosingEllipsoid",
    # Quantitative Portfolio Recipes
    "MeanVarianceSOCP",
    # Machine Learning & Statistical Recipes
    "MultiNormRegression",
    "MultiPeriodDynamicPortfolio",
    "NonparametricConvexDensity",
    "OptimalTransportWasserstein",
    "PiecewiseLinearConvexFitting",
    "PowerConeMarketImpact",
    "PowerConeRecipes",
    # Industrial & Systems Engineering Recipes
    "PowerSystemsUnitCommitment",
    # Canonical Cones
    "SecondOrderCone",
    "SemidefiniteConeRecipes",
    "SparseRankOneRegression",
    "SpringMassMechanicalEquilibrium",
    "StructuralTrussTopology",
    "SurfaceHomologyShortestCycle",
    "TaxAwareTurnoverMILP",
    "WirelessSINROptimization",
    "get_cookbook_catalog",
    "get_ecosystem_comparison",
]
