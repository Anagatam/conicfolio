# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Bring-Your-Own-Data (BYOD) example using SQLite and DataFrames without redistributing third-party feeds."""

import sqlite3

from conicfolio import load_from_sql, load_market_data


def main() -> None:
    # Create an in-memory SQLite table holding local prices/returns
    df = load_market_data(n_assets=4, n_sessions=30)
    long_df = df.reset_index().melt(id_vars="index", var_name="ticker", value_name="ret")
    long_df = long_df.rename(columns={"index": "date"})

    conn = sqlite3.connect(":memory:")
    long_df.to_sql("asset_returns", conn, index=False, if_exists="replace")

    payload = load_from_sql(
        conn,
        "SELECT date, ticker, ret FROM asset_returns ORDER BY date",
        date_col="date",
        ticker_col="ticker",
        price_col="ret",
        is_prices=False,
    )
    print("Ingested tickers from SQL:", payload["tickers"])
    print("Covariance matrix shape:", len(payload["covariance_matrix"]))


if __name__ == "__main__":
    main()
