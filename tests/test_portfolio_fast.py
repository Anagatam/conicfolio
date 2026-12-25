"""Unit tests for client.portfolio.solve_fast and release_workspace."""

from __future__ import annotations

from unittest.mock import MagicMock

import numpy as np
import pytest

from conicfolio.client import ConicFolioAPIError, ConicFolioClient


def _mock_response(payload: dict) -> MagicMock:
    resp = MagicMock()
    resp.json.return_value = payload
    resp.headers = {"X-Request-ID": "req_test_fast"}
    return resp


def test_solve_fast_and_release_workspace(monkeypatch: pytest.MonkeyPatch) -> None:
    client = ConicFolioClient(api_key="cf_test_key", endpoint_url="https://api.conicfolio.com/v1/optimize/solve")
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
        retain_workspace=True,
    )
    assert res["status"] == "OPTIMAL_VERIFIED"
    assert res["workspace_id"] == "ws_abc123"
    assert calls[0][0] == "POST"
    assert calls[0][1].endswith("/v1/portfolio:solveFast")

    rel = client.portfolio.release_workspace("ws_abc123")
    assert rel["released"] is True
    assert calls[1][0] == "DELETE"
    assert calls[1][1].endswith("/v1/portfolio:workspace/ws_abc123")


def test_solve_fast_rejects_nonfinite_and_unverified(monkeypatch: pytest.MonkeyPatch) -> None:
    client = ConicFolioClient(api_key="cf_test_key", endpoint_url="https://api.conicfolio.com/v1/optimize/solve")
    with pytest.raises(ValueError, match="Non-finite"):
        client.portfolio.solve_fast(expected_returns=[0.05, float("nan")])

    monkeypatch.setattr(
        client,
        "_request",
        lambda *a, **kw: _mock_response({"status": "OPTIMAL", "weights": [1.0], "certify_kkt": {"verified": False}}),
    )
    with pytest.raises(ConicFolioAPIError, match="KKT verification"):
        client.portfolio.solve_fast(expected_returns=[0.05])
