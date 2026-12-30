# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for client.valuation resource in the public SDK."""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from conicfolio.client import ConicFolioClient


def _mock_resp(payload: dict) -> MagicMock:
    resp = MagicMock()
    resp.json.return_value = payload
    resp.headers = {"X-Request-ID": "req_val_test"}
    return resp


def test_valuation_resource_routes_all_models(monkeypatch: pytest.MonkeyPatch) -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    calls: list[tuple[str, str, dict]] = []

    def fake_request(method: str, url: str, json_payload=None, idempotency_key=None):
        calls.append((method, url, dict(json_payload or {})))
        return _mock_resp({"status": "VALUATION_CERTIFIED", "value_per_share": 42.5})

    monkeypatch.setattr(client, "_request", fake_request)

    r1 = client.valuation.cost_of_capital(
        risk_free_rate=0.04,
        mature_market_erp=0.045,
        unlevered_beta=1.0,
        market_cap=50_000.0,
        total_debt=10_000.0,
        marginal_tax_rate=0.25,
    )
    assert r1["status"] == "VALUATION_CERTIFIED"
    assert calls[0][1].endswith("/v1/valuation:cost_of_capital")

    client.valuation.intrinsic(model="fcff_dcf", base_revenue=1000.0)
    assert calls[1][1].endswith("/v1/valuation:intrinsic")
    assert calls[1][2]["model"] == "fcff_dcf"

    client.valuation.real_options(option_type="equity_as_call_distressed", underlying_value=800.0)
    assert calls[2][1].endswith("/v1/valuation:real_options")

    client.valuation.relative(cost_of_equity=0.095, wacc=0.085)
    assert calls[3][1].endswith("/v1/valuation:relative")

    client.valuation.monte_carlo(base_revenue=1000.0, num_simulations=2000)
    assert calls[4][1].endswith("/v1/valuation:monte_carlo")
    assert calls[4][2]["model"] == "monte_carlo_dcf"

    client.valuation.implied_erp(index_level=5800.0, base_cash_yield=0.034)
    assert calls[5][1].endswith("/v1/valuation:monte_carlo")
    assert calls[5][2]["model"] == "implied_erp"

    client.valuation.reverse_dcf(base_revenue=1000.0, current_share_price=28.0, shares_outstanding=100.0)
    assert calls[6][1].endswith("/v1/valuation:reverse_dcf")

    client.valuation.lifecycle(revenue_growth_rate=0.35, operating_margin=0.05, reinvestment_rate=0.80)
    assert calls[7][1].endswith("/v1/valuation:intrinsic")
    assert calls[7][2]["model"] == "corporate_lifecycle"


def test_agents_resource_routes_tools_firewall_and_pipeline(monkeypatch: pytest.MonkeyPatch) -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    calls: list[tuple[str, str, dict]] = []

    def fake_request(method: str, url: str, json_payload=None, idempotency_key=None):
        calls.append((method, url, dict(json_payload or {})))
        if "/v1/agents/tools" in url:
            return _mock_resp({"status": "READY", "provider": "openai", "tools": [{"type": "function"}]})
        if "verify_and_repair" in url:
            return _mock_resp({"status": "FIREWALL_CERTIFIED", "verdict": "REJECTED_MANDATE_BREACH"})
        return _mock_resp({"status": "PIPELINE_CERTIFIED", "merkle_proof": {"verified": True}})

    monkeypatch.setattr(client, "_request", fake_request)

    schemas = client.agents.get_tool_schemas(provider="openai")
    assert schemas["status"] == "READY"
    assert calls[0][0] == "GET"
    assert "/v1/agents/tools?provider=openai" in calls[0][1]

    fw = client.agents.verify_and_repair(
        proposed_weights=[0.7, 0.4],
        expected_returns=[0.10, 0.08],
        covariance_matrix=[[0.04, 0.01], [0.01, 0.03]],
    )
    assert fw["status"] == "FIREWALL_CERTIFIED"
    assert calls[1][1].endswith("/v1/portfolio:verify_and_repair")

    pipe = client.agents.valuation_to_portfolio(
        assets=[{"ticker": "AAA"}, {"ticker": "BBB"}],
        covariance_matrix=[[0.04, 0.01], [0.01, 0.03]],
    )
    assert pipe["status"] == "PIPELINE_CERTIFIED"
    assert calls[2][1].endswith("/v1/portfolio:valuation_to_portfolio")


def test_options_resource_routes_and_show_charts(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    import base64

    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    calls: list[tuple[str, str, dict]] = []
    fake_png_b64 = base64.b64encode(b"\x89PNG\r\n\x1a\nfake").decode("ascii")

    def fake_request(method: str, url: str, json_payload=None, params=None, idempotency_key=None):
        calls.append((method, url, dict(json_payload or {})))
        if url.endswith("/v1/options/models"):
            return _mock_resp({"status": "OK", "total_models": 19, "models": []})
        if url.endswith("/v1/options:dashboard"):
            return _mock_resp(
                {
                    "status": "DASHBOARD_CERTIFIED",
                    "dashboard_image": {"panel_count": 6, "master_dashboard_png_base64": fake_png_b64},
                }
            )
        if url.endswith("/v1/options:implied_vol_surface"):
            return _mock_resp({"status": "SURFACE_CERTIFIED", "butterfly_arbitrage_free": True})
        if url.endswith("/v1/options:strategy"):
            return _mock_resp(
                {
                    "status": "STRATEGY_CERTIFIED",
                    "dashboard_image": {"panel_count": 6, "strategy_dashboard_png_base64": fake_png_b64},
                }
            )
        if url.endswith("/v1/options:chain_analytics"):
            return _mock_resp(
                {
                    "status": "CHAIN_CERTIFIED",
                    "dashboard_image": {"panel_count": 6, "chain_dashboard_png_base64": fake_png_b64},
                }
            )
        if url.endswith("/v1/options:optimize_strategy"):
            return _mock_resp({"status": "OPTIMIZER_CERTIFIED", "recommended_strategies": []})
        if url.endswith("/v1/options:hedge_adjust"):
            return _mock_resp({"status": "HEDGE_CERTIFIED", "delta_reduction_pct": 99.5})
        return _mock_resp({"status": "OPTION_CERTIFIED", "price": 12.34})

    monkeypatch.setattr(client, "_request", fake_request)

    assert client.options.models()["total_models"] == 19
    assert client.options.price({"model": "heston", "spot": 100.0, "strike": 100.0})["status"] == "OPTION_CERTIFIED"
    assert client.options.compare_models({"spot": 100.0, "strike": 100.0, "maturity": 1.0})["status"] == "OPTION_CERTIFIED"
    assert client.options.implied_vol_surface({"spot": 100.0, "slices": []})["status"] == "SURFACE_CERTIFIED"

    out_png = tmp_path / "dash.png"
    res = client.options.show_charts({"spot": 100.0, "strike": 100.0, "maturity": 1.0}, save_path=str(out_png), show=False)
    assert res["status"] == "DASHBOARD_CERTIFIED"
    assert out_png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

    strat_png = tmp_path / "strat.png"
    res_s = client.options.show_strategy_charts({"spot": 24500.0, "strategy_template": "iron_condor"}, save_path=str(strat_png), show=False)
    assert res_s["status"] == "STRATEGY_CERTIFIED"
    assert strat_png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

    chain_png = tmp_path / "chain.png"
    res_c = client.options.show_chain_charts({"spot": 24500.0, "maturity": 0.06, "chain": []}, save_path=str(chain_png), show=False)
    assert res_c["status"] == "CHAIN_CERTIFIED"
    assert chain_png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

    assert client.options.optimize_strategy({"spot": 24500.0, "market_view": "neutral_income"})["status"] == "OPTIMIZER_CERTIFIED"
    assert client.options.hedge_adjust({"spot": 24500.0, "current_legs": [], "hedge_instruments": []})["status"] == "HEDGE_CERTIFIED"


def test_institutions_resource_all_eight_verticals(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    import base64

    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    fake_png_b64 = base64.b64encode(b"\x89PNG\r\n\x1a\ninst").decode("ascii")

    def fake_request(method: str, url: str, json_payload=None, params=None, idempotency_key=None):
        if url.endswith("/v1/institutions/catalog"):
            return _mock_resp({"status": "OK", "total_verticals": 8, "verticals": []})
        return _mock_resp(
            {
                "status": "INSTITUTION_CERTIFIED",
                "vertical": url.split(":")[-1],
                "dashboard_image": {"dashboard_png_base64": fake_png_b64},
            }
        )

    monkeypatch.setattr(client, "_request", fake_request)

    assert client.institutions.catalog()["total_verticals"] == 8
    for method_name in (
        "asset_manager_os",
        "asset_servicer_os",
        "bank_broker_os",
        "corporate_treasury_os",
        "insurer_alm_os",
        "pension_ldi_os",
        "private_markets_os",
        "wealth_manager_os",
    ):
        res = getattr(client.institutions, method_name)({"dummy": 1})
        assert res["status"] == "INSTITUTION_CERTIFIED"

    out_png = tmp_path / "inst.png"
    res_p = client.institutions.show_charts("insurer_alm_os", {"dummy": 1}, save_path=str(out_png), show=False)
    assert res_p["status"] == "INSTITUTION_CERTIFIED"
    assert out_png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
