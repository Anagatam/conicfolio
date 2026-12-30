# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Corporate & Asset Valuation SDK Cookbook (11 Certified Valuation Models).

Run with:
    CONICFOLIO_API_KEY="cf_live_..." python3 examples/corporate_valuation_cookbook.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.getenv("CONICFOLIO_API_KEY", "cf_live_your_api_key"))

    # 1. Bottom-Up Cost of Capital (WACC, Hamada Beta, Synthetic Rating, CRP, R&D Capitalization)
    wacc = client.valuation.cost_of_capital(
        risk_free_rate=0.042,
        mature_market_erp=0.045,
        unlevered_beta=1.10,
        market_cap=80_000.0,
        total_debt=15_000.0,
        marginal_tax_rate=0.25,
        ebit=7_500.0,
        interest_expense=750.0,
        sovereign_default_spread=0.012,
        country_exposure_lambda=0.35,
        rd_expenses_oldest_to_current=[350.0, 420.0, 510.0, 620.0, 740.0],
    )
    print(f"WACC: {wacc['wacc']*100:.2f}%, Rating: {wacc['synthetic_credit_rating']}")

    # 2. Multi-Stage FCFF DCF with Sensitivity Grid
    dcf = client.valuation.intrinsic(
        model="fcff_dcf",
        base_revenue=10_000.0,
        revenue_growth_rates=[0.18, 0.15, 0.12, 0.09, 0.06],
        operating_margins=[0.20, 0.22, 0.24, 0.25, 0.25],
        sales_to_capital_ratio=2.2,
        wacc_initial=wacc["wacc"],
        wacc_terminal=0.085,
        terminal_growth_rate=0.035,
        effective_tax_rate=0.20,
        marginal_tax_rate=0.25,
        terminal_roic=0.14,
        cash_and_marketable_securities=3_500.0,
        total_debt=15_000.0,
        shares_outstanding=1_000.0,
        current_share_price=24.0,
    )
    print(f"FCFF Intrinsic Value/Share: {dcf['value_per_share']:.2f} (MoS: {dcf['margin_of_safety_pct']:+.1f}%)")

    # 3. Correlated Monte Carlo DCF Distribution
    mc = client.valuation.monte_carlo(
        base_revenue=10_000.0,
        growth_mean=0.12,
        growth_std=0.03,
        target_margin_mean=0.24,
        target_margin_std=0.025,
        wacc_mean=0.088,
        wacc_std=0.008,
        terminal_growth_rate=0.035,
        net_debt=11_500.0,
        shares_outstanding=1_000.0,
        current_share_price=24.0,
        num_simulations=5000,
    )
    print("Monte Carlo quantiles:", mc["quantiles_value_per_share"], "P(undervalued):", mc["probability_undervalued"])

    # 4. Forward-Looking Implied Equity Risk Premium
    erp = client.valuation.implied_erp(
        index_level=5800.0,
        base_cash_yield=0.034,
        expected_earnings_growth_5y=0.085,
        risk_free_rate=0.042,
    )
    print(f"Implied Market ERP: {erp['implied_erp']*100:.2f}%")


if __name__ == "__main__":
    main()
