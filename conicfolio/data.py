# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO PUBLIC DATA LOADERS & CUSTOMER DATABASE CONNECTORS
===============================================================================
Production connectors letting individual analysts and institutional desks feed
data directly from:
  - SQL Databases (`load_from_sql`: SQLite, PostgreSQL, DuckDB, SQLAlchemy)
  - Parquet / CSV Data Lakes (`load_from_parquet`, `load_from_csv`)
  - Live Market Feeds (`load_from_yfinance`)
  - Pandas Price / Return DataFrames (`prepare_market_inputs`)
into ConicFolio Public & Enterprise APIs cleanly with zero shape/NaN errors.
"""

from __future__ import annotations

from typing import Any, Dict, Literal, Optional, Sequence

import numpy as np
import pandas as pd


def load_market_data(n_assets: int = 15, n_sessions: int = 1257, seed: int = 42) -> pd.DataFrame:
    """
    Generate deterministic multi-factor synthetic institutional daily returns.

    Third-party market datasets are intentionally not redistributed in the SDK.
    Use `load_from_sql`, `load_from_parquet`, `load_from_csv`, or `load_from_yfinance`
    to ingest your own live or licensed market universe.
    """
    rng = np.random.default_rng(seed)
    n_factors = 5
    factor_names = ["EQUITY_US", "EQUITY_GLOBAL", "RATES_GOV", "CREDIT_IG", "COMMODITY"]
    assets = [f"{factor_names[i % n_factors]}_{i + 1:02d}" for i in range(n_assets)]
    dates = pd.date_range("2019-01-03", periods=n_sessions, freq="B")

    # Correlated 5-factor return generating process (annualized ~10-18% vol structure)
    factor_cov = np.array(
        [
            [1.00, 0.72, -0.28, 0.45, 0.25],
            [0.72, 1.00, -0.22, 0.42, 0.30],
            [-0.28, -0.22, 1.00, 0.35, -0.10],
            [0.45, 0.42, 0.35, 1.00, 0.15],
            [0.25, 0.30, -0.10, 0.15, 1.00],
        ],
        dtype=np.float64,
    )
    factors = rng.multivariate_normal(np.zeros(n_factors), factor_cov, size=n_sessions) * 0.011
    loadings = np.zeros((n_assets, n_factors), dtype=np.float64)
    for i in range(n_assets):
        loadings[i, i % n_factors] = 0.85
        loadings[i, (i + 1) % n_factors] = 0.15

    idio = rng.normal(0.00035, 0.005, size=(n_sessions, n_assets))
    returns = factors @ loadings.T + idio
    return pd.DataFrame(returns, index=dates, columns=pd.Index(assets))


def prepare_market_inputs(
    df: pd.DataFrame,
    is_prices: bool = True,
    annualize_days: float = 252,
    dropna_how: Literal["any", "all"] = "any",
) -> Dict[str, Any]:
    r"""
    Convert a Pandas DataFrame (prices OR returns, columns=tickers, index=dates) into
    clean JSON-ready ConicFolio API matrices & ticker metadata.

    Parameters
    ----------
    df : pd.DataFrame
        Wide market panel with observation timestamps in the index and unique asset
        identifiers in the columns.
    is_prices : bool, default True
        When True, computes arithmetic period returns via ``pct_change(fill_method=None)``
        after validating strict price positivity.
    annualize_days : float, default 252
        Strictly positive finite scaling factor $A > 0$ applied consistently to both
        sample covariance ($A \Sigma_{\text{period}}$) and annualized expected returns
        ($A \mu_{\text{period}}$).
    dropna_how : {"any", "all"}, default "any"
        Row-dropping policy applied to non-finite observations; residual NaNs after
        filtering raise ``ValueError`` rather than silently producing NaN covariance.
    """
    if isinstance(annualize_days, bool) or not np.isfinite(float(annualize_days)) or float(annualize_days) <= 0.0:
        raise ValueError("annualize_days must be a strictly positive finite number.")
    if dropna_how not in ("any", "all"):
        raise ValueError("dropna_how must be 'any' or 'all'.")
    if not isinstance(df, pd.DataFrame) or df.shape[1] < 1:
        raise ValueError("DataFrame must contain at least 1 asset column.")
    tickers = [str(column) for column in df.columns]
    if len(set(tickers)) != len(tickers):
        raise ValueError("Ticker column names must be unique after string conversion.")
    if not df.index.is_unique:
        raise ValueError("Observation index timestamps must be unique.")

    clean = df.sort_index().apply(pd.to_numeric, errors="coerce")
    if is_prices:
        finite_prices = clean.to_numpy(dtype=np.float64)
        valid_mask = np.isfinite(finite_prices)
        if np.any(valid_mask) and np.any(finite_prices[valid_mask] <= 0.0):
            raise ValueError("Price observations must be strictly positive.")
        # Forward-filling a missing close invents a zero return and shifts a
        # multi-session jump into a single-session tail observation.
        clean = clean.pct_change(fill_method=None)

    clean = clean.replace([np.inf, -np.inf], np.nan).dropna(how=dropna_how)
    if len(clean) < 2 or clean.shape[1] < 1:
        raise ValueError("DataFrame must produce at least 2 valid return observations and 1 asset column.")

    returns = clean.to_numpy(dtype=np.float64)
    if not np.isfinite(returns).all():
        raise ValueError("Missing or non-finite asset observations remain after cleaning.")

    scale = float(annualize_days)
    cov = np.cov(returns, rowvar=False, ddof=1) * scale
    if cov.ndim == 0:
        cov = np.array([[float(cov)]], dtype=np.float64)
    mu_daily = np.mean(returns, axis=0)
    mu_ann = mu_daily * scale
    if not (np.isfinite(cov).all() and np.isfinite(mu_daily).all() and np.isfinite(mu_ann).all()):
        raise ValueError("Computed sample moments contain non-finite values.")

    return {
        "tickers": tickers,
        "annualize_days": scale,
        "returns_df": clean,
        "returns_matrix": returns.tolist(),
        "covariance_matrix": cov.tolist(),
        "expected_returns_daily": mu_daily.tolist(),
        "expected_returns_annualized": mu_ann.tolist(),
    }


def load_from_sql(
    connection: Any,
    query: str,
    date_col: str = "date",
    ticker_col: str = "ticker",
    price_col: str = "close",
    params: Optional[Any] = None,
    is_prices: bool = True,
) -> Dict[str, Any]:
    """
    Read long-format OR wide-format SQL market data (PostgreSQL / SQLite / DuckDB / SQLAlchemy)
    and pivot into clean ConicFolio API matrices.
    """
    df = pd.read_sql_query(query, connection, params=params)
    if ticker_col in df.columns and price_col in df.columns:
        pivoted = df.pivot(index=date_col, columns=ticker_col, values=price_col)
    else:
        if date_col in df.columns:
            df = df.set_index(date_col)
        pivoted = df
    pivoted.index = pd.to_datetime(pivoted.index)
    return prepare_market_inputs(pivoted, is_prices=is_prices)


def load_from_parquet(path: str, is_prices: bool = True) -> Dict[str, Any]:
    """Load wide price/return matrix from Parquet into ConicFolio API matrices."""
    return prepare_market_inputs(pd.read_parquet(path), is_prices=is_prices)


def load_from_csv(path: str, date_col: Optional[str] = "date", is_prices: bool = True) -> Dict[str, Any]:
    """Load wide CSV price/return table into ConicFolio API matrices."""
    df = pd.read_csv(path)
    if date_col and date_col in df.columns:
        df[date_col] = pd.to_datetime(df[date_col])
        df = df.set_index(date_col)
    return prepare_market_inputs(df, is_prices=is_prices)


def load_from_yfinance(
    tickers: Sequence[str],
    start: str = "2023-01-01",
    end: Optional[str] = None,
    period: Optional[str] = None,
) -> Dict[str, Any]:
    """Fetch live adjusted Close prices from Yahoo Finance (`yfinance`) and prepare API inputs."""
    import yfinance as yf

    kw: Dict[str, Any] = {"progress": False, "auto_adjust": True}
    if period:
        kw["period"] = period
    else:
        kw["start"] = start
        if end:
            kw["end"] = end
    raw = yf.download(list(tickers), **kw)
    if raw is None or raw.empty:
        raise ValueError("No market data returned from yfinance.")
    close_raw = raw["Close"] if isinstance(raw.columns, pd.MultiIndex) else raw[["Close"]]
    close_df: pd.DataFrame = close_raw.to_frame(name=tickers[0]) if isinstance(close_raw, pd.Series) else pd.DataFrame(close_raw)
    ordered = [t for t in tickers if t in close_df.columns]
    return prepare_market_inputs(pd.DataFrame(close_df[ordered]), is_prices=True)
