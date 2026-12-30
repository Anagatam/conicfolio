# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Conicfolio Public SDK Cookbook: Global Quant Factor Library & Alpha Factory (`client.factors`).

Demonstrates end-to-end usage of the 12-group, 3,480-item global equity factor library:
  1. Catalog discovery & safe AST custom factor DSL
  2. Multi-representation scoring (rankings, deciles, Barra exposures, joint country+sector neutrality, Lowdin orth)
  3. Custom Barra-style WLS + Hybrid Residual PCA risk model (B, F, D)
  4. Automated Benjamini-Hochberg FDR + Deflated Sharpe Ratio (DSR) alpha screening
  5. Live factor crowding & regime monitoring
  6. KKT-certified Smart-Beta index & closed-loop Merkle Factor-to-Portfolio pipeline
"""

from __future__ import annotations

import os

import numpy as np

from conicfolio import ConicfolioClient


def main() -> None:
    api_key = os.environ.get("CONICFOLIO_API_KEY", "cf_live_your_api_key")
    base_url = os.environ.get("CONICFOLIO_BASE_URL", "https://api.conicfolio.com")

    rng = np.random.default_rng(42)
    t_obs, n_assets = 80, 16
    tickers = [f"GLB_{i:02d}" for i in range(n_assets)]
    returns = rng.normal(0.0004, 0.015, size=(t_obs, n_assets))
    close = 100.0 * np.cumprod(1.0 + returns, axis=0)
    caps = rng.lognormal(22.0, 1.2, size=n_assets)
    sectors = [i % 4 for i in range(n_assets)]
    countries = [0 if i < n_assets // 2 else 1 for i in range(n_assets)]
    fundamentals = {
        "eps": rng.uniform(2.0, 12.0, size=n_assets),
        "book_value_per_share": rng.uniform(15.0, 70.0, size=n_assets),
        "net_income": caps * rng.uniform(0.03, 0.11, size=n_assets),
        "book_equity": caps * rng.uniform(0.30, 0.65, size=n_assets),
        "free_cash_flow": caps * rng.uniform(0.02, 0.10, size=n_assets),
    }

    with ConicfolioClient(api_key=api_key, base_url=base_url) as client:
        # 1. Inspect the 12-group, 3,744+ item global equity catalog
        catalog = client.factors.catalog(include_item_codes_sample=True)
        print("Addressable Global Items:", catalog["total_addressable_global_equity_items"])

        # 2. Compute all 8 global representations + safe custom AST DSL factor + Lowdin orthogonalization
        scores = client.factors.scores(
            close=close,
            tickers=tickers,
            market_caps=caps,
            sector_ids=sectors,
            country_ids=countries,
            fundamentals=fundamentals,
            custom_formulas={"quality_value_blend": "0.5 * zscore(roe) + 0.5 * zscore(fcf_yield)"},
            filing_delay_days=45,
            country_sector_neutral=True,
            orthogonalize_groups="lowdin",
            include_all_representations=True,
        )
        print("Factors computed:", scores["num_factors_computed"], "Groups:", scores["group_names"])

        # 3. Screen candidates with Benjamini-Hochberg FDR + Deflated Sharpe Ratio firewall
        screen = client.factors.screen(
            close=close,
            tickers=tickers,
            market_caps=caps,
            sector_ids=sectors,
            country_ids=countries,
            fundamentals=fundamentals,
            primary_horizon=5,
            fdr_alpha=0.10,
        )
        print("Orthogonal alpha survivors:", [s["factor"] for s in screen["orthogonal_survivors"]])

        # 4. Closed-loop Merkle-certified Factor-to-Portfolio pipeline
        pipe = client.factors.pipeline(
            close=close,
            tickers=tickers,
            market_caps=caps,
            sector_ids=sectors,
            fundamentals=fundamentals,
            hybrid_stat_factors=2,
            risk_aversion=3.0,
            w_max=0.20,
        )
        print(
            "Pipeline:",
            pipe["status"],
            "KKT Verified:",
            pipe["certificate"]["verified"],
            "Merkle Root:",
            pipe["merkle_provenance_root"][:16],
        )


if __name__ == "__main__":
    main()
