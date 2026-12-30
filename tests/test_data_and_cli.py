# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Tests for `conicfolio.data` connectors and `conicfolio.cli` utilities."""

from __future__ import annotations

import importlib.util
import json
import os
import sqlite3
import sys
from unittest.mock import MagicMock, patch

import pandas as pd

SDK_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load_pkg():
    try:
        import conicfolio as cf

        if os.path.abspath(os.path.dirname(cf.__file__)) == os.path.join(SDK_ROOT, "conicfolio"):
            return cf
    except ImportError:
        pass
    pkg_dir = os.path.join(SDK_ROOT, "conicfolio")
    spec = importlib.util.spec_from_file_location(
        "public_conicfolio_cli_test",
        os.path.join(pkg_dir, "__init__.py"),
        submodule_search_locations=[pkg_dir],
    )
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["public_conicfolio_cli_test"] = mod
    spec.loader.exec_module(mod)
    return mod


sdk = _load_pkg()
cli = importlib.import_module(f"{sdk.__name__}.cli")


def test_synthetic_market_data_shape_and_determinism():
    df1 = sdk.load_market_data(n_assets=8, n_sessions=60, seed=42)
    df2 = sdk.load_market_data(n_assets=8, n_sessions=60, seed=42)
    assert df1.shape == (60, 8)
    assert df1.equals(df2)


def test_prepare_market_inputs_from_prices():
    dates = pd.date_range("2024-01-01", periods=5, freq="B")
    prices = pd.DataFrame({"AAPL_SYN": [100.0, 101.0, 102.0, 101.5, 103.0], "MSFT_SYN": [200.0, 202.0, 201.0, 203.0, 205.0]}, index=dates)
    out = sdk.prepare_market_inputs(prices, is_prices=True)
    assert out["tickers"] == ["AAPL_SYN", "MSFT_SYN"]
    assert len(out["returns_matrix"]) == 4
    assert len(out["covariance_matrix"]) == 2


def test_load_from_sql_sqlite():
    df = sdk.load_market_data(n_assets=3, n_sessions=20)
    long_df = df.reset_index().melt(id_vars="index", var_name="ticker", value_name="ret")
    long_df = long_df.rename(columns={"index": "date"})

    conn = sqlite3.connect(":memory:")
    long_df.to_sql("asset_returns", conn, index=False, if_exists="replace")
    payload = sdk.load_from_sql(
        conn,
        "SELECT date, ticker, ret FROM asset_returns ORDER BY date",
        date_col="date",
        ticker_col="ticker",
        price_col="ret",
        is_prices=False,
    )
    conn.close()
    assert len(payload["tickers"]) == 3
    assert len(payload["returns_matrix"]) == 20


def test_load_from_csv_tmp(tmp_path):
    csv_file = tmp_path / "prices.csv"
    df = pd.DataFrame(
        {
            "date": ["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
            "ASSET_A": [100.0, 102.0, 101.0, 103.0],
            "ASSET_B": [50.0, 50.5, 51.0, 51.5],
        }
    )
    df.to_csv(csv_file, index=False)
    payload = sdk.load_from_csv(str(csv_file), date_col="date", is_prices=True)
    assert payload["tickers"] == ["ASSET_A", "ASSET_B"]
    assert len(payload["returns_matrix"]) == 3


def test_load_from_yfinance_mocked():
    dates = pd.date_range("2024-01-01", periods=5, freq="B")
    cols = pd.MultiIndex.from_product([["Close"], ["A", "B"]])
    raw = pd.DataFrame([[100.0, 50.0], [101.0, 51.0], [102.0, 50.5], [103.0, 52.0], [104.0, 53.0]], index=dates, columns=cols)

    fake_yf = MagicMock()
    fake_yf.download.return_value = raw
    with patch.dict(sys.modules, {"yfinance": fake_yf}):
        payload = sdk.load_from_yfinance(["A", "B"], start="2024-01-01", end="2024-01-10")
    assert payload["tickers"] == ["A", "B"]
    assert len(payload["returns_matrix"]) == 4


def test_cli_commands(capsys):
    assert cli.main(["info"]) == 0
    info_out = json.loads(capsys.readouterr().out)
    assert info_out["package"] == "conicfolio"

    assert cli.main(["doctor"]) == 0
    doc_out = json.loads(capsys.readouterr().out)
    assert "dependencies" in doc_out

    assert cli.main(["cookbook"]) == 0
    cb_out = json.loads(capsys.readouterr().out)
    assert cb_out["status"] == "ok"
    assert "canonical_cones" in cb_out["catalog"]
