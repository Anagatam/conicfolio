# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO PUBLIC PYTHON SDK (2026.12.1)
===============================================================================
Official zero-IP REST & Async thin client for conicfolio Optimization API.
"""

from .client import (
    AsyncConicClient,
    BaseAPIClient,
    BaseConicClient,
    BaseEstimator,
    BenchmarkTracking,
    BlackLittermanPortfolio,
    ConicFolioAPIError,
    ConicFolioClient,
    ConicPortfolio,
    CriticalLineAlgorithm,
    CrossIndustryClient,
    EntropicDrawdownAtRiskPortfolio,
    EntropicValueAtRiskPortfolio,
    EntropyPoolingPortfolio,
    HierarchicalEqualRiskContribution,
    HierarchicalRiskParity,
    KellyPortfolio,
    MaximumDecorrelation,
    MaximumDiversification,
    NestedClusteredOptimization,
    NonConvexPortfolio,
    OnlinePortfolioSelection,
    OptimizationStudyClient,
    RateLimitError,
    RelativisticValueAtRiskPortfolio,
    RiskParity,
    TierLimitError,
    ValidationError,
    WassersteinDRO,
    set_api_endpoint,
    set_api_key,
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

__version__ = "2026.12.1"
ConicfolioClient = ConicFolioClient
ConicfolioAPIError = ConicFolioAPIError
__all__ = [
    "AsyncConicClient",
    "BaseAPIClient",
    "BaseConicClient",
    "BaseEstimator",
    "BenchmarkTracking",
    "BlackLittermanPortfolio",
    "ConicFolioAPIError",
    "ConicFolioClient",
    "ConicPortfolio",
    "ConicfolioAPIError",
    "ConicfolioClient",
    "CriticalLineAlgorithm",
    "CrossIndustryClient",
    "EntropicDrawdownAtRiskPortfolio",
    "EntropicValueAtRiskPortfolio",
    "EntropyPoolingPortfolio",
    "HierarchicalEqualRiskContribution",
    "HierarchicalRiskParity",
    "KellyPortfolio",
    "MaximumDecorrelation",
    "MaximumDiversification",
    "NestedClusteredOptimization",
    "NonConvexPortfolio",
    "OnlinePortfolioSelection",
    "OptimizationStudyClient",
    "RateLimitError",
    "RelativisticValueAtRiskPortfolio",
    "RiskParity",
    "TierLimitError",
    "ValidationError",
    "WassersteinDRO",
    "cookbook",
    "load_from_csv",
    "load_from_parquet",
    "load_from_sql",
    "load_from_yfinance",
    "load_market_data",
    "load_real_market_universe",
    "prepare_market_inputs",
    "set_api_endpoint",
    "set_api_key",
]
