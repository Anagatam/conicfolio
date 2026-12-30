# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Comprehensive edge-case and resource tests driving conicfolio coverage to ~100%."""

from __future__ import annotations

import asyncio
import base64
import importlib
import runpy
import sys
import types
from pathlib import Path
from typing import Any, Dict, List
from unittest.mock import MagicMock, patch

import numpy as np
import pandas as pd
import pytest
import requests

import conicfolio
from conicfolio import cli
from conicfolio.client import (
    AsyncConicClient,
    BaseAPIClient,
    BaseConicClient,
    ConicFolioAPIError,
    ConicFolioClient,
    CrossIndustryClient,
    ValidationError,
    _OptionsResource,
    _request_with_retry,
    _validate_api_response,
)
from conicfolio.cookbook import _helpers
from conicfolio.cookbook.canonical_cones import ExponentialConeRecipes, SemidefiniteConeRecipes
from conicfolio.cookbook.industrial_engineering_recipes import (
    GeometricFacilityLocation,
    InfeasibilityDiagnosticsIIS,
    LownerJohnEnclosingEllipsoid,
    SpringMassMechanicalEquilibrium,
)
from conicfolio.cookbook.machine_learning_recipes import MultiNormRegression
from conicfolio.data import load_from_csv, load_from_parquet, load_from_sql, load_from_yfinance, prepare_market_inputs


def _mock_resp(payload: Any, status_code: int = 200, text: str = "ok") -> MagicMock:
    resp = MagicMock()
    resp.status_code = status_code
    resp.text = text
    resp.json.return_value = payload
    return resp


def test_init_optional_cookbook_import_error() -> None:
    orig_import = __import__

    def fake_import(name: str, *args: Any, **kwargs: Any) -> Any:
        if name == "conicfolio.cookbook" or (args and len(args) >= 3 and args[2] and "cookbook" in args[2]):
            raise ImportError("no cvxpy")
        return orig_import(name, *args, **kwargs)

    saved = sys.modules.pop("conicfolio.cookbook", None)
    try:
        with patch("builtins.__import__", side_effect=fake_import):
            reloaded = importlib.reload(conicfolio)
            assert reloaded.cookbook is None
    finally:
        if saved is not None:
            sys.modules["conicfolio.cookbook"] = saved
        importlib.reload(conicfolio)


def test_cli_edge_branches(capsys: pytest.CaptureFixture[str]) -> None:
    orig_import = importlib.import_module

    def fake_import(name: str) -> Any:
        if name == "clarabel":
            raise ImportError("missing clarabel")
        return orig_import(name)

    with patch("conicfolio.cli.importlib.import_module", side_effect=fake_import):
        deps = cli._check_optional_dependencies()
        assert deps["clarabel"] == "not installed"

    with patch.dict(sys.modules, {"conicfolio.cookbook": None}):
        res = cli.cmd_cookbook()
        assert res["status"] == "missing_optional_extra"

    assert cli.main(["info"]) == 0
    assert "conicfolio" in capsys.readouterr().out

    assert cli.main([]) == 0
    assert "usage:" in capsys.readouterr().out.lower()

    with patch.object(sys, "argv", ["conicfolio", "info"]), pytest.raises(SystemExit) as exc:
        runpy.run_module("conicfolio.cli", run_name="__main__")
    assert exc.value.code == 0


def test_request_with_retry_and_validation() -> None:
    with patch("conicfolio.client.requests.request", return_value=_mock_resp({"ok": True})) as req:
        resp = _request_with_retry(
            "GET",
            "https://api.conicfolio.com/v1/test",
            headers={"X-API-Key": "cf_test"},
            params={"a": "1"},
            max_retries=1,
        )
        assert resp.json() == {"ok": True}
        assert req.call_args.kwargs["params"] == {"a": "1"}

    with (
        patch("conicfolio.client.requests.request", side_effect=requests.exceptions.Timeout("boom")),
        patch("conicfolio.client.time.sleep") as sleep_mock,
        pytest.raises(ConnectionError, match="Failed to connect"),
    ):
        _request_with_retry("GET", "https://api.conicfolio.com/v1/test", headers={}, max_retries=1)
    assert sleep_mock.called

    with (
        patch("conicfolio.client.requests.request", return_value=_mock_resp({}, status_code=503, text="busy")),
        patch("conicfolio.client.time.sleep"),
        pytest.raises(ConicFolioAPIError, match="503"),
    ):
        _request_with_retry("GET", "https://api.conicfolio.com/v1/test", headers={}, max_retries=1)

    with pytest.raises(ConnectionError, match="Request failed"):
        _request_with_retry("GET", "https://api.conicfolio.com/v1/test", headers={}, max_retries=-1)

    with pytest.raises(ConicFolioAPIError, match="non-object"):
        _validate_api_response(["bad"])
    with pytest.raises(ConicFolioAPIError, match="malformed status"):
        _validate_api_response({"status": 123})
    with pytest.raises(ConicFolioAPIError, match="omitted required solver status"):
        _validate_api_response({}, require_certificate=True)
    with pytest.raises(ConicFolioAPIError, match="Malformed weights"):
        _validate_api_response({"status": "OPTIMAL", "weights": ["not-a-float"]}, require_certificate=False)
    with pytest.raises(ConicFolioAPIError, match="finite 1-D vector"):
        _validate_api_response({"status": "OPTIMAL", "weights": [1.0, float("nan")]}, require_certificate=False)
    with pytest.raises(ConicFolioAPIError, match="without a weights vector"):
        _validate_api_response(
            {"status": "OPTIMAL", "certify_kkt": {"verified": True}},
            require_certificate=True,
        )


def test_client_methods_and_error_paths(tmp_path: Path) -> None:
    api = BaseAPIClient(api_key="cf_test")
    assert api.get_params()["timeout"] == 15.0

    with patch.object(api, "_request", return_value=_mock_resp({"status": "ok"})):
        assert api.connect(verify_key=False) == {"status": "ok"}

    assert api.reset(timeout=20.0).timeout == 20.0

    conic = BaseConicClient("mvo", api_key="cf_test")
    cov = np.eye(2)
    with (
        patch.object(conic, "_request", return_value=_mock_resp({"status": "OPTIMAL"})),
        pytest.raises(ConicFolioAPIError, match="did not include portfolio weights"),
    ):
        conic.fit(cov)

    cvar = BaseConicClient("cvar", api_key="cf_test")
    with (
        patch.object(cvar, "_request", return_value=_mock_resp({"status": "OPTIMAL"})),
        pytest.raises(ConicFolioAPIError, match="did not include portfolio weights"),
    ):
        cvar.fit(np.array([[0.01, 0.02], [0.02, -0.01]]))

    ci = CrossIndustryClient(api_key="cf_test")
    with patch.object(ci, "_request", return_value=_mock_resp({"status": "OPTIMAL"})):
        assert ci.fit_predict("acopf", bus=14)["status"] == "OPTIMAL"
        assert ci.recommend(domain="energy")["status"] == "OPTIMAL"

    client = ConicFolioClient(api_key="cf_test")
    with patch.object(
        client,
        "_request",
        return_value=_mock_resp({"status": "OPTIMAL", "weights": [0.5, 0.5], "certify_kkt": {"verified": True}}),
    ):
        res = client.portfolio.solve_fast(mode="cvar", universe=["A", "B"])
        assert res["status"] == "OPTIMAL"
    with pytest.raises(ValidationError, match="unique"):
        client.portfolio.solve_fast(universe=["A", "A"])

    with (
        patch.object(client, "_request", return_value=_mock_resp(["bad"])),
        pytest.raises(ConicFolioAPIError, match="non-object"),
    ):
        client.portfolio.release_workspace("ws_1")

    df = pd.DataFrame({"A": [100.0, 101.0, 102.0], "B": [50.0, 50.5, 51.0]})
    with (
        patch.object(client.portfolio, "solve", return_value={"weights": [0.5]}),
        pytest.raises(ValidationError, match="one finite weight per ticker"),
    ):
        client.portfolio.solve_dataframe(df)

    # wait_for_job sleeping once before completing
    responses = iter([{"status": "RUNNING"}, {"status": "COMPLETED"}])
    with (
        patch.object(client.industries, "get_job", side_effect=lambda _id: next(responses)),
        patch("conicfolio.client.time.sleep") as slp,
    ):
        assert client.industries.wait_for_job("job_1", poll_interval_s=0.01)["status"] == "COMPLETED"
        assert slp.called

    # Agent tools, factors catalog, and FolioQuant catalog/recommend branches
    captured_urls: List[str] = []

    def fake_req(method: str, url: str, **_kw: Any) -> MagicMock:
        captured_urls.append(url)
        return _mock_resp({"status": "ok"})

    with patch.object(client, "_request", side_effect=fake_req):
        client.agents.get_tool_schemas(provider="openai", base_url="https://api.conicfolio.com")
        client.factors.catalog(group="momentum", search="vol", include_item_codes_sample=True)
        client.folioquant_catalog(pillar="risk", query="cvar")
        client.folioquant_recommend(query="tail risk", persona="cro")

    with (
        patch.object(client.industries, "get_job", return_value={"status": "RUNNING"}),
        patch("conicfolio.client.time.time", side_effect=[0.0, 0.1, 2.0]),
        patch("conicfolio.client.time.sleep"),
        pytest.raises(TimeoutError, match="did not finish"),
    ):
        client.industries.wait_for_job("job_t", timeout_s=1.0, poll_interval_s=0.01)

    assert any("base_url=" in u for u in captured_urls)
    assert any("search=vol" in u and "include_item_codes_sample=true" in u for u in captured_urls)

    # PNG save & show (with stubbed matplotlib)
    png_b64 = base64.b64encode(b"fake-png").decode("ascii")
    out_png = tmp_path / "dash.png"
    fake_fig = MagicMock()
    fake_ax = MagicMock()
    fake_plt = types.SimpleNamespace(
        subplots=lambda figsize=(16, 10): (fake_fig, fake_ax),
        tight_layout=MagicMock(),
        show=MagicMock(),
    )
    fake_mpimg = types.SimpleNamespace(imread=lambda _buf, format="png": np.zeros((2, 2, 3)))
    fake_mpl = types.ModuleType("matplotlib")
    fake_mpl_pyplot = types.ModuleType("matplotlib.pyplot")
    fake_mpl_pyplot.__dict__.update(fake_plt.__dict__)
    fake_mpl_image = types.ModuleType("matplotlib.image")
    fake_mpl_image.__dict__.update(fake_mpimg.__dict__)
    with (
        patch.dict(
            sys.modules,
            {"matplotlib": fake_mpl, "matplotlib.pyplot": fake_mpl_pyplot, "matplotlib.image": fake_mpl_image},
        ),
    ):
        _OptionsResource._save_and_show_b64_png(png_b64, save_path=str(out_png), show=True)
    assert out_png.read_bytes() == b"fake-png"
    assert fake_plt.show.called

    # Empty string early return + matplotlib exception branch
    _OptionsResource._save_and_show_b64_png(None, save_path=None, show=False)
    fake_bad_img = types.ModuleType("matplotlib.image")
    fake_bad_img.imread = MagicMock(side_effect=RuntimeError("render fail"))  # type: ignore[attr-defined]
    with patch.dict(
        sys.modules,
        {"matplotlib": fake_mpl, "matplotlib.pyplot": fake_mpl_pyplot, "matplotlib.image": fake_bad_img},
    ):
        _OptionsResource._save_and_show_b64_png(png_b64, save_path=None, show=True)

    # AsyncConicClient response without weights
    async_client = AsyncConicClient("mvo", api_key="cf_test")
    fake_httpx = types.ModuleType("httpx")

    class _FakeAsyncClient:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            pass

        async def __aenter__(self) -> _FakeAsyncClient:
            return self

        async def __aexit__(self, *args: Any) -> None:
            return None

        async def post(self, *args: Any, **kwargs: Any) -> MagicMock:
            return _mock_resp({"status": "OPTIMAL"})

    fake_httpx.AsyncClient = _FakeAsyncClient  # type: ignore[attr-defined]
    with (
        patch.dict(sys.modules, {"httpx": fake_httpx}),
        pytest.raises(ConicFolioAPIError, match="did not include portfolio weights"),
    ):
        asyncio.run(async_client.solve(np.eye(2)))

    # Vertical resource wrappers
    calls: List[str] = []

    def fake_post(path: str, payload: Dict[str, Any], idempotency_key: Any = None) -> Dict[str, Any]:
        calls.append(path)
        return {"status": "ok", "dashboard_image": {}}

    with (
        patch.object(client, "_post_portfolio_endpoint", side_effect=fake_post),
        patch.object(_OptionsResource, "_save_and_show_b64_png"),
    ):
        client.verticals.show_charts("v1/test:chart", {})
        client.food.route({})
        client.food.schedule({})
        client.food.network({})
        client.food.xray({})
        client.food.india_intraday_waves({})
        client.food.india_dispatch_batch({})
        client.food.india_siting({})
        client.food.india_xray({})
        client.routing.pdptw({})
        client.routing.ev({})
        client.routing.last_mile({})
        client.routing.fleet({})
        client.routing.ev_fleet({})
        client.supply_chain.cold_chain({})
        client.credit.underwrite_and_allocate({})
        client.orbitsat.show_charts("/v1/orbitsat:demo", {})
        client.aerolink.show_charts("/v1/aerolink:demo", {})
    assert len(calls) == 18

    # Client optimize validation and fit covariance path
    with pytest.raises(ValidationError, match="square matrix"):
        client.optimize(covariance_matrix=np.ones((2, 3)))
    with pytest.raises(ValidationError, match="two observations"):
        client.optimize(returns_matrix=np.ones((1, 2)))
    with pytest.raises(ValidationError, match="same assets"):
        client.optimize(covariance_matrix=np.eye(2), returns_matrix=np.ones((3, 3)))
    with (
        patch.object(client, "_request", return_value=_mock_resp({"status": "OPTIMAL"})),
        pytest.raises(ConicFolioAPIError, match="did not include portfolio weights"),
    ):
        client.optimize(covariance_matrix=np.eye(2))
    with patch.object(client, "optimize") as opt_mock:
        client.fit(np.eye(3))
        assert opt_mock.called


def test_data_connectors_and_validations(tmp_path: Path) -> None:
    df = pd.DataFrame({"A": [100.0, 102.0, 101.0], "B": [50.0, 51.0, 52.0]})

    with pytest.raises(ValueError, match="at least 1 asset column"):
        prepare_market_inputs(pd.DataFrame())
    with pytest.raises(ValueError, match="annualize_days"):
        prepare_market_inputs(df, annualize_days=0.0)
    with pytest.raises(ValueError, match="dropna_how"):
        prepare_market_inputs(df, dropna_how="bad")
    with pytest.raises(ValueError, match="unique after string"):
        prepare_market_inputs(pd.DataFrame([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]], columns=["A", "A"]))
    with pytest.raises(ValueError, match="least 2 valid"):
        prepare_market_inputs(pd.DataFrame({"A": [100.0, 101.0]}))
    with pytest.raises(ValueError, match="remain after cleaning"):
        prepare_market_inputs(
            pd.DataFrame({"A": [1.0, 2.0, 3.0], "B": [1.0, float("nan"), 3.0]}),
            is_prices=False,
            dropna_how="all",
        )
    with (
        patch("conicfolio.data.np.isfinite", side_effect=[np.array([[True]]), np.array([False])]),
        pytest.raises(ValueError, match="non-finite"),
    ):
        prepare_market_inputs(pd.DataFrame({"A": [1.0, 2.0, 3.0]}), is_prices=False)

    # SQL wide-format branch
    wide_df = pd.DataFrame({"date": ["2025-01-01", "2025-01-02", "2025-01-03"], "A": [10.0, 11.0, 12.0]})
    with patch("conicfolio.data.pd.read_sql_query", return_value=wide_df):
        out = load_from_sql(object(), "SELECT 1")
        assert out["tickers"] == ["A"]

    # Parquet branch (mock read_parquet to avoid requiring pyarrow)
    with patch("conicfolio.data.pd.read_parquet", return_value=df):
        assert load_from_parquet(str(tmp_path / "m.parquet"))["tickers"] == ["A", "B"]

    # CSV branch
    csv_path = tmp_path / "prices.csv"
    wide_df.to_csv(csv_path, index=False)
    assert load_from_csv(str(csv_path))["tickers"] == ["A"]

    # yfinance branches (empty and non-MultiIndex)
    fake_yf = types.ModuleType("yfinance")
    fake_yf.download = MagicMock(return_value=pd.DataFrame())  # type: ignore[attr-defined]
    with patch.dict(sys.modules, {"yfinance": fake_yf}), pytest.raises(ValueError, match="No market data"):
        load_from_yfinance(["AAPL"], period="1mo")

    multi_cols = pd.MultiIndex.from_product([["Close"], ["AAPL", "MSFT"]])
    multi_raw = pd.DataFrame([[100.0, 200.0], [102.0, 204.0], [104.0, 208.0]], columns=multi_cols)
    fake_yf.download = MagicMock(return_value=multi_raw)  # type: ignore[attr-defined]
    with patch.dict(sys.modules, {"yfinance": fake_yf}):
        out_yf = load_from_yfinance(["AAPL", "MSFT"], start="2025-01-01", end="2025-01-10")
        assert out_yf["tickers"] == ["AAPL", "MSFT"]

    # Duplicate timestamp index + non-finite moment overflow
    with pytest.raises(ValueError, match="timestamps must be unique"):
        prepare_market_inputs(pd.DataFrame({"A": [1.0, 2.0, 3.0]}, index=[0, 0, 1]), is_prices=False)
    with pytest.raises(ValueError, match="moments contain non-finite"):
        prepare_market_inputs(pd.DataFrame({"A": [1e200, -1e200, 1e200]}), is_prices=False)


def test_cookbook_uncovered_recipes() -> None:
    assert _helpers.to_float(None, default=3.5) == 3.5

    # ExponentialConeRecipes constrained relative entropy (with A, b)
    res_re = ExponentialConeRecipes.minimize_kl_divergence(
        np.array([0.5, 0.5]), A=np.array([[1.0, 0.0]]), b=np.array([0.4])
    )
    assert res_re["status"] == "OPTIMAL"

    # SemidefiniteConeRecipes.log_determinant_sdp
    res_ld = SemidefiniteConeRecipes.log_determinant_sdp([np.eye(2)], np.array([4.0]))
    assert res_ld["status"] == "OPTIMAL"

    # MultiNormRegression default L2 branch
    rng = np.random.default_rng(7)
    X = rng.normal(size=(12, 3))
    y = X @ np.array([1.0, -0.5, 0.2])
    res_l2 = MultiNormRegression.fit(X, y, norm_type="l2")
    assert res_l2["status"] == "OPTIMAL"

    # SpringMassMechanicalEquilibrium
    nodes = np.array([[0.0, 0.0], [1.0, 0.0]])
    res_sm = SpringMassMechanicalEquilibrium.find_equilibrium(
        nodes, [(0, 1)], np.array([10.0]), np.array([1.0]), np.array([0.0, 0.1])
    )
    assert res_sm["status"] == "OPTIMAL"

    # GeometricFacilityLocation
    pts = np.array([[0.0, 0.0], [1.0, 0.0], [5.0, 0.0], [6.0, 0.0]])
    res_fl = GeometricFacilityLocation.place_facilities(pts, num_facilities=2)
    assert res_fl["status"] == "OPTIMAL"

    # LownerJohnEnclosingEllipsoid
    res_ell = LownerJohnEnclosingEllipsoid.compute_ellipsoid(
        np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, 1.0], [0.0, -1.0]])
    )
    assert res_ell["status"] == "OPTIMAL"

    # InfeasibilityDiagnosticsIIS (including empty-subset false and exception handler)
    A_inf = np.array([[1.0], [-1.0], [1.0]])
    b_inf = np.array([0.0, -1.0, 5.0])
    res_iis = InfeasibilityDiagnosticsIIS.isolate_conflicts(A_inf, b_inf)
    assert res_iis["iis_size"] == 2
    res_single = InfeasibilityDiagnosticsIIS.isolate_conflicts(np.array([[1.0]]), np.array([1.0]))
    assert res_single["status"] == "INFEASIBLE_CONFIRMED"
    with patch("conicfolio.cookbook.industrial_engineering_recipes.cp.Problem.solve", side_effect=RuntimeError("solver boom")):
        res_exc = InfeasibilityDiagnosticsIIS.isolate_conflicts(np.array([[1.0], [-1.0]]), np.array([1.0, 1.0]))
        assert res_exc["iis_size"] == 1
