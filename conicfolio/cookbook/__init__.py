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
    SecondOrderCone,
    PowerConeRecipes,
    ExponentialConeRecipes,
    SemidefiniteConeRecipes,
    GeometricAndHarmonicMeanRecipes,
)

from .portfolio_recipes import (
    MeanVarianceSOCP,
    PowerConeMarketImpact,
    DownsideRiskSuite,
    EqualRiskContributionERC,
    DistributionallyRobustPortfolio,
    TaxAwareTurnoverMILP,
    FactorModelPortfolioSOCP,
    MultiPeriodDynamicPortfolio,
)

from .industrial_engineering_recipes import (
    PowerSystemsUnitCommitment,
    GeometricProgrammingToolbox,
    WirelessSINROptimization,
    StructuralTrussTopology,
    SpringMassMechanicalEquilibrium,
    GeometricFacilityLocation,
    LownerJohnEnclosingEllipsoid,
    InfeasibilityDiagnosticsIIS,
    SurfaceHomologyShortestCycle,
)

from .machine_learning_recipes import (
    MultiNormRegression,
    SparseRankOneRegression,
    NonparametricConvexDensity,
    PiecewiseLinearConvexFitting,
    ConicClustering,
    BinaryQuadraticSDP,
    OptimalTransportWasserstein,
)

from .ecosystem_matrix import (
    LIBRARY_CAPABILITY_MATRIX,
    COOKBOOK_CATALOG,
    get_ecosystem_comparison,
    get_cookbook_catalog,
)

__all__ = [
    # Canonical Cones
    "SecondOrderCone",
    "PowerConeRecipes",
    "ExponentialConeRecipes",
    "SemidefiniteConeRecipes",
    "GeometricAndHarmonicMeanRecipes",
    # Quantitative Portfolio Recipes
    "MeanVarianceSOCP",
    "PowerConeMarketImpact",
    "DownsideRiskSuite",
    "EqualRiskContributionERC",
    "DistributionallyRobustPortfolio",
    "TaxAwareTurnoverMILP",
    "FactorModelPortfolioSOCP",
    "MultiPeriodDynamicPortfolio",
    # Industrial & Systems Engineering Recipes
    "PowerSystemsUnitCommitment",
    "GeometricProgrammingToolbox",
    "WirelessSINROptimization",
    "StructuralTrussTopology",
    "SpringMassMechanicalEquilibrium",
    "GeometricFacilityLocation",
    "LownerJohnEnclosingEllipsoid",
    "InfeasibilityDiagnosticsIIS",
    "SurfaceHomologyShortestCycle",
    # Machine Learning & Statistical Recipes
    "MultiNormRegression",
    "SparseRankOneRegression",
    "NonparametricConvexDensity",
    "PiecewiseLinearConvexFitting",
    "ConicClustering",
    "BinaryQuadraticSDP",
    "OptimalTransportWasserstein",
    # Ecosystem Matrix & Catalog
    "LIBRARY_CAPABILITY_MATRIX",
    "COOKBOOK_CATALOG",
    "get_ecosystem_comparison",
    "get_cookbook_catalog",
]
