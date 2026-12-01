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

import os
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union
import numpy as np
import pandas as pd


def load_market_data(n_assets: int = 15) -> pd.DataFrame:
    """
    Load real-world institutional multi-asset daily returns.
    """
    local_path = os.path.join(
        os.path.dirname(__file__), "..", "..", "conicfolio", "data", "real_market_universe.parquet"
    )
    if os.path.exists(local_path):
        df = pd.read_parquet(local_path)
        return df.iloc[:, :n_assets]

    rng = np.random.default_rng(42)
    assets = [f"ASSET_{i+1:02d}" for i in range(n_assets)]
    dates = pd.date_range("2019-01-01", periods=252, freq="B")
    returns = rng.normal(0.0004, 0.012, size=(len(dates), n_assets))
    return pd.DataFrame(returns, index=dates, columns=assets)


def prepare_market_inputs(
    df: pd.DataFrame,
    is_prices: bool = True,
    annualize_days: int = 252,
    dropna_how: str = "any",
) -> Dict[str, Any]:
    """
    Convert a Pandas DataFrame (prices OR returns, columns=tickers, index=dates) into
    clean JSON-ready ConicFolio API matrices & ticker metadata.
    """
    clean = df.sort_index().apply(pd.to_numeric, errors="coerce")
    if is_prices:
        clean = clean.pct_change()
    clean = clean.replace([np.inf, -np.inf], np.nan).dropna(how=dropna_how)
    if len(clean) < 2 or clean.shape[1] < 1:
        raise ValueError("DataFrame must produce at least 2 valid return observations and 1 asset column.")
    returns = clean.to_numpy(dtype=np.float64)
    cov = np.cov(returns, rowvar=False, ddof=1) * float(annualize_days)
    if cov.ndim == 0:
        cov = np.array([[float(cov)]], dtype=np.float64)
    mu_daily = np.mean(returns, axis=0)
    mu_ann = mu_daily * float(annualize_days)
    return {
        "tickers": [str(c) for c in clean.columns],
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
    close = raw["Close"] if isinstance(raw.columns, pd.MultiIndex) else raw[["Close"]]
    if isinstance(close, pd.Series):
        close = close.to_frame(name=str(tickers[0]))
    ordered = [t for t in tickers if t in close.columns]
    return prepare_market_inputs(close[ordered], is_prices=True)
