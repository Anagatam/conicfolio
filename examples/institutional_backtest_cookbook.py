# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Conicfolio Public SDK Cookbook: Institutional Event-Driven Backtest & CPCV Engine (`client.backtest`).

Demonstrates the LEAN-upgraded 5-Stage Algorithm Framework, Safe-Rust Event-Driven Simulator,
Marcos Lopez de Prado CPCV Overfitting Proof, AUM Capacity Sweep, and Stress Replay.
"""

from __future__ import annotations

import os

import numpy as np

from conicfolio import ConicfolioClient


def main() -> None:
    api_key = os.environ.get("CONICFOLIO_API_KEY", "cf_live_your_api_key")
    base_url = os.environ.get("CONICFOLIO_BASE_URL", "https://api.conicfolio.com")

    rng = np.random.default_rng(42)
    t_bars, n_assets = 180, 10
    rets = rng.normal(0.0005, 0.013, size=(t_bars, n_assets))
    close = 100.0 * np.cumprod(1.0 + rets, axis=0)
    open_p = close.copy()
    open_p[1:] = close[:-1] * (1.0 + rng.normal(0.0, 0.002, size=(t_bars - 1, n_assets)))
    high = np.maximum(open_p, close) * 1.007
    low = np.minimum(open_p, close) * 0.993
    volume = rng.uniform(5e5, 3e6, size=(t_bars, n_assets))
    tickers = [f"EQ_{i:02d}" for i in range(n_assets)]

    with ConicfolioClient(api_key=api_key, base_url=base_url) as client:
        # 1. Inspect institutional brokerage presets (US Prime, IBKR, India NSE, AMC Long-Only)
        presets = client.backtest.presets()
        print("Brokerage Presets:", list(presets["brokerage_presets"].keys()))

        # 2. Run 5-stage Modular Algorithm Framework with KKT Convex Portfolio Construction
        bt = client.backtest.framework(
            close=close,
            open_prices=open_p,
            high=high,
            low=low,
            volume=volume,
            tickers=tickers,
            universe_selection="top_liquidity",
            universe_top_k=8,
            alpha_model="factor_library_composite",
            portfolio_construction="folioquant_markowitz_kkt",
            rebalance_every_n_bars=21,
            lookback_bars=42,
            target_annual_vol=0.14,
            w_max=0.25,
            max_turnover=0.35,
            brokerage_preset="institutional_prime_us",
            initial_capital=10_000_000.0,
        )
        ps = bt["portfolio_statistics"]
        print(
            "Framework Backtest:",
            bt["status"],
            f"CAGR={ps['cagr']:.2%}",
            f"Sharpe={ps['sharpe_ratio']:.2f}",
            f"MaxDD={ps['max_drawdown']:.2%}",
            f"KKT Rate={bt['framework_summary']['kkt_certification_rate']:.0%}",
        )

        # 3. Audit candidate parameter sweep for overfitting via Purged & Embargoed CPCV
        cand_rets = rng.normal(0.0, 0.012, size=(160, 12))
        cand_rets[:, 0] = rng.normal(0.0020, 0.009, size=160)
        cpcv = client.backtest.cpcv(
            strategy_returns=cand_rets,
            n_groups=6,
            k_test_groups=2,
            purge_bars=5,
            embargo_bars=5,
        )
        print("CPCV Verdict:", cpcv["verdict"], "PBO:", cpcv["probability_backtest_overfitting"])


if __name__ == "__main__":
    main()
