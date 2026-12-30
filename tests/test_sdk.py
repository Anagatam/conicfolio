# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
Comprehensive Unit & Optional Live FastAPI Integration Tests for `public-sdk`
=============================================================================
Loads `public-sdk/conicfolio` cleanly and verifies serialization, typed
exceptions, retries, Ask/Tell studies, data loading & optional API gateway tests.
"""

from __future__ import annotations

import importlib
import importlib.util
import os
import sys
from unittest.mock import MagicMock, patch

import numpy as np
import pandas as pd
import pytest

SDK_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPO_ROOT = os.path.abspath(os.path.join(SDK_ROOT, ".."))


def _load_public_sdk():
    """Import `public-sdk/conicfolio`, falling back to alias only inside monorepo root."""
    try:
        import conicfolio as cf

        if os.path.abspath(os.path.dirname(cf.__file__)) == os.path.join(SDK_ROOT, "conicfolio"):
            return cf
    except ImportError:
        pass
    pkg_dir = os.path.join(SDK_ROOT, "conicfolio")
    spec = importlib.util.spec_from_file_location(
        "public_conicfolio",
        os.path.join(pkg_dir, "__init__.py"),
        submodule_search_locations=[pkg_dir],
    )
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["public_conicfolio"] = mod
    spec.loader.exec_module(mod)
    return mod


sdk = _load_public_sdk()


def test_public_sdk_data_loader():
    df = sdk.load_market_data(n_assets=5)
    assert isinstance(df, pd.DataFrame)
    assert df.shape[1] == 5
    assert df.shape[0] > 100

    df_alias = sdk.load_real_market_universe(n_assets=3)
    assert df_alias.shape[1] == 3


@patch("pandas.read_parquet")
def test_public_sdk_data_loader_parquet_connector(mock_read_parquet):
    dates = pd.date_range("2024-01-01", periods=10, freq="B")
    fake_df = pd.DataFrame(np.full((10, 4), 0.001), index=dates, columns=pd.Index(["A", "B", "C", "D"]))
    mock_read_parquet.return_value = fake_df

    payload = sdk.load_from_parquet("dummy.parquet", is_prices=False)
    assert payload["tickers"] == ["A", "B", "C", "D"]
    assert len(payload["returns_matrix"]) == 10
    mock_read_parquet.assert_called_once()


def test_base_estimator_get_and_set_params():
    est = sdk.BaseEstimator()
    est.model_name = "test_model"
    est.parameters = {"param1": 10}

    params = est.get_params()
    assert params["model_name"] == "test_model"
    assert params["param1"] == 10

    est.set_params(param1=20, param2="new")
    assert est.parameters["param1"] == 20
    assert est.parameters["param2"] == "new"

    est.set_params(model_name="updated_model")
    assert est.model_name == "updated_model"

    est2 = sdk.BaseEstimator()
    est2.set_params(extra_param=123)
    assert est2.parameters["extra_param"] == 123


def test_set_api_endpoint():
    sdk.set_api_endpoint("https://custom.endpoint.com/solve")
    client = sdk.RiskParity()
    assert client.endpoint_url == "https://custom.endpoint.com/solve"
    sdk.set_api_endpoint("https://api.conicfolio.com/v1/optimize/solve")


def test_predict_unfitted_raises():
    client = sdk.RiskParity()
    with pytest.raises(RuntimeError, match="Model is not fitted"):
        client.predict()


def test_model_subclasses_init():
    hrp = sdk.HierarchicalRiskParity(linkage="single")
    assert hrp.model_name == "hrp"
    assert hrp.parameters.get("linkage") == "single"

    herc = sdk.HierarchicalEqualRiskContribution(n_clusters=4)
    assert herc.model_name == "herc"
    assert herc.parameters.get("n_clusters") == 4

    nco = sdk.NestedClusteredOptimization(n_clusters=5)
    assert nco.model_name == "nco"
    assert nco.parameters.get("n_clusters") == 5

    cp_client = sdk.ConicPortfolio(objective="cvar")
    assert cp_client.model_name == "cvar"


@patch("requests.request")
def test_public_sdk_risk_parity_serialization_and_wrappers(mock_req):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {
        "status": "OPTIMAL_CERTIFIED",
        "solve_time_ms": 0.28,
        "weights": [0.5, 0.5],
        "effective_assets": 2.0,
        "rate_limit": {"remaining_requests": 59},
    }
    mock_req.return_value = mock_resp

    sdk.set_api_key("cf_live_mock_test_key")
    cov = np.array([[0.04, 0.01], [0.01, 0.09]])

    model = sdk.RiskParity()
    model.fit(cov)
    assert mock_req.called
    _, kwargs = mock_req.call_args
    assert kwargs["headers"]["X-API-Key"] == "cf_live_mock_test_key"
    assert kwargs["json"]["model"] == "risk_parity"
    assert model.weights_ is not None
    assert len(model.weights_) == 2
    assert model.predict() is not None

    for cls_obj, expected_key in [
        (sdk.EntropicValueAtRiskPortfolio(alpha=0.05), "evar"),
        (sdk.WassersteinDRO(epsilon=0.02), "wasserstein_dro"),
        (sdk.BenchmarkTracking(), "benchmark_tracking"),
        (sdk.BlackLittermanPortfolio(), "black_litterman"),
        (sdk.NonConvexPortfolio(optimizer="cmaes"), "metaheuristic_portfolio"),
    ]:
        cls_obj.fit(np.random.default_rng(1).normal(0.0, 0.01, size=(10, 2)))
        assert mock_req.call_args[1]["json"]["model"] == expected_key


@patch("requests.request")
def test_fit_returns_matrix_and_expected_returns(mock_req):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {
        "weights": [0.4, 0.6],
        "solve_time_ms": 0.15,
        "effective_assets": 1.9,
    }
    mock_req.return_value = mock_resp

    returns = np.random.randn(100, 2)
    expected_ret = np.array([0.05, 0.08])

    client = sdk.ConicPortfolio(objective="max_sharpe", api_key="my_key")
    weights = client.fit_predict(returns, y=expected_ret)

    assert len(weights) == 2
    _, kwargs = mock_req.call_args
    assert "returns_matrix" in kwargs["json"]
    assert "expected_returns" in kwargs["json"]


@patch("requests.request")
def test_public_sdk_typed_rate_and_validation_errors(mock_req):
    mock_resp = MagicMock()
    mock_resp.status_code = 429
    mock_resp.headers = {"content-type": "application/json"}
    mock_resp.json.return_value = {"detail": {"retry_after_seconds": 45}}
    mock_req.return_value = mock_resp

    model = sdk.RiskParity(max_retries=0)
    with pytest.raises(sdk.RateLimitError) as exc_info:
        model.fit(np.eye(3))
    assert "Rate limit exceeded" in str(exc_info.value)

    mock_resp_403 = MagicMock()
    mock_resp_403.status_code = 403
    mock_resp_403.text = "Tier limit exceeded"
    mock_req.return_value = mock_resp_403
    with pytest.raises(sdk.TierLimitError):
        model.fit(np.eye(3))


@patch("requests.request")
def test_connection_and_server_error_handling(mock_req):
    import requests

    mock_req.side_effect = requests.exceptions.ConnectionError("Network down")
    model = sdk.RiskParity(max_retries=0)
    with pytest.raises(ConnectionError, match="Failed to connect"):
        model.fit(np.eye(2))

    mock_req.side_effect = None
    mock_resp = MagicMock()
    mock_resp.status_code = 500
    mock_resp.text = "Internal Server Error"
    mock_req.return_value = mock_resp
    with pytest.raises(RuntimeError, match="ConicFolio API Error \\(500\\)"):
        model.fit(np.eye(2))


def test_public_sdk_live_e2e_against_fastapi_gateway():
    """Optional monorepo integration test skipped in standalone CI."""
    if not os.path.isdir(os.path.join(REPO_ROOT, "server")):
        pytest.skip("Server backend not present in standalone SDK repo")
    fastapi_tc = pytest.importorskip("fastapi.testclient")
    if REPO_ROOT not in sys.path:
        sys.path.insert(0, REPO_ROOT)
    server_app_mod = importlib.import_module("server.app")
    app = server_app_mod.app
    limiter = server_app_mod.limiter

    limiter.minute_windows.pop("cf_free_user_123", None)
    tc = fastapi_tc.TestClient(app)

    def _bridge_request(method, url, json=None, headers=None, timeout=15.0):
        path = "/" + url.split("://", 1)[1].split("/", 1)[1] if "://" in url else url
        r = tc.request(method, path, json=json, headers=headers)
        wrap = MagicMock()
        wrap.status_code = r.status_code
        wrap.headers = r.headers
        wrap.text = r.text
        wrap.json = r.json
        return wrap

    with patch("requests.request", side_effect=_bridge_request):
        sdk.set_api_endpoint("http://testserver/v1/optimize/solve")
        sdk.set_api_key("cf_free_user_123")
        rng = np.random.default_rng(99)
        R = rng.normal(0.0005, 0.012, size=(40, 4))

        w_erc = sdk.RiskParity(covariance_estimator="marcenko_pastur").fit_predict(R)
        assert len(w_erc) == 4
        assert np.isclose(np.sum(w_erc), 1.0, atol=1e-4)

        w_evar = sdk.EntropicValueAtRiskPortfolio(alpha=0.05).fit_predict(R)
        assert len(w_evar) == 4
        assert np.isclose(np.sum(w_evar), 1.0, atol=1e-4)

        study = sdk.OptimizationStudyClient(
            bounds=[(-2.0, 2.0), (-2.0, 2.0)],
            strategy="gp_ei",
            n_startup_trials=5,
            base_url="http://testserver",
        )
        res_bo = study.optimize(lambda x: float((x[0] - 0.6) ** 2 + (x[1] + 0.4) ** 2), n_trials=14)
        assert res_bo["best_value"] < 0.08

        ci = sdk.CrossIndustryClient(base_url="http://testserver")
        bp = ci.solve("bin_packing", item_sizes=[6, 4, 5, 5], bin_capacity=10.0)
        assert bp["num_bins"] == 2
        rec = ci.recommend(industry="logistics", scale="medium")
        assert rec["recommended_tier"] == "part1_public"


@patch("requests.request")
def test_public_sdk_institutional_folioquant_10_engines(mock_req):
    """Verify all 10 Wave 1-3 institutional FolioQuant buy-side methods route to exact live endpoints."""
    seen_urls = []

    def _side_effect(method, url, json=None, headers=None, timeout=15.0):
        seen_urls.append(url)
        resp = MagicMock()
        resp.status_code = 200
        resp.headers = {"content-type": "application/json"}
        resp.json.return_value = {"status": "OPTIMAL_VERIFIED", "ok": True}
        return resp

    mock_req.side_effect = _side_effect
    client = sdk.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")
    methods = [
        ("portfolio_dcc_garch", "/v1/portfolio:dcc_garch"),
        ("portfolio_index_tracking", "/v1/portfolio:index_tracking"),
        ("portfolio_fixed_income", "/v1/portfolio:fixed_income"),
        ("portfolio_liquidity_stress", "/v1/portfolio:liquidity_stress"),
        ("portfolio_attribution", "/v1/portfolio:attribution"),
        ("portfolio_pe_pacing", "/v1/portfolio:pe_pacing"),
        ("portfolio_vc_reserves", "/v1/portfolio:vc_reserves"),
        ("portfolio_family_office", "/v1/portfolio:family_office"),
        ("portfolio_multi_prime", "/v1/portfolio:multi_prime"),
        ("portfolio_etf_basket", "/v1/portfolio:etf_basket"),
    ]
    for method_name, _ in methods:
        out = getattr(client, method_name)({"sample": True})
        assert out["status"] == "OPTIMAL_VERIFIED"

    assert seen_urls == [f"https://api.conicfolio.com{path}" for _, path in methods]


@patch("requests.request")
def test_public_sdk_factor_library_resource(mock_req):
    """Verify all client.factors.* methods route to the exact FolioQuant Factor Library REST endpoints."""
    seen = []

    def _side_effect(method, url, json=None, headers=None, timeout=15.0):
        seen.append((method, url))
        resp = MagicMock()
        resp.status_code = 200
        resp.headers = {"content-type": "application/json"}
        resp.json.return_value = {"status": "OPTIMAL_VERIFIED", "total_addressable_global_equity_items": 3480}
        return resp

    mock_req.side_effect = _side_effect
    client = sdk.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")

    assert client.factors.catalog(group="value")["total_addressable_global_equity_items"] == 3480
    assert client.factors.scores(close=np.array([[100.0, 200.0], [102.0, 198.0]]))["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.risk_model(returns=[[0.01, -0.01]], factor_exposures=[[1.0], [-1.0]])["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.alpha(factor_panels={"v": [[1.0, -1.0]]}, returns=[[0.01, -0.01]])["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.screen(close=[[100.0, 200.0], [102.0, 198.0]])["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.monitor(factor_returns=[[0.01]], factor_names=["val"])["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.index(tickers=["A", "B"], factor_exposures=[[1.0], [-1.0]], factor_names=["v"], target_factor_tilts={"v": 1.0}, factor_covariance=[[0.04]], specific_variances=[0.02, 0.02])["status"] == "OPTIMAL_VERIFIED"
    assert client.factors.pipeline(close=[[100.0, 200.0], [102.0, 198.0]])["status"] == "OPTIMAL_VERIFIED"

    assert seen == [
        ("GET", "https://api.conicfolio.com/v1/factors/catalog?group=value"),
        ("POST", "https://api.conicfolio.com/v1/factors:scores"),
        ("POST", "https://api.conicfolio.com/v1/factors:risk_model"),
        ("POST", "https://api.conicfolio.com/v1/factors:alpha"),
        ("POST", "https://api.conicfolio.com/v1/factors:screen"),
        ("POST", "https://api.conicfolio.com/v1/factors:monitor"),
        ("POST", "https://api.conicfolio.com/v1/factors:index"),
        ("POST", "https://api.conicfolio.com/v1/factors:pipeline"),
    ]


@patch("requests.request")
def test_public_sdk_backtest_resource(mock_req):
    """Verify all client.backtest.* methods route to the exact FolioQuant Backtest REST endpoints."""
    seen = []

    def _side_effect(method, url, json=None, headers=None, timeout=15.0):
        seen.append((method, url))
        resp = MagicMock()
        resp.status_code = 200
        resp.headers = {"content-type": "application/json"}
        resp.json.return_value = {"status": "BACKTEST_VERIFIED"}
        return resp

    mock_req.side_effect = _side_effect
    client = sdk.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")

    assert client.backtest.presets()["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.run(close=[[100.0], [101.0], [102.0]], target_weights=[[1.0], [1.0], [1.0]])["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.framework(close=[[100.0, 50.0]] * 30)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.cpcv(strategy_returns=[[0.01, -0.01]] * 30)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.capacity(close=[[100.0]] * 5, target_weights=[[1.0]] * 5, volume=[[1e6]] * 5)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.stress(close=[[100.0]] * 5, target_weights=[[1.0]] * 5)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.derivatives(n_bars=10)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.microstructure(open_prices=[100.0, 101.0], high_prices=[102.0, 102.0], low_prices=[99.0, 100.0], close_prices=[101.0, 101.5], volumes=[1e5, 1e5], orders=[{"quantity": 100}])["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.tax_fx_ledger(close=[[100.0]] * 3, target_weights=[[1.0]] * 3)["status"] == "BACKTEST_VERIFIED"
    assert client.backtest.optimize_params(close=[[100.0, 50.0]] * 60)["status"] == "BACKTEST_VERIFIED"

    assert seen == [
        ("GET", "https://api.conicfolio.com/v1/backtest/presets"),
        ("POST", "https://api.conicfolio.com/v1/backtest:run"),
        ("POST", "https://api.conicfolio.com/v1/backtest:framework"),
        ("POST", "https://api.conicfolio.com/v1/backtest:cpcv"),
        ("POST", "https://api.conicfolio.com/v1/backtest:capacity"),
        ("POST", "https://api.conicfolio.com/v1/backtest:stress"),
        ("POST", "https://api.conicfolio.com/v1/backtest:derivatives"),
        ("POST", "https://api.conicfolio.com/v1/backtest:microstructure"),
        ("POST", "https://api.conicfolio.com/v1/backtest:tax_fx_ledger"),
        ("POST", "https://api.conicfolio.com/v1/backtest:optimize_params"),
    ]


@patch("conicfolio.client.BaseAPIClient._request")
def test_folioquant_discovery_autopilot_and_goal_plan_sdk(mock_req: MagicMock) -> None:
    seen: list[tuple[str, str]] = []

    def _side_effect(method: str, url: str, **_kwargs):
        seen.append((method, url))
        resp = MagicMock()
        resp.status_code = 200
        resp.headers = {"content-type": "application/json"}
        resp.json.return_value = {"status": "OPTIMAL_VERIFIED"}
        return resp

    mock_req.side_effect = _side_effect
    client = sdk.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")

    assert client.folioquant_catalog(persona="amc_and_mutual_fund", audience="non_tech")["status"] == "OPTIMAL_VERIFIED"
    assert client.folioquant_recommend("SEBI 25% redemption stress")["status"] == "OPTIMAL_VERIFIED"
    assert client.folioquant_autopilot({"goal": "balanced_growth", "expected_returns": [0.1, 0.12], "covariance_matrix": [[0.04, 0.01], [0.01, 0.05]]})["status"] == "OPTIMAL_VERIFIED"
    assert client.folioquant_goal_plan({"initial_corpus": 5e6, "target_corpus": 3e7, "horizon_years": 12})["status"] == "OPTIMAL_VERIFIED"

    assert seen == [
        ("GET", "https://api.conicfolio.com/v1/folioquant/catalog"),
        ("POST", "https://api.conicfolio.com/v1/folioquant:recommend"),
        ("POST", "https://api.conicfolio.com/v1/folioquant:autopilot"),
        ("POST", "https://api.conicfolio.com/v1/folioquant:goal_plan"),
    ]


@patch("conicfolio.client.BaseAPIClient._request")
def test_valuation_full_model_and_excel_download_sdk(mock_req: MagicMock, tmp_path) -> None:
    import base64

    seen: list[tuple[str, str]] = []
    fake_xlsx = b"PK\x03\x04FAKE_XLSX_WORKBOOK_BYTES"

    def _side_effect(method: str, url: str, **_kwargs):
        seen.append((method, url))
        resp = MagicMock()
        resp.status_code = 200
        if url.endswith("/v1/valuation:excel"):
            resp.headers = {"content-type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
            resp.content = fake_xlsx
        else:
            resp.headers = {"content-type": "application/json"}
            resp.json.return_value = {
                "status": "VALUATION_MODEL_CERTIFIED",
                "excel_workbook": {
                    "filename": "ACME_Conicfolio_Valuation_Model.xlsx",
                    "workbook_base64": base64.b64encode(fake_xlsx).decode("ascii"),
                },
            }
        return resp

    mock_req.side_effect = _side_effect
    client = sdk.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")

    out_json_xlsx = tmp_path / "full_model.xlsx"
    res = client.valuation.full_model(
        output_path=str(out_json_xlsx),
        company_name="Acme Corp",
        ticker="ACME",
        base_revenue=5000.0,
        shares_outstanding=100.0,
        current_share_price=80.0,
    )
    assert res["status"] == "VALUATION_MODEL_CERTIFIED"
    assert out_json_xlsx.read_bytes() == fake_xlsx
    assert res["excel_workbook"]["saved_path"] == str(out_json_xlsx.resolve())

    out_bin_xlsx = tmp_path / "direct.xlsx"
    saved = client.valuation.download_excel(
        output_path=str(out_bin_xlsx),
        company_name="Acme Corp",
        ticker="ACME",
        base_revenue=5000.0,
        shares_outstanding=100.0,
        current_share_price=80.0,
    )
    assert saved == str(out_bin_xlsx.resolve())
    assert out_bin_xlsx.read_bytes() == fake_xlsx
    assert client.valuation.download_excel(company_name="Acme Corp", base_revenue=5000.0, shares_outstanding=100.0, current_share_price=80.0) == fake_xlsx

    assert seen == [
        ("POST", "https://api.conicfolio.com/v1/valuation:full_model"),
        ("POST", "https://api.conicfolio.com/v1/valuation:excel"),
        ("POST", "https://api.conicfolio.com/v1/valuation:excel"),
    ]
