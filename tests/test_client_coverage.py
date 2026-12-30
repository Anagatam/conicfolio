# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Comprehensive unit tests covering ConicFolioClient resources, AsyncConicClient, retries, validation & cookbook edge branches."""

from __future__ import annotations

import asyncio
import importlib
import importlib.util
import os
import sys
from unittest.mock import MagicMock, patch

import numpy as np
import pandas as pd
import pytest

SDK_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _get_sdk():
    try:
        import conicfolio as cf

        if os.path.abspath(os.path.dirname(cf.__file__)) == os.path.join(SDK_ROOT, "conicfolio"):
            return cf
    except ImportError:
        pass
    pkg_dir = os.path.join(SDK_ROOT, "conicfolio")
    spec = importlib.util.spec_from_file_location(
        "conicfolio_cov_alias",
        os.path.join(pkg_dir, "__init__.py"),
        submodule_search_locations=[pkg_dir],
    )
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["conicfolio_cov_alias"] = mod
    spec.loader.exec_module(mod)
    return mod


sdk = _get_sdk()


def _mock_resp(status: int = 200, payload: dict | None = None, text: str = "err", headers: dict | None = None):
    resp = MagicMock()
    resp.status_code = status
    resp.headers = headers or {"X-Request-ID": "req_123", "content-type": "application/json"}
    resp.text = text
    resp.json.return_value = payload if payload is not None else {}
    return resp


@patch("requests.request")
def test_unified_client_lifecycle_and_all_namespaces(mock_req):
    def side_effect(method, url, headers=None, json=None, timeout=15.0):
        if "/v1/health" in url:
            return _mock_resp(200, {"status": "healthy"})
        if "/v1/auth/verify-key" in url:
            return _mock_resp(200, {"valid": True})
        if "/v1/usage" in url:
            return _mock_resp(200, {"remaining": 50})
        if "/v1/models" in url:
            return _mock_resp(200, {"public_models": {"risk_parity": ["erc"]}})
        if "/v1/metrics" in url:
            return _mock_resp(200, {"p99_ms": 0.45})
        if "/v1/admin/reload" in url:
            return _mock_resp(200, {"reloaded": True})
        if "/v1/admin/revoke-key" in url:
            return _mock_resp(200, {"revoked": True})
        if "/v1/catalog/algorithms" in url:
            return _mock_resp(200, {"count": 1, "algorithms": []})
        if "/v1/catalog/recommend" in url:
            return _mock_resp(200, {"recommended_tier": "part1_public"})
        if "/v1/public/cross-industry/solve" in url:
            return _mock_resp(200, {"status": "OPTIMAL", "num_bins": 2})
        if url.endswith("/v1/public/jobs"):
            return _mock_resp(200, {"job_id": "job_1"})
        if "/v1/public/jobs/job_1" in url:
            return _mock_resp(200, {"job_id": "job_1", "status": "COMPLETED"})
        if url.endswith("/v1/public/studies"):
            return _mock_resp(200, {"study_id": "st_1"})
        if "/v1/public/studies/st_1/ask" in url:
            return _mock_resp(200, {"suggestions": [[0.1, 0.2]]})
        if "/v1/public/studies/st_1/tell" in url:
            return _mock_resp(200, {"best_x": [0.1, 0.2], "best_value": 0.05})
        if "/v1/public/studies/st_1" in url:
            return _mock_resp(200, {"study_id": "st_1", "trials": 1})
        return _mock_resp(200, {"weights": [0.5, 0.5], "solve_time_ms": 0.2, "effective_assets": 2.0})

    mock_req.side_effect = side_effect

    with sdk.ConicFolioClient(api_key="cf_test", base_url="https://api.example.com") as client:
        assert client.connect(verify_key=True)["key"]["valid"] is True
        assert client.reload(remote=True, purge_windows=True, clear_idempotency=True)["server_reload"]["reloaded"] is True

        # Portfolio resource & direct solve variants
        cov = np.array([[0.04, 0.01], [0.01, 0.09]])
        rets = np.random.default_rng(3).normal(0.0, 0.01, size=(12, 2))
        w = client.portfolio.fit_predict(rets, model="min_variance", idempotency_key="idem_1")
        assert len(w) == 2
        assert "weights" in client.portfolio.optimize(covariance_matrix=cov, expected_returns=[0.05, 0.06])
        assert "weights" in client.solve(cov)
        assert "weights" in client.solve(rets)
        assert client.solve("bin_packing", item_sizes=[5, 5], bin_capacity=10)["num_bins"] == 2

        df = pd.DataFrame({"A": [100.0, 101.0, 102.0, 103.0], "B": [50.0, 50.5, 51.0, 51.5]})
        df_res = client.portfolio.solve_dataframe(df, is_prices=True)
        assert set(df_res["allocation"].keys()) == {"A", "B"}

        # Industries, Studies, Catalog, Telemetry, Admin
        assert client.industries.solve("bin_packing", item_sizes=[6, 4])["num_bins"] == 2
        assert client.industries.submit_job("bin_packing")["job_id"] == "job_1"
        assert client.industries.wait_for_job("job_1")["status"] == "COMPLETED"

        st = client.studies.create(bounds=[(-1.0, 1.0), (-1.0, 1.0)])
        assert client.studies.ask(st.study_id) == [[0.1, 0.2]]
        assert client.studies.tell(st.study_id, [0.1, 0.2], 0.05)["best_value"] == 0.05
        assert client.studies.get(st.study_id)["study_id"] == "st_1"
        assert st.get()["study_id"] == "st_1"
        assert len(st.fit_predict(lambda x: float(np.sum(x**2)), n_trials=1)) == 2
        assert st.solve(lambda x: float(np.sum(x**2)), n_trials=1)["best_value"] == 0.05
        st.reset()

        assert "public_models" in client.catalog.models()
        assert client.catalog.algorithms(industry="finance", tier="part1_public")["count"] == 1
        assert client.catalog.recommend(industry="finance")["recommended_tier"] == "part1_public"

        assert client.telemetry.health()["status"] == "healthy"
        assert client.telemetry.usage()["remaining"] == 50
        assert client.telemetry.metrics()["p99_ms"] == 0.45

        assert client.admin.reload(purge_windows=True)["reloaded"] is True
        assert client.admin.revoke_key("k_old")["revoked"] is True


@patch("requests.request")
def test_validation_retries_async_and_wrappers(mock_req):
    # Test client-side ValidationErrors
    bad_client = sdk.ConicFolioClient(endpoint_url="ftp://invalid.url/solve")
    with pytest.raises(sdk.ValidationError):
        bad_client.validate()

    good_client = sdk.ConicFolioClient(base_url="https://api.example.com")
    with pytest.raises(sdk.ValidationError):
        good_client.validate(X=np.array([1.0, 2.0]))
    with pytest.raises(sdk.ValidationError):
        good_client.validate(X=np.array([[np.nan, 1.0]]))
    with pytest.raises(sdk.ValidationError):
        good_client.validate(X=np.array([[1.0, 2.0]]), y=np.array([np.inf, 1.0]))
    with pytest.raises(sdk.ValidationError):
        good_client.optimize()
    with pytest.raises(RuntimeError):
        good_client.predict()

    # Remaining thin-client wrappers
    mock_req.return_value = _mock_resp(200, {"weights": [0.5, 0.5], "solve_time_ms": 0.1, "effective_assets": 2.0})
    r = np.random.default_rng(4).normal(0.0, 0.01, size=(10, 2))
    for est in [
        sdk.RelativisticValueAtRiskPortfolio(),
        sdk.EntropicDrawdownAtRiskPortfolio(),
        sdk.EntropyPoolingPortfolio(),
        sdk.KellyPortfolio(),
        sdk.CriticalLineAlgorithm(),
        sdk.MaximumDiversification(),
        sdk.MaximumDecorrelation(),
        sdk.OnlinePortfolioSelection(),
    ]:
        assert len(est.fit_predict(r)) == 2

    # AsyncConicClient mocked via sys.modules["httpx"]
    class _FakeHttpxResp:
        def __init__(self, status_code: int, payload: dict | None = None, text: str = "err"):
            self.status_code = status_code
            self._payload = payload or {}
            self.text = text

        def json(self):
            return self._payload

    class _FakeAsyncClient:
        next_resp = _FakeHttpxResp(200, {"weights": [0.5, 0.5]})

        def __init__(self, timeout=15.0):
            self.timeout = timeout

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc_val, exc_tb):
            return None

        async def post(self, url, json=None, headers=None):
            return self.next_resp

    fake_httpx = MagicMock()
    fake_httpx.AsyncClient = _FakeAsyncClient
    with patch.dict(sys.modules, {"httpx": fake_httpx}):
        async_client = sdk.AsyncConicClient(model_name="risk_parity")
        cov_2 = np.array([[0.04, 0.01], [0.01, 0.09]])
        w_async = asyncio.run(async_client.fit_predict(cov_2, y=np.array([0.05, 0.06])))
        assert len(w_async) == 2

        for code, exc_cls in [
            (429, sdk.RateLimitError),
            (403, sdk.TierLimitError),
            (400, sdk.ValidationError),
            (500, sdk.ConicFolioAPIError),
        ]:
            _FakeAsyncClient.next_resp = _FakeHttpxResp(code)
            with pytest.raises(exc_cls):
                asyncio.run(async_client.solve(r))

    # CrossIndustryClient helpers + timeout
    ci = sdk.CrossIndustryClient(base_url="https://api.example.com")
    with pytest.raises(RuntimeError):
        ci.predict()
    mock_req.return_value = _mock_resp(200, {"status": "OPTIMAL", "job_id": "j2"})
    ci.fit("bin_packing", item_sizes=[3, 7])
    assert ci.predict()["status"] == "OPTIMAL"
    mock_req.return_value = _mock_resp(200, {"job_id": "j2", "status": "COMPLETED"})
    assert ci.submit_job("bin_packing")["job_id"] == "j2"
    assert ci.wait_for_job("j2")["status"] == "COMPLETED"
    mock_req.return_value = _mock_resp(200, {"status": "PENDING"})
    with pytest.raises(TimeoutError):
        ci.wait_for_job("job_pending", timeout_s=0.02, poll_interval_s=0.01)

    mock_req.return_value = _mock_resp(200, {"study_id": "st_empty"})
    st_empty = sdk.OptimizationStudyClient(bounds=[(-1.0, 1.0)], base_url="https://api.example.com")
    with pytest.raises(RuntimeError):
        st_empty.predict()

    # 400 validation error & 429 retry with backoff mocked
    mock_req.return_value = _mock_resp(400, {"detail": "Bad input"})
    with pytest.raises(sdk.ValidationError):
        good_client.health()

    with patch("time.sleep"):
        mock_req.side_effect = [
            _mock_resp(429, {"detail": {"retry_after_seconds": 0}}),
            _mock_resp(200, {"status": "healthy"}),
        ]
        c_retry = sdk.ConicFolioClient(base_url="https://api.example.com", max_retries=1, retry_on_429=True)
        assert c_retry.health()["status"] == "healthy"


def test_cookbook_edge_branches_and_helpers():
    cb_mod = sdk.cookbook if sdk.cookbook is not None else importlib.import_module("conicfolio.cookbook")
    helpers = importlib.import_module(f"{cb_mod.__name__}._helpers")

    assert helpers.normalize_status(None) == "UNKNOWN"
    assert helpers.normalize_status("infeasible") == "INFEASIBLE"

    # PowerSystemsUnitCommitment with ramp_limit
    uc = cb_mod.PowerSystemsUnitCommitment.schedule(
        demand=np.array([50.0, 90.0, 60.0]),
        p_min=np.array([10.0, 10.0]),
        p_max=np.array([60.0, 60.0]),
        cost_fixed=np.array([100.0, 120.0]),
        cost_marginal=np.array([20.0, 25.0]),
        ramp_limit=np.array([35.0, 35.0]),
    )
    assert uc["status"] == "OPTIMAL"

    # NonparametricConvexDensity
    rng = np.random.default_rng(10)
    dens = cb_mod.NonparametricConvexDensity.estimate_density(rng.normal(0.0, 1.0, size=12))
    assert dens["status"] == "OPTIMAL"
    assert len(dens["density_estimates"]) == 12

    # Canonical log-sum-exp, geometric mean & IIS empty check
    lse = cb_mod.ExponentialConeRecipes.minimize_log_sum_exp(np.array([[1.0], [-1.0]]), np.zeros(2))
    assert lse["status"] == "OPTIMAL"
    gm = cb_mod.GeometricAndHarmonicMeanRecipes.maximize_geometric_mean(budget=4.0, n=4)
    assert gm["status"] == "OPTIMAL"
    iis_empty = cb_mod.InfeasibilityDiagnosticsIIS.isolate_conflicts(np.empty((0, 2)), np.empty(0))
    assert iis_empty["iis_size"] == 0


@patch("requests.request")
def test_cookbook_and_keys_resources(mock_req):
    mock_req.side_effect = [
        _mock_resp(200, {"count": 39, "recipes": [{"recipe": "MeanVarianceSOCP.optimize"}]}),
        _mock_resp(200, {"status": "success", "recipe": "SecondOrderCone.solve_socp_ball_constraint", "result": {"status": "OPTIMAL"}}),
        _mock_resp(200, {"status": "issued", "api_key": "cf_live_issued_free_key", "tier": "free"}),
    ]
    client = sdk.ConicFolioClient(base_url="https://api.example.com")
    recs = client.cookbook.recipes(category="portfolio_recipes")
    assert recs["count"] == 39

    res = client.cookbook.solve(
        "SecondOrderCone.solve_socp_ball_constraint",
        c=np.array([1.0, 2.0]),
        A_list=[np.eye(2)],
        b_list=[np.zeros(2)],
        d_list=[2.0],
        meta={"arr": np.array([1, 2]), "scalar": np.float64(3.0)},
    )
    assert res["result"]["status"] == "OPTIMAL"

    issued = client.keys.issue("dev@example.com", name="Dev User", organization="Quant Lab")
    assert issued["tier"] == "free"
    assert client.api_key == "cf_live_issued_free_key"
