# ConicFolio Conic & Industrial Optimization Cookbook

The `conicfolio.cookbook` package provides a standalone, open-source Python reference cookbook covering canonical conic modeling, quantitative portfolio optimization, industrial & systems engineering, and convex machine learning.

## Modules & Formulations (29 Classes)

1. **`canonical_cones.py`** — Foundational proper cones and interior-point transformations:
   - `SecondOrderCone`: Ball constraints ($\mathcal{Q}^n$) and explicit rotated quadratic cone reformulations ($\mathcal{Q}_r^n$)
   - `PowerConeRecipes`: Exact $p$-norm decomposition via vectorized `PowCone3D`
   - `ExponentialConeRecipes`: Maximum Shannon entropy, log-sum-exp, and Kullback-Leibler divergence minimization (`ExpCone`)
   - `SemidefiniteConeRecipes`: Nearest valid correlation matrix, $\log\det(X)$ SDP, and Schur complement matrix fractional minimization ($\min c^T X^{-1} c$)
   - `GeometricAndHarmonicMeanRecipes`: Conic geometric mean tower, harmonic mean optimization, polyhedron Chebyshev center, and smallest enclosing Euclidean ball

2. **`portfolio_recipes.py`** — Quantitative portfolio & execution models:
   - `MeanVarianceSOCP`: Robust Markowitz allocation under ellipsoidal return uncertainty & risk aversion
   - `FactorModelPortfolioSOCP`: Statistical factor model decomposition ($\Sigma = B\Omega B^T + D$) reducing dense $O(N^2)$ covariance scaling
   - `PowerConeMarketImpact`: 3/2 power-law Almgren-Chriss transaction cost execution via 3D Power Cones
   - `DownsideRiskSuite`: Coherent Conditional Value-at-Risk (CVaR) & exact Entropic Value-at-Risk (EVaR)
   - `EqualRiskContributionERC`: Exact Spinu logarithmic barrier Equal Risk Contribution & Risk Budgeting
   - `DistributionallyRobustPortfolio`: Wasserstein-1 DRO exact Kantorovich-Rubinstein SOCP dual reformulation
   - `TaxAwareTurnoverMILP`: Discrete cardinality, round-lot sizing, tax harvesting, and single-sided turnover rebalancing
   - `MultiPeriodDynamicPortfolio`: Multi-period horizon trajectory rebalancing with transaction costs

3. **`industrial_engineering_recipes.py`** — Energy, telecom, mechanics, geometry, & diagnostics:
   - `PowerSystemsUnitCommitment`: Thermal generator unit commitment MILP with generation and ramp limits
   - `GeometricProgrammingToolbox`: Posynomial log-domain magnetic transformer core & wire optimization
   - `WirelessSINROptimization`: Cellular transmit power allocation maximizing worst-case link SINR
   - `StructuralTrussTopology`: Minimum-mass static equilibrium truss layout under external loads
   - `SpringMassMechanicalEquilibrium`: Minimum potential energy spring-mass equilibrium via Second-Order Cones
   - `GeometricFacilityLocation`: Multi-facility smallest enclosing Euclidean disks (MISOCP with MILP fallback)
   - `LownerJohnEnclosingEllipsoid`: Minimum-volume enclosing ellipsoid via $\log\det$ SDP
   - `InfeasibilityDiagnosticsIIS`: Dual Farkas certificates and deletion-filter minimal IIS extraction
   - `SurfaceHomologyShortestCycle`: Triangulated surface homology minimum-weight cycle LP

4. **`machine_learning_recipes.py`** — Convex statistical learning & optimal transport:
   - `MultiNormRegression`: Uniform $L_1, L_2, L_\infty, L_p$ (`PowCone3D`), and deadzone linear regression
   - `SparseRankOneRegression`: $L_0$ cardinality sparse regression via Big-M / perspective convexification
   - `NonparametricConvexDensity`: Log-concave MLE density estimation
   - `PiecewiseLinearConvexFitting`: Subgradient-constrained convex PWL fitting
   - `ConicClustering`: Exact within-cluster $L_1$ deviation minimization (MILP)
   - `BinaryQuadraticSDP`: MAX-CUT SDP relaxation with Goemans-Williamson hyperplane rounding
   - `OptimalTransportWasserstein`: Exact discrete LP Wasserstein barycenters and entropic Sinkhorn scaling

5. **`ecosystem_matrix.py`** — Open-source solver & modeling library comparison (`Clarabel`, `SciPy/HiGHS`, `OSQP`, `SCS`, `ECOS`, `CVXPY`, `Pyomo`, `Convex.jl`) and structured catalog (`get_ecosystem_comparison()`, `get_cookbook_catalog()`).
