# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Regression tests for B01, B02, B05, and B17 in the public SDK."""

from __future__ import annotations

from unittest.mock import MagicMock

import numpy as np
import pandas as pd
import pytest

from conicfolio.client import (
    BaseConicClient,
    ConicFolioAPIError,
    ConicFolioClient,
    ValidationError,
    _uses_covariance,
)
from conicfolio.data import prepare_market_inputs


def _mock_response(payload: object) -> MagicMock:
    resp = MagicMock()
    resp.json.return_value = payload
    resp.headers = {"X-Request-ID": "req_test_fast"}
    return resp


def test_prepare_market_inputs_rejects_invalid_panels() -> None:
    # B01: partial NaN under dropna_how="all" must fail instead of returning NaN covariance
    partial = pd.DataFrame(
        [[0.01, 0.05], [0.02, 0.08], [0.03, np.nan]],
        columns=["a", "b"],
    )
    with pytest.raises(ValueError, match="Missing or non-finite"):
        prepare_market_inputs(partial, is_prices=False, annualize_days=252, dropna_how="all")

    # Duplicate tickers (exact and string-collision)
    dup = pd.DataFrame([[0.01, 0.02], [0.03, 0.04]], columns=["a", "a"])
    with pytest.raises(ValueError, match="unique"):
        prepare_market_inputs(dup, is_prices=False)

    str_dup = pd.DataFrame([[0.01, 0.02], [0.03, 0.04]], columns=[1, "1"])
    with pytest.raises(ValueError, match="unique"):
        prepare_market_inputs(str_dup, is_prices=False)

    # Zero or negative annualization
    ok = pd.DataFrame([[0.01, 0.05], [0.02, 0.08]], columns=["a", "b"])
    with pytest.raises(ValueError, match="annualize_days"):
        prepare_market_inputs(ok, is_prices=False, annualize_days=0)
    with pytest.raises(ValueError, match="annualize_days"):
        prepare_market_inputs(ok, is_prices=False, annualize_days=-1)

    # Non-positive prices
    bad_prices = pd.DataFrame([[100.0, 50.0], [0.0, 51.0], [102.0, 52.0]], columns=["a", "b"])
    with pytest.raises(ValueError, match="strictly positive"):
        prepare_market_inputs(bad_prices, is_prices=True)


def test_dataframe_preserves_asset_order_and_scenario_horizons(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dates = pd.date_range("2025-01-01", periods=6, freq="B")
    prices = pd.DataFrame(
        {
            "ZZZ": [100.0, 101.0, 103.0, 102.0, 104.0, 106.0],
            "AAA": [50.0, 51.0, 50.5, 52.0, 53.0, 54.0],
            "MMM": [200.0, 199.0, 202.0, 203.0, 205.0, 204.0],
        },
        index=dates,
    )
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    captured: list[dict] = []

    def fake_request(method: str, url: str, json_payload=None, idempotency_key=None):
        captured.append(dict(json_payload or {}))
        return _mock_response({"status": "OPTIMAL", "weights": [0.2, 0.5, 0.3]})

    monkeypatch.setattr(client, "_request", fake_request)

    # B01: Mean-variance pairs annualized covariance and annualized means (non-default A=12)
    res_mv = client.portfolio.solve_dataframe(
        prices, model="mean_variance", is_prices=True, annualize_days=12
    )
    assert res_mv["tickers"] == ["ZZZ", "AAA", "MMM"]
    assert list(res_mv["allocation"].keys()) == ["ZZZ", "AAA", "MMM"]
    prep = prepare_market_inputs(prices, is_prices=True, annualize_days=12)
    assert "covariance_matrix" in captured[0]
    assert "returns_matrix" not in captured[0]
    np.testing.assert_allclose(captured[0]["expected_returns"], prep["expected_returns_annualized"])
    np.testing.assert_allclose(captured[0]["covariance_matrix"], prep["covariance_matrix"])

    # B02: Historical CVaR sends observation-horizon returns_matrix and daily means
    client.portfolio.solve_dataframe(prices, model="cvar", is_prices=True)
    assert "returns_matrix" in captured[1]
    assert "covariance_matrix" not in captured[1]
    np.testing.assert_allclose(captured[1]["expected_returns"], prep["expected_returns_daily"])

    # Square T=n panel for CVaR must NEVER be classified as covariance
    sq = np.array([[0.01, 0.02, -0.01], [0.02, -0.01, 0.03], [-0.02, 0.01, 0.02]])
    assert _uses_covariance(sq, "cvar") is False
    assert _uses_covariance(sq, "mean_variance") is True
    cvar_est = BaseConicClient("cvar", api_key="cf_test_key")
    payload = cvar_est._build_payload(sq)
    assert "returns_matrix" in payload
    assert "covariance_matrix" not in payload


def test_solve_fast_and_release_workspace(monkeypatch: pytest.MonkeyPatch) -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    calls: list[tuple[str, str, dict | None]] = []

    def fake_request(method: str, url: str, json_payload=None, idempotency_key=None):
        calls.append((method, url, json_payload))
        if method == "POST":
            return _mock_response(
                {
                    "status": "OPTIMAL_VERIFIED",
                    "weights": [0.5, 0.5],
                    "workspace_id": "ws_abc123",
                    "certify_kkt": {"verified": True, "stationarity_residual": 1e-10},
                }
            )
        return _mock_response({"released": True, "workspace_id": "ws_abc123"})

    monkeypatch.setattr(client, "_request", fake_request)

    res = client.portfolio.solve_fast(
        expected_returns=np.array([0.08, 0.12]),
        factor_loadings=np.array([[0.5], [0.8]]),
        factor_covariance=np.array([[0.04]]),
        specific_variances=np.array([0.01, 0.02]),
        max_turnover=0.0,
        retain_workspace=True,
    )
    assert res["status"] == "OPTIMAL_VERIFIED"
    assert res["workspace_id"] == "ws_abc123"
    assert calls[0][2] is not None
    assert calls[0][2]["max_turnover"] == 0.0

    # B17: Omitted parameters on incremental update must NOT inject defaults
    client.portfolio.solve_fast(
        workspace_id="ws_abc123",
        expected_returns=np.array([0.10, 0.06]),
    )
    inc_payload = calls[1][2]
    assert inc_payload is not None
    assert "risk_aversion" not in inc_payload
    assert "leverage" not in inc_payload
    assert "mode" not in inc_payload

    rel = client.portfolio.release_workspace("ws_abc123")
    assert rel["released"] is True
    assert calls[2][0] == "DELETE"
    assert calls[2][1].endswith("/v1/portfolio:workspace/ws_abc123")


@pytest.mark.parametrize(
    "bad_resp",
    [
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0]},  # cert missing
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": None},
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": "not a cert"},
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": {}},
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": {"verified": False}},
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": {"verified": "false"}},
        {"status": "OPTIMAL_VERIFIED", "weights": [1.0], "certify_kkt": {"verified": 1}},
        {
            "status": "OPTIMAL_VERIFIED",
            "weights": [1.0],
            "certify_kkt": {"verified": True, "stationarity_residual": float("nan")},
        },
        {
            "status": "OPTIMAL_VERIFIED",
            "weights": [0.5, 0.5],  # wrong length for 1 asset
            "certify_kkt": {"verified": True},
        },
        {
            "status": "MYSTERY_STATUS",
            "weights": [1.0],
            "certify_kkt": {"verified": True},
        },
    ],
)
def test_solve_fast_rejects_unverified_and_malformed_certificates(
    monkeypatch: pytest.MonkeyPatch, bad_resp: dict
) -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    monkeypatch.setattr(client, "_request", lambda *a, **kw: _mock_response(bad_resp))
    with pytest.raises(ConicFolioAPIError):
        client.portfolio.solve_fast(expected_returns=[0.05])


def test_solve_fast_rejects_nonfinite_inputs() -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    with pytest.raises(ValidationError, match="Non-finite"):
        client.portfolio.solve_fast(expected_returns=[0.05, float("nan")])
    with pytest.raises(ValidationError, match="Non-finite"):
        client.portfolio.solve_fast(expected_returns=[0.05], risk_aversion=float("inf"))


def test_solve_fast_auto_recovery_only_on_workspace_not_found(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = ConicFolioClient(
        api_key="cf_test_key",
        endpoint_url="https://api.conicfolio.com/v1/optimize/solve",
    )
    attempts = 0

    def flaky_request(method: str, url: str, json_payload=None, idempotency_key=None):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise ConicFolioAPIError("HTTP 404 WORKSPACE_NOT_FOUND")
        return _mock_response(
            {
                "status": "OPTIMAL_VERIFIED",
                "weights": [0.5, 0.5],
                "workspace_id": "ws_rebuilt",
                "certify_kkt": {"verified": True},
            }
        )

    monkeypatch.setattr(client, "_request", flaky_request)
    res = client.portfolio.solve_fast(
        workspace_id="ws_expired",
        expected_returns=[0.05, 0.08],
        factor_loadings=[[0.1], [0.1]],
        factor_covariance=[[1.0]],
        specific_variances=[0.1, 0.1],
        auto_recover_workspace=True,
    )
    assert attempts == 2
    assert res["workspace_id"] == "ws_rebuilt"

    # Never replay 403 / 409
    def conflict_request(*a, **kw):
        raise ConicFolioAPIError("HTTP 409 structural mismatch")

    monkeypatch.setattr(client, "_request", conflict_request)
    with pytest.raises(ConicFolioAPIError, match="409"):
        client.portfolio.solve_fast(
            workspace_id="ws_expired",
            expected_returns=[0.05, 0.08],
            factor_loadings=[[0.1], [0.1]],
            factor_covariance=[[1.0]],
            specific_variances=[0.1, 0.1],
            auto_recover_workspace=True,
        )
