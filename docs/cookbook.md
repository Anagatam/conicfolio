# Conic Optimization Cookbook (`conicfolio.cookbook`)

The `conicfolio.cookbook` package provides 29 standalone, reproducible Python optimization recipes built with open-source backends (`numpy`, `scipy`, `cvxpy`, `clarabel`).

## Installation

```bash
pip install "conicfolio[cookbook]"
```

## Recipe Modules

1. **Canonical Cones** ([`conicfolio/cookbook/canonical_cones.py`](https://github.com/Anagatam/conicfolio/blob/main/conicfolio/cookbook/canonical_cones.py))
   - `SecondOrderCone`, `PowerConeRecipes`, `ExponentialConeRecipes`, `SemidefiniteConeRecipes`, `GeometricAndHarmonicMeanRecipes`
2. **Quantitative Portfolio Models** ([`conicfolio/cookbook/portfolio_recipes.py`](https://github.com/Anagatam/conicfolio/blob/main/conicfolio/cookbook/portfolio_recipes.py))
   - `MeanVarianceSOCP`, `FactorModelPortfolioSOCP`, `PowerConeMarketImpact`, `DownsideRiskSuite`, `EqualRiskContributionERC`, `DistributionallyRobustPortfolio`, `TaxAwareTurnoverMILP`, `MultiPeriodDynamicPortfolio`
3. **Industrial & Systems Engineering** ([`conicfolio/cookbook/industrial_engineering_recipes.py`](https://github.com/Anagatam/conicfolio/blob/main/conicfolio/cookbook/industrial_engineering_recipes.py))
   - `PowerSystemsUnitCommitment`, `GeometricProgrammingToolbox`, `WirelessSINROptimization`, `StructuralTrussTopology`, `SpringMassMechanicalEquilibrium`, `GeometricFacilityLocation`, `LownerJohnEnclosingEllipsoid`, `InfeasibilityDiagnosticsIIS`, `SurfaceHomologyShortestCycle`
4. **Machine Learning & Statistics** ([`conicfolio/cookbook/machine_learning_recipes.py`](https://github.com/Anagatam/conicfolio/blob/main/conicfolio/cookbook/machine_learning_recipes.py))
   - `MultiNormRegression`, `SparseRankOneRegression`, `NonparametricConvexDensity`, `PiecewiseLinearConvexFitting`, `ConicClustering`, `BinaryQuadraticSDP`, `OptimalTransportWasserstein`
5. **Ecosystem Capability Matrix** ([`conicfolio/cookbook/ecosystem_matrix.py`](https://github.com/Anagatam/conicfolio/blob/main/conicfolio/cookbook/ecosystem_matrix.py))
   - Structured capability comparison (`get_ecosystem_comparison()`) and formulation catalog (`get_cookbook_catalog()`).
