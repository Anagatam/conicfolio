"""
===============================================================================
CONICFOLIO PUBLIC PYTHON SDK (2026.12.0)
===============================================================================
Official zero-IP REST & Async thin client for conicfolio Optimization API.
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
from .data import (
    load_from_csv,
    load_from_parquet,
    load_from_sql,
    load_from_yfinance,
    load_market_data,
    prepare_market_inputs,
)

try:
    from . import cookbook
except ImportError:  # Optional cookbook extra dependencies (cvxpy/clarabel)
    cookbook = None  # type: ignore[assignment]

load_real_market_universe = load_market_data

__version__ = "2026.12.0"
ConicfolioClient = ConicFolioClient
ConicfolioAPIError = ConicFolioAPIError
__all__ = [
    "cookbook",
    "ConicfolioAPIError",
    "ConicFolioAPIError",
    "RateLimitError",
    "ValidationError",
    "TierLimitError",
    "BaseEstimator",
    "BaseAPIClient",
    "BaseConicClient",
    "AsyncConicClient",
    "ConicfolioClient",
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
    "prepare_market_inputs",
    "load_from_sql",
    "load_from_parquet",
    "load_from_csv",
    "load_from_yfinance",
]
