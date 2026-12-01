"""
===============================================================================
CONICFOLIO PUBLIC PYTHON SDK (v2.9.0)
===============================================================================
Official zero-IP REST & Async thin client for ConicFolio Optimization API.
"""

from .client import (
    ConicFolioAPIError,
    RateLimitError,
    ValidationError,
    TierLimitError,
    BaseEstimator,
    BaseAPIClient,
    BaseConicClient,
    AsyncConicClient,
    ConicFolioClient,
    RiskParity,
    HierarchicalRiskParity,
    HierarchicalEqualRiskContribution,
    NestedClusteredOptimization,
    ConicPortfolio,
    EntropicValueAtRiskPortfolio,
    RelativisticValueAtRiskPortfolio,
    EntropicDrawdownAtRiskPortfolio,
    WassersteinDRO,
    EntropyPoolingPortfolio,
    KellyPortfolio,
    CriticalLineAlgorithm,
    MaximumDiversification,
    MaximumDecorrelation,
    OnlinePortfolioSelection,
    BenchmarkTracking,
    BlackLittermanPortfolio,
    NonConvexPortfolio,
    CrossIndustryClient,
    OptimizationStudyClient,
    set_api_key,
    set_api_endpoint,
)
from .data import load_market_data

try:
    from . import cookbook
except ImportError:  # Optional cookbook extra dependencies (cvxpy/clarabel)
    cookbook = None

load_real_market_universe = load_market_data

__version__ = "2.9.0"
__all__ = [
    "cookbook",
    "ConicFolioAPIError",
    "RateLimitError",
    "ValidationError",
    "TierLimitError",
    "BaseEstimator",
    "BaseAPIClient",
    "BaseConicClient",
    "AsyncConicClient",
    "ConicFolioClient",
    "RiskParity",
    "HierarchicalRiskParity",
    "HierarchicalEqualRiskContribution",
    "NestedClusteredOptimization",
    "ConicPortfolio",
    "EntropicValueAtRiskPortfolio",
    "RelativisticValueAtRiskPortfolio",
    "EntropicDrawdownAtRiskPortfolio",
    "WassersteinDRO",
    "EntropyPoolingPortfolio",
    "KellyPortfolio",
    "CriticalLineAlgorithm",
    "MaximumDiversification",
    "MaximumDecorrelation",
    "OnlinePortfolioSelection",
    "BenchmarkTracking",
    "BlackLittermanPortfolio",
    "NonConvexPortfolio",
    "CrossIndustryClient",
    "OptimizationStudyClient",
    "set_api_key",
    "set_api_endpoint",
    "load_market_data",
    "load_real_market_universe",
]
