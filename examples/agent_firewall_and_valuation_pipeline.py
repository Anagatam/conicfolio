# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Public SDK Cookbook: AI-Agent Hallucination Firewall, Reverse DCF,
Closed-Loop Valuation-to-Portfolio Pipeline, and Multi-Provider Agent Tool Export.

Works with any autonomous AI agent stack (OpenAI, Anthropic, Google Gemini,
LangGraph, CrewAI, AutoGen, or Model Context Protocol).

Run:
    export CONICFOLIO_API_KEY="cf_live_your_api_key"
    python examples/agent_firewall_and_valuation_pipeline.py
"""

from __future__ import annotations

import os

from conicfolio import ConicFolioClient


def main() -> None:
    api_key = os.getenv("CONICFOLIO_API_KEY", "cf_live_your_api_key")
    base_url = os.getenv("CONICFOLIO_BASE_URL", "https://api.conicfolio.com")

    with ConicFolioClient(api_key=api_key, base_url=base_url) as client:
        # 1. Fetch native OpenAI / Anthropic / Gemini / MCP tool schemas in 1 line
        openai_tools = client.agents.get_tool_schemas(provider="openai")
        print(f"Exported {openai_tools['tool_count']} OpenAI function-calling tools")

        # 2. Expectations Investing Reverse DCF (market-implied growth rate)
        rev_dcf = client.valuation.reverse_dcf(
            base_revenue=10_000.0,
            current_share_price=28.0,
            shares_outstanding=1_000.0,
            horizon_years=5,
            target_operating_margin=0.24,
            sales_to_capital_ratio=2.0,
            wacc=0.088,
            terminal_growth_rate=0.035,
            marginal_tax_rate=0.25,
            terminal_roic=0.14,
            net_debt=11_500.0,
            analyst_expected_growth_cagr=0.12,
        )
        print(
            f"Reverse DCF Implied CAGR: {rev_dcf['implied_revenue_cagr'] * 100:.2f}% "
            f"(verdict={rev_dcf['expectations_verdict']}, err={rev_dcf['relative_price_error']:.2e})"
        )

        # 3. AI-Agent Hallucination Firewall: verify & repair proposed weights
        b_mat = [[0.95, 0.20], [0.85, -0.15], [0.70, 0.35], [0.60, -0.30]]
        f_mat = [[0.032, 0.004], [0.004, 0.015]]
        d_vec = [0.018, 0.016, 0.014, 0.012]

        fw = client.agents.verify_and_repair(
            proposed_weights=[0.58, 0.34, 0.14, 0.06],  # Hallucinated: sums to 1.12, breaches cap
            expected_returns=[0.15, 0.11, 0.085, 0.04],
            factor_loadings=b_mat,
            factor_covariance=f_mat,
            specific_variances=d_vec,
            universe=["QUAL_A", "NOISY_B", "CORE_C", "OVER_D"],
            risk_aversion=3.0,
            w_min=0.0,
            w_max=0.40,
            current_weights=[0.25, 0.25, 0.25, 0.25],
            max_turnover=0.18,
            sector_matrix=[[1.0, 1.0, 0.0, 0.0]],
            sector_caps=[0.55],
        )
        print(
            f"Firewall Verdict: {fw['verdict']} | Violations: {len(fw['violations'])} | "
            f"Repaired KKT Verified: {fw['repaired_portfolio']['certify_kkt']['verified']}"
        )

        # 4. Closed-Loop Fundamental Valuation -> Uncertainty-Shrunk Alpha -> KKT Portfolio
        pipeline = client.agents.valuation_to_portfolio(
            assets=[
                {
                    "ticker": "QUAL_A",
                    "current_share_price": 18.0,
                    "base_revenue": 10_000.0,
                    "shares_outstanding": 1_000.0,
                    "revenue_growth_rates": [0.14, 0.13, 0.12, 0.10, 0.08],
                    "target_operating_margin": 0.26,
                    "sales_to_capital_ratio": 2.2,
                    "wacc": 0.085,
                    "terminal_growth_rate": 0.035,
                    "net_debt": 5_000.0,
                    "growth_std": 0.012,
                },
                {
                    "ticker": "NOISY_B",
                    "current_share_price": 18.0,
                    "base_revenue": 10_000.0,
                    "shares_outstanding": 1_000.0,
                    "revenue_growth_rates": [0.14, 0.13, 0.12, 0.10, 0.08],
                    "target_operating_margin": 0.26,
                    "sales_to_capital_ratio": 2.2,
                    "wacc": 0.085,
                    "terminal_growth_rate": 0.035,
                    "net_debt": 5_000.0,
                    "growth_std": 0.11,
                },
                {
                    "ticker": "CORE_C",
                    "current_share_price": 26.0,
                    "base_revenue": 10_000.0,
                    "shares_outstanding": 1_000.0,
                    "revenue_growth_rates": [0.08, 0.07, 0.06, 0.05, 0.04],
                    "target_operating_margin": 0.22,
                    "sales_to_capital_ratio": 2.0,
                    "wacc": 0.090,
                    "terminal_growth_rate": 0.030,
                    "net_debt": 4_000.0,
                },
                {
                    "ticker": "OVER_D",
                    "current_share_price": 45.0,
                    "base_revenue": 8_000.0,
                    "shares_outstanding": 1_000.0,
                    "revenue_growth_rates": [0.04, 0.04, 0.03, 0.03, 0.03],
                    "target_operating_margin": 0.18,
                    "sales_to_capital_ratio": 1.8,
                    "wacc": 0.095,
                    "terminal_growth_rate": 0.030,
                    "net_debt": 6_000.0,
                },
            ],
            factor_loadings=b_mat,
            factor_covariance=f_mat,
            specific_variances=d_vec,
            risk_aversion=3.0,
            w_min=0.0,
            w_max=0.50,
            uncertainty_aversion=2.0,
        )
        print(
            f"Pipeline Status: {pipeline['status']} | "
            f"Merkle Proof: {pipeline['merkle_proof']['merkle_root_sha256'][:16]}..."
        )
        print("Certified Allocations:", pipeline["portfolio"]["allocations"])


if __name__ == "__main__":
    main()
