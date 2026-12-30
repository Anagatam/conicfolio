# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO PUBLIC THIN-CLIENT SDK (CORE)
===============================================================================
Official zero-IP REST & Async client for ConicFolio Optimization API (v2.9.0).
Features clean Stripe-style resource namespaces on ``ConicFolioClient``:
  - ``client.portfolio``  (.solve, .optimize, .fit_predict)
  - ``client.industries`` (.solve, .submit_job, .get_job, .wait_for_job)
  - ``client.studies``    (.create, .ask, .tell, .get)
  - ``client.catalog``    (.models, .algorithms, .recommend)
  - ``client.telemetry``  (.health, .usage, .metrics)
  - ``client.admin``      (.reload, .revoke_key)
plus uniform standalone estimators sharing ``BaseAPIClient`` (``.connect()``,
``.validate()``, ``.fit()``, ``.predict()``, ``.fit_predict()``, ``.solve()``,
``.reset()``, ``.health()``, ``.close()``).
"""

from __future__ import annotations

import os
import time
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import requests


class ConicFolioAPIError(RuntimeError):
    """Base exception for ConicFolio hosted API errors."""


class RateLimitError(ConicFolioAPIError):
    """Raised on HTTP 429 rate-limit exhaustion."""


class ValidationError(ConicFolioAPIError, ValueError):
    """Raised on HTTP 400/413/422 payload or finite-number validation errors."""


class TierLimitError(ConicFolioAPIError, PermissionError):
    """Raised on HTTP 401/403 authentication or tier quota limits."""


class BaseEstimator:
    """Standard estimator base providing parameter inspection and configuration."""

    def get_params(self, deep: bool = True) -> Dict[str, Any]:
        params = dict(getattr(self, "parameters", {}))
        if hasattr(self, "model_name"):
            params["model_name"] = getattr(self, "model_name", None)
        if hasattr(self, "timeout"):
            params["timeout"] = getattr(self, "timeout", 15.0)
        return params

    def set_params(self, **params: Any):
        for key, value in params.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                if not hasattr(self, "parameters"):
                    self.parameters = {}
                self.parameters[key] = value
        return self


_DEFAULT_ENDPOINT = os.getenv("CONICFOLIO_API_URL", "https://api.conicfolio.com/v1/optimize/solve")
_GLOBAL_API_KEY = os.getenv("CONICFOLIO_API_KEY", None)


def set_api_key(api_key: str) -> None:
    """Set process-wide ConicFolio API key fallback."""
    global _GLOBAL_API_KEY
    _GLOBAL_API_KEY = api_key


def set_api_endpoint(endpoint_url: str) -> None:
    """Set process-wide ConicFolio API endpoint fallback."""
    global _DEFAULT_ENDPOINT
    _DEFAULT_ENDPOINT = endpoint_url


def _derive_root_url(url: str) -> str:
    return url.split("/v1/")[0].rstrip("/")


def _request_with_retry(
    method: str,
    url: str,
    headers: Dict[str, str],
    json_payload: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    timeout: float = 15.0,
    max_retries: int = 2,
    retry_on_429: bool = False,
) -> requests.Response:
    last_exc: Optional[Exception] = None
    req_kwargs: Dict[str, Any] = {"json": json_payload, "headers": headers, "timeout": timeout}
    if params is not None:
        req_kwargs["params"] = params
    for attempt in range(max_retries + 1):
        try:
            resp = requests.request(method, url, **req_kwargs)
        except requests.exceptions.RequestException as exc:
            last_exc = exc
            if attempt < max_retries:
                time.sleep(0.25 * (2 ** attempt))
                continue
            raise ConnectionError(f"Failed to connect to ConicFolio Optimization API: {exc}") from exc

        if resp.status_code == 429:
            data = resp.json().get("detail", {}) if "application/json" in resp.headers.get("content-type", "") else {}
            retry_sec = data.get("retry_after_seconds", 60) if isinstance(data, dict) else 60
            if retry_on_429 and attempt < max_retries:
                time.sleep(min(float(retry_sec), 2.0))
                continue
            raise RateLimitError(
                f"Rate limit exceeded (60 req/min). Retry in {retry_sec} seconds. Upgrade key at https://conicfolio.com"
            )
        if resp.status_code in (401, 403):
            raise TierLimitError(f"ConicFolio API Error ({resp.status_code}): {resp.text}")
        if resp.status_code in (400, 413, 422):
            raise ValidationError(f"ConicFolio API Validation Error ({resp.status_code}): {resp.text}")
        if resp.status_code in (502, 503, 504) and attempt < max_retries:
            time.sleep(0.25 * (2 ** attempt))
            continue
        if resp.status_code != 200:
            raise ConicFolioAPIError(f"ConicFolio API Error ({resp.status_code}): {resp.text}")
        return resp
    raise ConnectionError(f"Request failed: {last_exc}")


class BaseAPIClient(BaseEstimator):
    """
    Unified remote client contract shared across standalone estimators and the
    resource-oriented ``ConicFolioClient``.
    """

    def __init__(
        self,
        model_name: Optional[str] = None,
        api_key: Optional[str] = None,
        endpoint_url: Optional[str] = None,
        base_url: Optional[str] = None,
        max_retries: int = 2,
        timeout: float = 15.0,
        retry_on_429: bool = False,
        **parameters: Any,
    ):
        self.model_name = model_name
        self.api_key = api_key or _GLOBAL_API_KEY
        self._explicit_base_url: Optional[str] = None
        if endpoint_url:
            self.endpoint_url = endpoint_url
            self._explicit_base_url = _derive_root_url(endpoint_url)
        elif base_url:
            self._explicit_base_url = _derive_root_url(base_url)
            self.endpoint_url = f"{self._explicit_base_url}/v1/optimize/solve"
        else:
            self.endpoint_url = _DEFAULT_ENDPOINT
            self._explicit_base_url = None
        self.max_retries = int(max_retries)
        self.timeout = float(timeout)
        self.retry_on_429 = bool(retry_on_429)
        self.parameters = parameters

        self.connected_at_: Optional[float] = None
        self.server_health_: Optional[Dict[str, Any]] = None
        self.catalog_models_: Optional[Dict[str, Any]] = None
        self.last_result_: Optional[Dict[str, Any]] = None
        self.last_request_id_: Optional[str] = None
        self.last_response_headers_: Dict[str, str] = {}
        self.weights_: Optional[np.ndarray] = None
        self.solve_time_ms_: Optional[float] = None
        self.effective_assets_: Optional[float] = None
        self.rate_limit_info_: Optional[Dict[str, Any]] = None

    @property
    def root(self) -> str:
        """Gateway origin URL (e.g. ``http://127.0.0.1:8000``)."""
        if self._explicit_base_url:
            return self._explicit_base_url
        return _derive_root_url(self.endpoint_url)

    def _build_headers(self, idempotency_key: Optional[str] = None) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        active_key = self.api_key or _GLOBAL_API_KEY
        if active_key:
            headers["X-API-Key"] = active_key
        if idempotency_key:
            headers["Idempotency-Key"] = idempotency_key
        return headers

    def _request(
        self,
        method: str,
        url: str,
        json_payload: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
    ) -> requests.Response:
        resp = _request_with_retry(
            method,
            url,
            headers=self._build_headers(idempotency_key=idempotency_key),
            json_payload=json_payload,
            params=params,
            timeout=self.timeout,
            max_retries=self.max_retries,
            retry_on_429=self.retry_on_429,
        )
        hdrs = dict(getattr(resp, "headers", {}) or {})
        self.last_response_headers_ = hdrs
        self.last_request_id_ = hdrs.get("X-Request-ID") or hdrs.get("x-request-id")
        return resp

    def connect(self, verify_key: bool = False) -> Dict[str, Any]:
        """Verify live API reachability (and optionally verify ``X-API-Key``)."""
        health_payload = self.health()
        self.connected_at_ = time.time()
        self.server_health_ = health_payload
        if verify_key and (self.api_key or _GLOBAL_API_KEY):
            verify_resp = self._request("GET", f"{self.root}/v1/auth/verify-key")
            return {"health": health_payload, "key": verify_resp.json(), "connected_at": self.connected_at_}
        return health_payload

    def health(self) -> Dict[str, Any]:
        """Fetch live gateway health & version metadata (``GET /v1/health``)."""
        return self._request("GET", f"{self.root}/v1/health").json()

    def usage(self) -> Dict[str, Any]:
        """Fetch live tier rate-limit quota and remaining daily/minute budget (``GET /v1/usage``)."""
        return self._request("GET", f"{self.root}/v1/usage").json()

    def models(self) -> Dict[str, Any]:
        """Fetch live model catalog from the server (``GET /v1/models``)."""
        payload = self._request("GET", f"{self.root}/v1/models").json()
        self.catalog_models_ = payload
        return payload

    def metrics(self) -> Dict[str, Any]:
        """Fetch live gateway latency & status telemetry (``GET /v1/metrics``)."""
        return self._request("GET", f"{self.root}/v1/metrics").json()

    def reset(self, **params: Any):
        """Clear locally cached fitted results and optionally update hyperparameters."""
        self.weights_ = None
        self.solve_time_ms_ = None
        self.effective_assets_ = None
        self.last_result_ = None
        if params:
            self.set_params(**params)
        return self

    def reload(
        self, remote: bool = False, purge_windows: bool = False, clear_idempotency: bool = False
    ) -> Dict[str, Any]:
        """Reset client state and refresh live server health & model catalog (optionally triggering admin reload)."""
        self.reset()
        out: Dict[str, Any] = {
            "client_reset": True,
            "health": self.health(),
            "models": self.models(),
        }
        if remote:
            admin_resp = self._request(
                "POST",
                f"{self.root}/v1/admin/reload",
                json_payload={"purge_windows": bool(purge_windows), "clear_idempotency": bool(clear_idempotency)},
            )
            out["server_reload"] = admin_resp.json()
        self.server_health_ = out["health"]
        return out

    def validate(self, X: Optional[np.ndarray] = None, y: Optional[np.ndarray] = None) -> bool:
        """Client-side pre-flight validation checking URL config and finite numerical arrays."""
        if not self.root.startswith(("http://", "https://")):
            raise ValidationError(f"Invalid API base URL: {self.root}")
        if X is not None:
            mat = np.asarray(X, dtype=np.float64)
            if mat.ndim != 2 or mat.size == 0:
                raise ValidationError("Input matrix X must be a non-empty 2D array.")
            if not np.all(np.isfinite(mat)):
                raise ValidationError("Input matrix X contains NaN or Inf values.")
        if y is not None:
            vec = np.asarray(y, dtype=np.float64)
            if not np.all(np.isfinite(vec)):
                raise ValidationError("Expected returns vector y contains NaN or Inf values.")
        return True

    def close(self) -> None:
        """Reset transient connection state cleanly (context-manager safe)."""
        self.connected_at_ = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()


_SCENARIO_MODELS = frozenset(
    {
        "cvar",
        "meancvar",
        "cdar",
        "meancdar",
        "evar",
        "meanevar",
        "rlvar",
        "edar",
        "mad",
        "meanmad",
        "semivariance",
        "meansemivariance",
        "maxdrawdown",
        "minimax",
        "wassersteincvar",
        "wassersteindro",
        "drcvar",
        "dro",
        "distributionallyrobustcvar",
        "distributionallyrobustmean",
        "kelly",
        "entropypooling",
        "owa",
    }
)

_SAMPLE_MOMENT_MODELS = frozenset(
    {
        "minvariance",
        "meanvariance",
        "maxsharpe",
        "targetreturn",
        "targetrisk",
    }
)

_RECOGNIZED_STATUSES = frozenset(
    {
        "OPTIMAL",
        "OPTIMAL_VERIFIED",
        "OPTIMAL_CERTIFIED",
        "OPTIMAL_BOX_CONSTRAINED",
        "OPTIMAL_INACCURATE",
        "CERTIFIED_DECISION",
        "VALUATION_CERTIFIED",
        "VALUATION_MODEL_CERTIFIED",
        "OPTION_CERTIFIED",
        "SURFACE_CERTIFIED",
        "DASHBOARD_CERTIFIED",
        "STRATEGY_CERTIFIED",
        "CHAIN_CERTIFIED",
        "OPTIMIZER_CERTIFIED",
        "HEDGE_CERTIFIED",
        "INSTITUTION_CERTIFIED",
        "ARBITRAGE_WARNING",
        "OK",
        "PLAN_CERTIFIED",
        "FIREWALL_CERTIFIED",
        "PIPELINE_CERTIFIED",
        "CATALOG_READY",
        "BACKTEST_VERIFIED",
        "DERIVATIVES_VERIFIED",
        "MICROSTRUCTURE_VERIFIED",
        "TAX_FX_LEDGER_VERIFIED",
        "OPTIMIZATION_AUDITED",
        "AUDIT_VERIFIED",
        "CAPACITY_VERIFIED",
        "STRESS_VERIFIED",
        "MANDATE_INFEASIBLE",
        "REPAIR_UNVERIFIED",
        "READY",
        "SUCCESS",
        "ANALYSIS_COMPLETE",
        "FEASIBLE",
        "INFEASIBLE",
        "UNBOUNDED",
        "TIME_LIMIT",
        "ITERATION_LIMIT",
        "NUMERICAL_FAILURE",
        "INVALID_INPUT",
        "UNVERIFIED",
        "ERROR",
        "FAILED",
        "COMPLETED",
    }
)


def _normalize_model_name(model: Optional[str]) -> str:
    return "".join(ch for ch in (model or "").lower() if ch.isalnum())


def _uses_covariance(matrix: np.ndarray, model: Optional[str]) -> bool:
    """
    Determine whether a 2-D input matrix should be dispatched as a covariance matrix
    or as a T x n scenario return panel.

    A square T = n scenario panel for tail-risk models (e.g. Rockafellar-Uryasev
    CVaR) must never be misclassified as a covariance matrix solely from shape.
    """
    name = _normalize_model_name(model)
    return matrix.ndim == 2 and matrix.shape[0] == matrix.shape[1] and name not in _SCENARIO_MODELS


def _validate_api_response(
    raw: Any,
    *,
    expected_assets: Optional[int] = None,
    require_certificate: bool = False,
) -> Dict[str, Any]:
    """Validate structural response contract, status, certificate, and weights."""
    if not isinstance(raw, dict):
        raise ConicFolioAPIError("Backend returned a non-object JSON payload.")

    status_raw = raw.get("status")
    if status_raw is not None:
        if not isinstance(status_raw, str) or not status_raw.strip():
            raise ConicFolioAPIError("Backend returned a malformed status field.")
        status = status_raw.strip().upper()
        if status not in _RECOGNIZED_STATUSES:
            raise ConicFolioAPIError(f"Backend returned unrecognized solver status: {status_raw!r}.")
    else:
        status = ""

    if require_certificate:
        if not status:
            raise ConicFolioAPIError("Backend response omitted required solver status.")
        if status.startswith("OPTIMAL") or status == "CERTIFIED_DECISION":
            cert = raw.get("certify_kkt")
            if not isinstance(cert, dict):
                raise ConicFolioAPIError(
                    "Backend returned OPTIMAL status without a structured KKT certificate object."
                )
            if cert.get("verified") is not True:
                raise ConicFolioAPIError(
                    "Backend returned OPTIMAL status without literal boolean verified=True in certify_kkt."
                )
            for key, val in cert.items():
                if (
                    isinstance(val, (int, float))
                    and not isinstance(val, bool)
                    and not np.isfinite(float(val))
                ):
                    raise ConicFolioAPIError(f"Non-finite certificate metric '{key}': {val!r}.")

    if "weights" in raw and raw["weights"] is not None:
        try:
            weights = np.asarray(raw["weights"], dtype=np.float64)
        except Exception as exc:
            raise ConicFolioAPIError(f"Malformed weights vector in response: {exc}") from exc
        if weights.ndim != 1 or not np.all(np.isfinite(weights)):
            raise ConicFolioAPIError("Response weights must be a finite 1-D vector.")
        if expected_assets is not None and weights.shape[0] != expected_assets:
            raise ConicFolioAPIError(
                f"Response weight dimension mismatch: expected {expected_assets}, got {weights.shape[0]}."
            )
    elif require_certificate and (status.startswith("OPTIMAL") or status == "CERTIFIED_DECISION"):
        raise ConicFolioAPIError("Backend returned OPTIMAL status without a weights vector.")

    return dict(raw)


class BaseConicClient(BaseAPIClient):
    """Synchronous REST estimator sending portfolio optimization tasks to ConicFolio API."""

    def __init__(
        self,
        model_name: str,
        api_key: Optional[str] = None,
        endpoint_url: Optional[str] = None,
        max_retries: int = 2,
        **parameters: Any,
    ):
        super().__init__(
            model_name=model_name,
            api_key=api_key,
            endpoint_url=endpoint_url,
            max_retries=max_retries,
            **parameters,
        )

    def _build_payload(self, X: np.ndarray, y: Optional[np.ndarray] = None) -> Dict[str, Any]:
        self.validate(X, y)
        mat = np.asarray(X, dtype=np.float64)
        payload: Dict[str, Any] = {"model": self.model_name, "parameters": self.parameters}
        if _uses_covariance(mat, self.model_name):
            payload["covariance_matrix"] = mat.tolist()
        else:
            payload["returns_matrix"] = mat.tolist()
        if y is not None:
            payload["expected_returns"] = np.asarray(y, dtype=np.float64).tolist()
        return payload

    def solve(
        self, X: np.ndarray, y: Optional[np.ndarray] = None, idempotency_key: Optional[str] = None
    ) -> Dict[str, Any]:
        """Execute portfolio optimization and return full JSON result & gateway telemetry."""
        self.weights_ = None
        payload = self._build_payload(X, y)
        n_assets = int(np.asarray(X, dtype=np.float64).shape[1])
        resp = self._request(
            "POST",
            self.endpoint_url,
            json_payload=payload,
            idempotency_key=idempotency_key,
        )
        res = _validate_api_response(resp.json(), expected_assets=n_assets, require_certificate=False)
        if "weights" not in res or res["weights"] is None:
            raise ConicFolioAPIError("Backend response did not include portfolio weights.")
        self.weights_ = np.asarray(res["weights"], dtype=np.float64)
        self.solve_time_ms_ = res.get("solve_time_ms")
        self.effective_assets_ = res.get("effective_assets")
        self.rate_limit_info_ = res.get("rate_limit", {})
        self.last_result_ = res
        return res

    def fit(self, X: np.ndarray, y: Optional[np.ndarray] = None, idempotency_key: Optional[str] = None):
        """Fit estimator against remote API and return ``self``."""
        self.solve(X, y=y, idempotency_key=idempotency_key)
        return self

    def predict(self, X: Optional[np.ndarray] = None) -> np.ndarray:
        """Return optimal portfolio weights after ``fit()``."""
        if self.weights_ is None:
            raise RuntimeError("Model is not fitted. Call fit() first.")
        return self.weights_

    def fit_predict(
        self, X: np.ndarray, y: Optional[np.ndarray] = None, idempotency_key: Optional[str] = None
    ) -> np.ndarray:
        """Run ``fit`` and immediately return optimal allocation vector."""
        return self.fit(X, y=y, idempotency_key=idempotency_key).predict()


class AsyncConicClient(BaseAPIClient):
    """Non-blocking asyncio HTTPX client for concurrent algorithmic backtesting."""

    def __init__(self, model_name: str, api_key: Optional[str] = None, endpoint_url: Optional[str] = None, **parameters: Any):
        super().__init__(model_name=model_name, api_key=api_key, endpoint_url=endpoint_url, **parameters)

    async def solve(
        self, X: np.ndarray, y: Optional[np.ndarray] = None, idempotency_key: Optional[str] = None
    ) -> Dict[str, Any]:
        import httpx

        self.weights_ = None
        self.validate(X, y)
        mat = np.asarray(X, dtype=np.float64)
        payload: Dict[str, Any] = {"model": self.model_name, "parameters": self.parameters}
        if _uses_covariance(mat, self.model_name):
            payload["covariance_matrix"] = mat.tolist()
        else:
            payload["returns_matrix"] = mat.tolist()
        if y is not None:
            payload["expected_returns"] = np.asarray(y, dtype=np.float64).tolist()

        headers = self._build_headers(idempotency_key=idempotency_key)
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(self.endpoint_url, json=payload, headers=headers)
        if resp.status_code == 429:
            raise RateLimitError(resp.text)
        if resp.status_code in (401, 403):
            raise TierLimitError(resp.text)
        if resp.status_code in (400, 413, 422):
            raise ValidationError(resp.text)
        if resp.status_code != 200:
            raise ConicFolioAPIError(f"Async API Error ({resp.status_code}): {resp.text}")
        res = _validate_api_response(resp.json(), expected_assets=int(mat.shape[1]), require_certificate=False)
        if "weights" not in res or res["weights"] is None:
            raise ConicFolioAPIError("Backend response did not include portfolio weights.")
        self.weights_ = np.asarray(res["weights"], dtype=np.float64)
        self.last_result_ = res
        return res

    async def fit_predict(
        self, X: np.ndarray, y: Optional[np.ndarray] = None, idempotency_key: Optional[str] = None
    ) -> np.ndarray:
        res = await self.solve(X, y=y, idempotency_key=idempotency_key)
        return np.asarray(res["weights"], dtype=np.float64)


class RiskParity(BaseConicClient):
    """Equal Risk Contribution (Spinu Newton Engine)."""

    def __init__(self, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("risk_parity", api_key=api_key, **kwargs)


class HierarchicalRiskParity(BaseConicClient):
    """Hierarchical Risk Parity (HRP)."""

    def __init__(self, linkage: str = "ward", api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("hrp", api_key=api_key, linkage=linkage, **kwargs)


class HierarchicalEqualRiskContribution(BaseConicClient):
    """Hierarchical Equal Risk Contribution (HERC)."""

    def __init__(self, n_clusters: int = 3, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("herc", api_key=api_key, n_clusters=n_clusters, **kwargs)


class NestedClusteredOptimization(BaseConicClient):
    """Nested Clustered Optimization (NCO)."""

    def __init__(self, n_clusters: int = 3, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("nco", api_key=api_key, n_clusters=n_clusters, **kwargs)


class ConicPortfolio(BaseConicClient):
    """Conic Portfolio (min_variance, max_sharpe, cvar, evar, rlvar, edar)."""

    def __init__(self, objective: str = "min_variance", api_key: Optional[str] = None, **kwargs: Any):
        super().__init__(objective, api_key=api_key, **kwargs)


class EntropicValueAtRiskPortfolio(BaseConicClient):
    def __init__(self, alpha: float = 0.05, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("evar", api_key=api_key, alpha=alpha, **kwargs)


class RelativisticValueAtRiskPortfolio(BaseConicClient):
    def __init__(self, kappa: float = 0.2, alpha: float = 0.05, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("rlvar", api_key=api_key, kappa=kappa, alpha=alpha, **kwargs)


class EntropicDrawdownAtRiskPortfolio(BaseConicClient):
    def __init__(self, alpha: float = 0.05, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("edar", api_key=api_key, alpha=alpha, **kwargs)


class WassersteinDRO(BaseConicClient):
    def __init__(self, epsilon: float = 0.01, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("wasserstein_dro", api_key=api_key, epsilon=epsilon, **kwargs)


class EntropyPoolingPortfolio(BaseConicClient):
    def __init__(self, objective: str = "mean_variance", risk_aversion: float = 1.0, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("entropy_pooling", api_key=api_key, objective=objective, risk_aversion=risk_aversion, **kwargs)


class KellyPortfolio(BaseConicClient):
    def __init__(self, fraction: float = 1.0, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("kelly", api_key=api_key, fraction=fraction, **kwargs)


class CriticalLineAlgorithm(BaseConicClient):
    def __init__(self, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("cla", api_key=api_key, **kwargs)


class MaximumDiversification(BaseConicClient):
    def __init__(self, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("max_diversification", api_key=api_key, **kwargs)


class MaximumDecorrelation(BaseConicClient):
    def __init__(self, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("max_decorrelation", api_key=api_key, **kwargs)


class OnlinePortfolioSelection(BaseConicClient):
    """Online Portfolio Selection ('olps_eg' or 'olps_pamr')."""

    def __init__(self, method: str = "olps_eg", api_key: Optional[str] = None, **kwargs: Any):
        super().__init__(method, api_key=api_key, **kwargs)


class BenchmarkTracking(BaseConicClient):
    def __init__(self, te_limit: float = 0.25, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("benchmark_tracking", api_key=api_key, te_limit=te_limit, **kwargs)


class BlackLittermanPortfolio(BaseConicClient):
    def __init__(self, risk_aversion: float = 1.0, api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("black_litterman", api_key=api_key, risk_aversion=risk_aversion, **kwargs)


class NonConvexPortfolio(BaseConicClient):
    def __init__(self, optimizer: str = "cmaes", objective: str = "max_sortino", api_key: Optional[str] = None, **kwargs: Any):
        super().__init__("metaheuristic_portfolio", api_key=api_key, optimizer=optimizer, objective=objective, **kwargs)


class CrossIndustryClient(BaseAPIClient):
    """Thin client for Part 1 Cross-Industry Solvers (`/v1/public/cross-industry/solve`, `/v1/public/jobs`)."""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, **kwargs: Any):
        super().__init__(model_name="cross_industry", api_key=api_key, base_url=base_url, **kwargs)

    def solve(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        resp = self._request(
            "POST",
            f"{self.root}/v1/public/cross-industry/solve",
            json_payload={"problem_type": problem_type, "params": params},
            idempotency_key=idempotency_key,
        )
        res = resp.json()
        self.last_result_ = res
        return res

    def submit_job(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        return self._request(
            "POST",
            f"{self.root}/v1/public/jobs",
            json_payload={"problem_type": problem_type, "params": params},
            idempotency_key=idempotency_key,
        ).json()

    def get_job(self, job_id: str) -> Dict[str, Any]:
        return self._request("GET", f"{self.root}/v1/public/jobs/{job_id}").json()

    def wait_for_job(self, job_id: str, timeout_s: float = 15.0, poll_interval_s: float = 0.05) -> Dict[str, Any]:
        deadline = time.time() + float(timeout_s)
        while time.time() < deadline:
            status_obj = self.get_job(job_id)
            if status_obj.get("status") in ("COMPLETED", "FAILED"):
                return status_obj
            time.sleep(poll_interval_s)
        raise TimeoutError(f"Job '{job_id}' did not finish within {timeout_s}s.")

    def fit(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any):
        self.solve(problem_type, idempotency_key=idempotency_key, **params)
        return self

    def predict(self) -> Dict[str, Any]:
        if self.last_result_ is None:
            raise RuntimeError("CrossIndustryClient has no cached result. Call fit() or solve() first.")
        return self.last_result_

    def fit_predict(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        return self.solve(problem_type, idempotency_key=idempotency_key, **params)

    def recommend(self, **spec: Any) -> Dict[str, Any]:
        resp = self._request("POST", f"{self.root}/v1/catalog/recommend", json_payload=spec)
        return resp.json()


class OptimizationStudyClient(BaseAPIClient):
    """
    Google Vizier / Optuna-style Remote Ask-and-Tell Client over REST (`/v1/public/studies/*`).
    """

    def __init__(
        self,
        bounds: Sequence[Tuple[float, float]],
        strategy: str = "gp_ei",
        n_startup_trials: int = 6,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        **kwargs: Any,
    ):
        super().__init__(
            model_name=f"study:{strategy}",
            api_key=api_key,
            base_url=base_url,
            strategy=strategy,
            n_startup_trials=int(n_startup_trials),
            **kwargs,
        )
        self.bounds = [list(b) for b in bounds]
        self.strategy = strategy
        self.n_startup_trials = int(n_startup_trials)
        self.best_x_: Optional[np.ndarray] = None
        self.study_id: str = self._create_study()

    def _create_study(self) -> str:
        resp = self._request(
            "POST",
            f"{self.root}/v1/public/studies",
            json_payload={
                "bounds": self.bounds,
                "strategy": self.strategy,
                "n_startup_trials": self.n_startup_trials,
            },
        )
        return str(resp.json()["study_id"])

    def reset(self, **params: Any):
        super().reset(**params)
        self.best_x_ = None
        self.study_id = self._create_study()
        return self

    def ask(self, n_suggestions: int = 1) -> List[List[float]]:
        resp = self._request(
            "POST",
            f"{self.root}/v1/public/studies/{self.study_id}/ask",
            json_payload={"n_suggestions": n_suggestions},
        )
        return resp.json()["suggestions"]

    def tell(self, x: Sequence[float], y: float) -> Dict[str, Any]:
        resp = self._request(
            "POST",
            f"{self.root}/v1/public/studies/{self.study_id}/tell",
            json_payload={"x": [float(v) for v in x], "y": float(y)},
        )
        res = resp.json()
        self.last_result_ = res
        if "best_x" in res and res["best_x"] is not None:
            self.best_x_ = np.asarray(res["best_x"], dtype=np.float64)
        return res

    def get(self) -> Dict[str, Any]:
        return self._request("GET", f"{self.root}/v1/public/studies/{self.study_id}").json()

    def optimize(self, objective_fn: Callable[[np.ndarray], float], n_trials: int = 20) -> Dict[str, Any]:
        last: Dict[str, Any] = {}
        for _ in range(n_trials):
            x_cand = self.ask(1)[0]
            y_val = float(objective_fn(np.asarray(x_cand, float)))
            last = self.tell(x_cand, y_val)
        return last

    def solve(self, objective_fn: Callable[[np.ndarray], float], n_trials: int = 20) -> Dict[str, Any]:
        return self.optimize(objective_fn, n_trials=n_trials)

    def fit(self, objective_fn: Callable[[np.ndarray], float], n_trials: int = 20):
        self.optimize(objective_fn, n_trials=n_trials)
        return self

    def predict(self) -> np.ndarray:
        if self.best_x_ is None:
            raise RuntimeError("Study has no evaluated trials yet. Call fit() or optimize() first.")
        return self.best_x_

    def fit_predict(self, objective_fn: Callable[[np.ndarray], float], n_trials: int = 20) -> np.ndarray:
        return self.fit(objective_fn, n_trials=n_trials).predict()


class _PortfolioResource:
    """Stripe-style namespace for ``client.portfolio`` endpoints."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def solve(
        self,
        model: Optional[str] = None,
        covariance_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        returns_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        expected_returns: Optional[Union[np.ndarray, Sequence[float]]] = None,
        parameters: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        return self._client.optimize(
            model=model,
            covariance_matrix=covariance_matrix,
            returns_matrix=returns_matrix,
            expected_returns=expected_returns,
            parameters=parameters,
            idempotency_key=idempotency_key,
        )

    def optimize(self, *args: Any, **kwargs: Any) -> Dict[str, Any]:
        return self.solve(*args, **kwargs)

    def fit_predict(
        self,
        X: np.ndarray,
        y: Optional[np.ndarray] = None,
        model: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> np.ndarray:
        return self._client.fit_predict(X, y=y, model=model, idempotency_key=idempotency_key, **params)

    def solve_fast(
        self,
        *,
        expected_returns: Optional[Union[np.ndarray, Sequence[float]]] = None,
        factor_loadings: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        factor_covariance: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        specific_variances: Optional[Union[np.ndarray, Sequence[float]]] = None,
        covariance_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        w_min: Optional[Union[np.ndarray, Sequence[float]]] = None,
        w_max: Optional[Union[np.ndarray, Sequence[float]]] = None,
        current_weights: Optional[Union[np.ndarray, Sequence[float]]] = None,
        sector_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        sector_caps: Optional[Union[np.ndarray, Sequence[float]]] = None,
        universe: Optional[Sequence[str]] = None,
        risk_aversion: Optional[float] = None,
        leverage: Optional[float] = None,
        max_turnover: Optional[float] = None,
        turnover_penalty: Optional[float] = None,
        mode: Optional[str] = None,
        workspace_id: Optional[str] = None,
        retain_workspace: bool = False,
        use_warm_start: bool = True,
        auto_recover_workspace: bool = False,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Submit a low-latency portfolio solve or incremental rebalance against
        ``/v1/portfolio:solveFast``.

        Omitted scalar parameters (``risk_aversion``, ``leverage``, ``mode``,
        ``max_turnover``, ``turnover_penalty``) are not injected on incremental
        workspace updates so retained book mandates are never overwritten.
        """
        payload: Dict[str, Any] = {
            "retain_workspace": bool(retain_workspace),
            "use_warm_start": bool(use_warm_start),
        }
        if workspace_id is not None:
            payload["workspace_id"] = str(workspace_id)
        if mode is not None:
            payload["mode"] = str(mode)
        elif workspace_id is None:
            payload["mode"] = "markowitz_qp"

        for scalar_key, scalar_val, default_when_fresh in (
            ("risk_aversion", risk_aversion, 2.0),
            ("leverage", leverage, 1.0),
            ("max_turnover", max_turnover, None),
            ("turnover_penalty", turnover_penalty, None),
        ):
            val = scalar_val if scalar_val is not None else (default_when_fresh if workspace_id is None else None)
            if val is not None:
                if isinstance(val, bool) or not np.isfinite(float(val)):
                    raise ValidationError(f"Non-finite scalar value for '{scalar_key}'.")
                payload[scalar_key] = float(val)

        if universe is not None:
            tickers = [str(t) for t in universe]
            if len(set(tickers)) != len(tickers):
                raise ValidationError("Universe ticker labels must be unique.")
            payload["universe"] = tickers

        expected_assets: Optional[int] = len(universe) if universe is not None else None
        for key, arr in (
            ("expected_returns", expected_returns),
            ("factor_loadings", factor_loadings),
            ("factor_covariance", factor_covariance),
            ("specific_variances", specific_variances),
            ("covariance_matrix", covariance_matrix),
            ("w_min", w_min),
            ("w_max", w_max),
            ("current_weights", current_weights),
            ("sector_matrix", sector_matrix),
            ("sector_caps", sector_caps),
        ):
            if arr is not None:
                np_arr = np.asarray(arr, dtype=np.float64)
                if not np.isfinite(np_arr).all():
                    raise ValidationError(f"Non-finite values in '{key}'.")
                if (key in ("expected_returns", "specific_variances", "w_min", "w_max", "current_weights") and np_arr.ndim == 1) or (key in ("factor_loadings", "covariance_matrix") and np_arr.ndim == 2):
                    expected_assets = expected_assets or int(np_arr.shape[0])
                payload[key] = np_arr.tolist()

        url = f"{self._client.root}/v1/portfolio:solveFast"
        try:
            raw = self._client._request(
                "POST", url, json_payload=payload, idempotency_key=idempotency_key
            ).json()
        except ConicFolioAPIError as exc:
            has_structural = (
                factor_loadings is not None and factor_covariance is not None and specific_variances is not None
            ) or (covariance_matrix is not None)
            if (
                auto_recover_workspace
                and workspace_id is not None
                and has_structural
                and "404" in str(exc)
                and "WORKSPACE_NOT_FOUND" in str(exc).upper()
            ):
                replay_payload = dict(payload)
                replay_payload.pop("workspace_id", None)
                replay_payload["retain_workspace"] = True
                replay_payload.setdefault("mode", "markowitz_qp")
                replay_payload.setdefault("risk_aversion", 2.0)
                replay_payload.setdefault("leverage", 1.0)
                raw = self._client._request(
                    "POST", url, json_payload=replay_payload, idempotency_key=idempotency_key
                ).json()
            else:
                raise

        return _validate_api_response(raw, expected_assets=expected_assets, require_certificate=True)

    def release_workspace(self, workspace_id: str) -> Dict[str, Any]:
        """Explicitly release a retained structural portfolio workspace on the backend."""
        url = f"{self._client.root}/v1/portfolio:workspace/{workspace_id}"
        raw = self._client._request("DELETE", url).json()
        if not isinstance(raw, dict):
            raise ConicFolioAPIError("Backend returned a non-object JSON payload on workspace release.")
        return dict(raw)

    def solve_dataframe(
        self,
        df: Any,
        model: Optional[str] = None,
        is_prices: bool = True,
        annualize_days: float = 252,
        parameters: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        End-to-end Pandas DataFrame helper preserving column order and horizon consistency.

        Sample-moment models pair annualized covariance with annualized expected returns
        (both scaled by ``annualize_days``). Historical scenario models and non-sample
        covariance estimators receive the observation-horizon return panel and means.
        """
        from .data import prepare_market_inputs

        prep = prepare_market_inputs(df, is_prices=is_prices, annualize_days=annualize_days)
        tickers = prep["tickers"]
        name = _normalize_model_name(model or self._client.model_name or "min_variance")
        settings = {**self._client.parameters, **(parameters or {})}
        use_annual_moments = (
            name in _SAMPLE_MOMENT_MODELS
            and str(settings.get("covariance_estimator", "sample")).lower() == "sample"
        )
        res = self.solve(
            model=model,
            covariance_matrix=prep["covariance_matrix"] if use_annual_moments else None,
            returns_matrix=None if use_annual_moments else prep["returns_matrix"],
            expected_returns=prep["expected_returns_annualized" if use_annual_moments else "expected_returns_daily"],
            parameters=parameters,
            idempotency_key=idempotency_key,
        )
        weights = np.asarray(res["weights"], dtype=np.float64)
        if weights.ndim != 1 or weights.shape[0] != len(tickers) or not np.all(np.isfinite(weights)):
            raise ValidationError("Allocation must contain exactly one finite weight per ticker.")
        res["tickers"] = tickers
        res["allocation"] = {t: float(w) for t, w in zip(tickers, weights.tolist())}
        return res


class _IndustriesResource:
    """Stripe-style namespace for ``client.industries`` cross-industry solvers & jobs."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def solve(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        return self._client.cross_industry(problem_type, idempotency_key=idempotency_key, **params)

    def submit_job(self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        return self._client._request(
            "POST",
            f"{self._client.root}/v1/public/jobs",
            json_payload={"problem_type": problem_type, "params": params},
            idempotency_key=idempotency_key,
        ).json()

    def get_job(self, job_id: str) -> Dict[str, Any]:
        return self._client._request("GET", f"{self._client.root}/v1/public/jobs/{job_id}").json()

    def wait_for_job(self, job_id: str, timeout_s: float = 15.0, poll_interval_s: float = 0.05) -> Dict[str, Any]:
        deadline = time.time() + float(timeout_s)
        while time.time() < deadline:
            res = self.get_job(job_id)
            if res.get("status") in ("COMPLETED", "FAILED"):
                return res
            time.sleep(poll_interval_s)
        raise TimeoutError(f"Job '{job_id}' did not finish within {timeout_s}s.")


class _StudiesResource:
    """Stripe-style namespace for ``client.studies`` black-box Ask/Tell optimization."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def create(
        self,
        bounds: Sequence[Tuple[float, float]],
        strategy: str = "gp_ei",
        n_startup_trials: int = 6,
    ) -> OptimizationStudyClient:
        return self._client.study(bounds=bounds, strategy=strategy, n_startup_trials=n_startup_trials)

    def ask(self, study_id: str, n_suggestions: int = 1) -> List[List[float]]:
        return self._client._request(
            "POST", f"{self._client.root}/v1/public/studies/{study_id}/ask", json_payload={"n_suggestions": n_suggestions}
        ).json()["suggestions"]

    def tell(self, study_id: str, x: Sequence[float], y: float) -> Dict[str, Any]:
        return self._client._request(
            "POST",
            f"{self._client.root}/v1/public/studies/{study_id}/tell",
            json_payload={"x": [float(v) for v in x], "y": float(y)},
        ).json()

    def get(self, study_id: str) -> Dict[str, Any]:
        return self._client._request("GET", f"{self._client.root}/v1/public/studies/{study_id}").json()


class _CatalogResource:
    """Stripe-style namespace for ``client.catalog`` discovery & recommendation."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def models(self) -> Dict[str, Any]:
        return self._client.models()

    def algorithms(self, industry: Optional[str] = None, tier: Optional[str] = None) -> Dict[str, Any]:
        params = []
        if industry:
            params.append(f"industry={industry}")
        if tier:
            params.append(f"tier={tier}")
        q = ("?" + "&".join(params)) if params else ""
        return self._client._request("GET", f"{self._client.root}/v1/catalog/algorithms{q}").json()

    def recommend(self, **spec: Any) -> Dict[str, Any]:
        return self._client.recommend(**spec)


class _TelemetryResource:
    """Stripe-style namespace for ``client.telemetry`` SLO health, quota & metrics."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def health(self) -> Dict[str, Any]:
        return self._client.health()

    def usage(self) -> Dict[str, Any]:
        return self._client.usage()

    def metrics(self) -> Dict[str, Any]:
        return self._client.metrics()


def _to_json_param(val: Any) -> Any:
    if isinstance(val, np.ndarray):
        return val.tolist()
    if isinstance(val, np.generic):
        return val.item()
    if isinstance(val, (list, tuple)):
        return [_to_json_param(x) for x in val]
    if isinstance(val, dict):
        return {str(k): _to_json_param(v) for k, v in val.items()}
    return val


class _CookbookResource:
    """Stripe-style namespace for ``client.cookbook`` remote recipe discovery & execution."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def recipes(self, category: Optional[str] = None) -> Dict[str, Any]:
        q = f"?category={category}" if category else ""
        return self._client._request("GET", f"{self._client.root}/v1/public/cookbook/recipes{q}").json()

    def solve(self, recipe: str, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        clean_params = {k: _to_json_param(v) for k, v in params.items()}
        return self._client._request(
            "POST",
            f"{self._client.root}/v1/public/cookbook/solve",
            json_payload={"recipe": recipe, "params": clean_params},
            idempotency_key=idempotency_key,
        ).json()


class _KeysResource:
    """Self-service namespace for ``client.keys`` public Free-tier API key provisioning."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def issue(self, email: str, name: str = "", organization: str = "", bind: bool = True) -> Dict[str, Any]:
        res = self._client._request(
            "POST",
            f"{self._client.root}/v1/auth/keys/issue",
            json_payload={"email": email, "name": name, "organization": organization},
        ).json()
        if bind and res.get("api_key"):
            self._client.api_key = res["api_key"]
        return res


class _AdminResource:
    """Enterprise-only control namespace for ``client.admin`` live operations."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def reload(self, purge_windows: bool = False, clear_idempotency: bool = False) -> Dict[str, Any]:
        return self._client._request(
            "POST",
            f"{self._client.root}/v1/admin/reload",
            json_payload={"purge_windows": bool(purge_windows), "clear_idempotency": bool(clear_idempotency)},
        ).json()

    def revoke_key(self, api_key: str) -> Dict[str, Any]:
        return self._client._request(
            "POST",
            f"{self._client.root}/v1/admin/revoke-key",
            json_payload={"api_key": api_key},
        ).json()


class _ValuationResource:
    """Stripe-style namespace for ``client.valuation`` certified corporate & asset valuation models."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def _call(self, path: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        raw = self._client._request(
            "POST",
            f"{self._client.root}{path}",
            json_payload=payload,
            idempotency_key=idempotency_key,
        ).json()
        return _validate_api_response(raw, require_certificate=False)

    def cost_of_capital(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Compute bottom-up WACC, Hamada levered beta, synthetic credit rating, CRP, R&D & lease adjustments."""
        return self._call("/v1/valuation:cost_of_capital", params, idempotency_key=idempotency_key)

    def intrinsic(
        self, model: str = "fcff_dcf", idempotency_key: Optional[str] = None, **params: Any
    ) -> Dict[str, Any]:
        """Run certified intrinsic valuation (fcff_dcf, fcfe_dcf, dividend_discount, excess_return_financial, apv, sum_of_the_parts)."""
        return self._call("/v1/valuation:intrinsic", {"model": model, **params}, idempotency_key=idempotency_key)

    def real_options(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Price contingent claims & real options (distressed equity call, patents, natural resources, expansion) with Greeks."""
        return self._call("/v1/valuation:real_options", params, idempotency_key=idempotency_key)

    def relative(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Compute fundamental justified multiples (P/E, P/B, EV/EBITDA, EV/Sales, PEG) and OLS peer regression."""
        return self._call("/v1/valuation:relative", params, idempotency_key=idempotency_key)

    def monte_carlo(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run Cholesky-correlated Monte Carlo DCF valuation distribution."""
        return self._call(
            "/v1/valuation:monte_carlo",
            {"model": "monte_carlo_dcf", **params},
            idempotency_key=idempotency_key,
        )

    def implied_erp(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Solve forward-looking Implied Equity Risk Premium via bracketed Brent root-finding."""
        return self._call(
            "/v1/valuation:monte_carlo",
            {"model": "implied_erp", **params},
            idempotency_key=idempotency_key,
        )

    def reverse_dcf(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Solve exact market-implied revenue CAGR matching an observed share price (Expectations Investing)."""
        return self._call("/v1/valuation:reverse_dcf", params, idempotency_key=idempotency_key)

    def lifecycle(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Classify corporate lifecycle stage and audit story-number consistency warnings."""
        return self._call(
            "/v1/valuation:intrinsic",
            {"model": "corporate_lifecycle", **params},
            idempotency_key=idempotency_key,
        )

    def full_model(
        self,
        output_path: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> Dict[str, Any]:
        """Run full multi-model institutional valuation & generate a 9-tab live-formula Excel (.xlsx) model.

        If ``output_path`` is provided, decodes and writes the returned ``.xlsx`` workbook directly to disk
        and stores the resolved path in ``result["excel_workbook"]["saved_path"]``.
        """
        import base64
        from pathlib import Path

        res = self._call("/v1/valuation:full_model", params, idempotency_key=idempotency_key)
        if output_path is not None:
            wb_meta = res.get("excel_workbook") or {}
            b64 = wb_meta.get("workbook_base64")
            if b64:
                out_p = Path(output_path)
                out_p.parent.mkdir(parents=True, exist_ok=True)
                out_p.write_bytes(base64.b64decode(b64.encode("ascii")))
                wb_meta["saved_path"] = str(out_p.resolve())
        return res

    def download_excel(
        self,
        output_path: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> Union[bytes, str]:
        """Download the direct binary 9-tab live-formula Wall Street Excel (.xlsx) valuation model.

        Returns the saved file path (``str``) when ``output_path`` is provided, or raw ``bytes`` otherwise.
        """
        from pathlib import Path

        resp = self._client._request(
            "POST",
            f"{self._client.root}/v1/valuation:excel",
            json_payload=params,
            idempotency_key=idempotency_key,
        )
        raw_bytes = resp.content
        if output_path is not None:
            out_p = Path(output_path)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_bytes(raw_bytes)
            return str(out_p.resolve())
        return raw_bytes


class _AgentsResource:
    """Stripe-style namespace for ``client.agents`` universal AI-agent integration & proposal firewall."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def get_tool_schemas(
        self,
        provider: str = "openai",
        base_url: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetch native function-calling tool schemas for OpenAI, Anthropic, Google Gemini, or MCP agents."""
        url = f"{self._client.root}/v1/agents/tools?provider={provider}"
        if base_url:
            url += f"&base_url={base_url}"
        raw = self._client._request("GET", url).json()
        return _validate_api_response(raw, require_certificate=False)

    def verify_and_repair(
        self,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> Dict[str, Any]:
        """Audit an AI-agent portfolio proposal for constraint breaches/hallucinations and return KKT-certified repair."""
        raw = self._client._request(
            "POST",
            f"{self._client.root}/v1/portfolio:verify_and_repair",
            json_payload=params,
            idempotency_key=idempotency_key,
        ).json()
        return _validate_api_response(raw, require_certificate=False)

    def valuation_to_portfolio(
        self,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> Dict[str, Any]:
        """Closed-loop certified DCF + Rust Monte Carlo valuation -> uncertainty-shrunk alpha -> KKT portfolio."""
        raw = self._client._request(
            "POST",
            f"{self._client.root}/v1/portfolio:valuation_to_portfolio",
            json_payload=params,
            idempotency_key=idempotency_key,
        ).json()
        return _validate_api_response(raw, require_certificate=False)


class _FactorsResource:
    """Stripe-style namespace for ``client.factors`` global quantitative factor library, custom risk models, alpha & index construction."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def _post(self, path: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        clean_payload = {k: _to_json_param(v) for k, v in payload.items() if v is not None}
        raw = self._client._request(
            "POST",
            f"{self._client.root}{path}",
            json_payload=clean_payload,
            idempotency_key=idempotency_key,
        ).json()
        return _validate_api_response(raw, require_certificate=False)

    def catalog(
        self,
        group: Optional[str] = None,
        search: Optional[str] = None,
        include_item_codes_sample: bool = False,
    ) -> Dict[str, Any]:
        """Inspect FolioQuant's 12-group, 72-base-factor, 3,480-item global equity factor catalog & safe AST DSL."""
        q_parts = []
        if group:
            q_parts.append(f"group={group}")
        if search:
            q_parts.append(f"search={search}")
        if include_item_codes_sample:
            q_parts.append("include_item_codes_sample=true")
        q = ("?" + "&".join(q_parts)) if q_parts else ""
        raw = self._client._request("GET", f"{self._client.root}/v1/factors/catalog{q}").json()
        return _validate_api_response(raw, require_certificate=False)

    def scores(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Compute standardized global equity factor scores, rankings, deciles, Barra exposures, group composites & Löwdin orthogonalization."""
        return self._post("/v1/factors:scores", params, idempotency_key=idempotency_key)

    def risk_model(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Build custom Barra-style WLS + EWMA + Newey-West + Hybrid Residual PCA factor risk model (B, F, D)."""
        return self._post("/v1/factors:risk_model", params, idempotency_key=idempotency_key)

    def alpha(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Evaluate multi-horizon IC/Rank-IC decay, optimal ICIR blend, Deflated Sharpe audit & Grinold-Kahn expected returns."""
        return self._post("/v1/factors:alpha", params, idempotency_key=idempotency_key)

    def screen(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Screen factor library with Benjamini-Hochberg FDR + DSR multiple-testing firewall, cost drag & collinearity pruning."""
        return self._post("/v1/factors:screen", params, idempotency_key=idempotency_key)

    def monitor(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Monitor broad-market factor performance, rolling volatility, crowding index (0-100) & regime matrix."""
        return self._post("/v1/factors:monitor", params, idempotency_key=idempotency_key)

    def index(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Construct KKT-certified Smart-Beta & Pure Factor Indices via FolioQuantSolver."""
        return self._post("/v1/factors:index", params, idempotency_key=idempotency_key)

    def pipeline(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run closed-loop Merkle-certified Factor-to-Portfolio pipeline (Raw Data -> Factors -> WLS Risk Model -> DSR Alpha -> KKT Portfolio)."""
        return self._post("/v1/factors:pipeline", params, idempotency_key=idempotency_key)


class _BacktestResource:
    """Stripe-style namespace for ``client.backtest`` safe-Rust event-driven backtesting, 5-stage Algorithm Framework, CPCV, capacity & stress replay."""

    def __init__(self, parent: ConicFolioClient) -> None:
        self._client = parent

    def _post(self, path: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        clean_payload = {k: _to_json_param(v) for k, v in payload.items() if v is not None}
        raw = self._client._request(
            "POST",
            f"{self._client.root}{path}",
            json_payload=clean_payload,
            idempotency_key=idempotency_key,
        ).json()
        return _validate_api_response(raw, require_certificate=False)

    def presets(self) -> Dict[str, Any]:
        """Inspect institutional brokerage presets (Prime US, IBKR, India NSE, AMC Cash), Algorithm Framework modules, and stress regimes."""
        raw = self._client._request("GET", f"{self._client.root}/v1/backtest/presets").json()
        return _validate_api_response(raw, require_certificate=False)

    def run(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run safe-Rust event-driven OHLCV backtest with corporate actions, T+N settlement, POV partial fills, gap-through stops, FIFO tax lots, MFE/MAE & block bootstrap."""
        return self._post("/v1/backtest:run", params, idempotency_key=idempotency_key)

    def framework(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run 5-stage modular Algorithm Framework (Universe -> Alpha/Factor Library -> KKT Convex Construction -> Risk -> Safe-Rust Execution) with Merkle proof."""
        return self._post("/v1/backtest:framework", params, idempotency_key=idempotency_key)

    def cpcv(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run Combinatorial Purged Cross-Validation (CPCV) to compute Probability of Backtest Overfitting (PBO) and Deflated Sharpe Ratio (DSR)."""
        return self._post("/v1/backtest:cpcv", params, idempotency_key=idempotency_key)

    def capacity(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Sweep AUM ($1M-$1B+) under Almgren-Chriss 3/2 nonlinear market impact and POV partial fills to solve half-Sharpe strategy capacity."""
        return self._post("/v1/backtest:capacity", params, idempotency_key=idempotency_key)

    def stress(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Replay strategy across Liquidity Freeze, Vol/Gap Shock, Borrow Squeeze, and Execution Latency institutional stress regimes."""
        return self._post("/v1/backtest:stress", params, idempotency_key=idempotency_key)

    def derivatives(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run multi-asset options (BS/Bachelier + delta-hedge + expiry), futures rolls/variation-margin & bond coupon backtest."""
        return self._post("/v1/backtest:derivatives", params, idempotency_key=idempotency_key)

    def microstructure(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Simulate market/limit/stop-limit/MOO/MOC/TWAP/VWAP/Almgren-Chriss orders with Implementation Shortfall attribution."""
        return self._post("/v1/backtest:microstructure", params, idempotency_key=idempotency_key)

    def tax_fx_ledger(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run multi-currency cashbook, FX translation P&L & statutory India (STCG/LTCG/STT) / US (wash-sale) FIFO tax ledger."""
        return self._post("/v1/backtest:tax_fx_ledger", params, idempotency_key=idempotency_key)

    def optimize_params(self, idempotency_key: Optional[str] = None, **params: Any) -> Dict[str, Any]:
        """Run CPCV-guarded walk-forward hyperparameter sweep gated by PBO & Deflated Sharpe Ratio."""
        return self._post("/v1/backtest:optimize_params", params, idempotency_key=idempotency_key)


class _OptionsResource:
    """Thin-client wrapper for conicfolio Institutional Options OS (`/v1/options:*`: 19 models, Strategy Builder, Dealer GEX Chain, Optimizer & Hedger)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    @staticmethod
    def _save_and_show_b64_png(b64_str: Optional[str], *, save_path: Optional[str], show: bool) -> None:
        if not isinstance(b64_str, str) or not b64_str:
            return
        import base64 as _b64
        import io as _io

        png_bytes = _b64.b64decode(b64_str.encode("ascii"))
        if save_path:
            with open(save_path, "wb") as fh:
                fh.write(png_bytes)
        if show:
            try:
                import matplotlib.image as _mpimg
                import matplotlib.pyplot as _plt

                img = _mpimg.imread(_io.BytesIO(png_bytes), format="png")
                _fig, ax = _plt.subplots(figsize=(16, 10))
                ax.imshow(img)
                ax.axis("off")
                _plt.tight_layout(pad=0.1)
                _plt.show()
            except Exception:
                pass

    def models(self) -> Dict[str, Any]:
        """List all 19 supported option valuation models and strategy/chain endpoints via GET /v1/options/models."""
        raw = self._client._request("GET", f"{self._client.root}/v1/options/models").json()
        return _validate_api_response(raw, require_certificate=False)

    def price(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Price an option across any of the 19 analytical, PDE, lattice, Fourier-COS, or MC models via POST /v1/options:price."""
        return self._client._post_portfolio_endpoint("/v1/options:price", payload, idempotency_key=idempotency_key)

    def compare_models(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Triangulate option value across 8 models (BSM, CRR, PDE, Heston, Bates, Merton, VG, SABR) via POST /v1/options:compare_models."""
        return self._client._post_portfolio_endpoint("/v1/options:compare_models", payload, idempotency_key=idempotency_key)

    def implied_vol_surface(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Calibrate SABR/SVI volatility surfaces, audit Durrleman/calendar no-arbitrage, and extract Dupire local vol via POST /v1/options:implied_vol_surface."""
        return self._client._post_portfolio_endpoint("/v1/options:implied_vol_surface", payload, idempotency_key=idempotency_key)

    def dashboard(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Default all-in-one 6-panel institutional option analytics & chart dashboard via POST /v1/options:dashboard."""
        return self._client._post_portfolio_endpoint("/v1/options:dashboard", payload, idempotency_key=idempotency_key)

    def show_charts(
        self,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Default convenience function: fetches the 6-panel institutional option dashboard PNG + analytics, optionally saves to `save_path`, and displays it."""
        res = self.dashboard({**payload, "include_charts_base64": True}, idempotency_key=idempotency_key)
        self._save_and_show_b64_png(
            (res.get("dashboard_image") or {}).get("master_dashboard_png_base64"),
            save_path=save_path,
            show=show,
        )
        return res

    def strategy(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Build & analyze a multi-leg options strategy with Dual-Distribution (BSM vs Bates SVJ) PoP/CVaR95, SPAN margin & 6-panel PNG via POST /v1/options:strategy."""
        return self._client._post_portfolio_endpoint("/v1/options:strategy", payload, idempotency_key=idempotency_key)

    def show_strategy_charts(
        self,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetches the 6-panel Multi-Leg Options Strategy Dashboard PNG + analytics, optionally saves to `save_path`, and displays it."""
        res = self.strategy({**payload, "include_charts_base64": True}, idempotency_key=idempotency_key)
        self._save_and_show_b64_png(
            (res.get("dashboard_image") or {}).get("strategy_dashboard_png_base64"),
            save_path=save_path,
            show=show,
        )
        return res

    def chain_analytics(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Analyze an option chain for Max Pain, Call/Put OI walls, Dealer Net GEX & Zero-Gamma Flip, Vanna/Charm, 25D Skew, IVP/VRP & Parity Arbs via POST /v1/options:chain_analytics."""
        return self._client._post_portfolio_endpoint("/v1/options:chain_analytics", payload, idempotency_key=idempotency_key)

    def show_chain_charts(
        self,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetches the 6-panel Option Chain & Dealer GEX Microstructure Dashboard PNG + analytics, optionally saves to `save_path`, and displays it."""
        res = self.chain_analytics({**payload, "include_charts_base64": True}, idempotency_key=idempotency_key)
        self._save_and_show_b64_png(
            (res.get("dashboard_image") or {}).get("chain_dashboard_png_base64"),
            save_path=save_path,
            show=show,
        )
        return res

    def optimize_strategy(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Rank 12+ multi-leg option structures by Fat-Tail Bates SVJ EV/CVaR95, PoP & Theta/Margin carry via POST /v1/options:optimize_strategy."""
        return self._client._post_portfolio_endpoint("/v1/options:optimize_strategy", payload, idempotency_key=idempotency_key)

    def hedge_adjust(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Solve a convex QP for minimum-cost Delta-Gamma-Vega hedge adjustments via POST /v1/options:hedge_adjust."""
        return self._client._post_portfolio_endpoint("/v1/options:hedge_adjust", payload, idempotency_key=idempotency_key)


class _InstitutionsResource:
    """Thin-client wrapper for conicfolio 8-Vertical Institutional OS (`/v1/institutions:*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def catalog(self) -> Dict[str, Any]:
        """Discover all 8 Institutional Verticals OS engines via GET /v1/institutions/catalog."""
        raw = self._client._request("GET", f"{self._client.root}/v1/institutions/catalog").json()
        return _validate_api_response(raw, require_certificate=False)

    def asset_manager_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Asset Managers OS: Core-Satellite Alpha Budgeting & TE-Constrained Convex Optimizer via POST /v1/institutions:asset_manager_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:asset_manager_os", payload, idempotency_key=idempotency_key)

    def asset_servicer_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Asset Servicers OS: CTD Collateral LP, Securities Lending, NAV Break Triage & CSDR Fails via POST /v1/institutions:asset_servicer_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:asset_servicer_os", payload, idempotency_key=idempotency_key)

    def bank_broker_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Banks & Brokers OS: Basel III RAROC, LCR/NSFR, FRTB 97.5% ES & Bilateral CVA/WWR via POST /v1/institutions:bank_broker_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:bank_broker_os", payload, idempotency_key=idempotency_key)

    def corporate_treasury_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Corporates Treasury OS: Multi-Currency FX/Commodity CFaR95 Hedge, Debt Wall & Liquidity Tiering via POST /v1/institutions:corporate_treasury_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:corporate_treasury_os", payload, idempotency_key=idempotency_key)

    def insurer_alm_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Insurers ALM OS: Solvency II SCR SAA (RoSCR), KRD Immunization, Mass-Lapse & Cat XL via POST /v1/institutions:insurer_alm_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:insurer_alm_os", payload, idempotency_key=idempotency_key)

    def pension_ldi_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Pension Funds LDI OS: DB Surplus Optimizer, Dynamic De-Risking Glidepath & Actuarial Stress via POST /v1/institutions:pension_ldi_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:pension_ldi_os", payload, idempotency_key=idempotency_key)

    def private_markets_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Private Markets OS: Commitment Pacing, Denominator Stress, LP Secondary Pricing & Vasicek Credit via POST /v1/institutions:private_markets_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:private_markets_os", payload, idempotency_key=idempotency_key)

    def wealth_manager_os(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Wealth Managers OS: Direct Indexing TLH + Wash-Sale Guard, Household Asset Location LP & Zero-Cost Collar via POST /v1/institutions:wealth_manager_os."""
        return self._client._post_portfolio_endpoint("/v1/institutions:wealth_manager_os", payload, idempotency_key=idempotency_key)

    def show_charts(
        self,
        vertical_endpoint: str,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Invoke any institutional vertical with `include_charts_base64=True`, optionally save PNG to `save_path`, and display it."""
        path = vertical_endpoint if vertical_endpoint.startswith("/v1/institutions:") else f"/v1/institutions:{vertical_endpoint}"
        res = self._client._post_portfolio_endpoint(path, {**payload, "include_charts_base64": True}, idempotency_key=idempotency_key)
        _OptionsResource._save_and_show_b64_png(
            (res.get("dashboard_image") or {}).get("dashboard_png_base64"),
            save_path=save_path,
            show=show,
        )
        return res


class _VerticalsResource:
    """Thin-client discovery & charting helper across all 18 canonical conicfolio Parama industry verticals."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def catalog(self) -> Dict[str, Any]:
        """Discover all 18 canonical conicfolio Parama industry verticals, endpoints & MCP tools via GET /v1/verticals/catalog."""
        raw = self._client._request("GET", f"{self._client.root}/v1/verticals/catalog").json()
        return _validate_api_response(raw, require_certificate=False)

    def show_charts(
        self,
        endpoint_path: str,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Call any vertical POST endpoint with `include_charts_base64=True`, optionally save & show its executive PNG."""
        path = endpoint_path if endpoint_path.startswith("/") else f"/{endpoint_path}"
        res = self._client._post_portfolio_endpoint(path, {**payload, "include_charts_base64": True}, idempotency_key=idempotency_key)
        _OptionsResource._save_and_show_b64_png(
            (res.get("dashboard_image") or {}).get("dashboard_png_base64"),
            save_path=save_path,
            show=show,
        )
        return res


class _FoodResource:
    """Thin-client wrapper for Food, Beverage, Cold-Chain & India Q-Commerce Dark-Store OS (`/v1/food/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def coldchain(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/coldchain:optimize", payload, idempotency_key=idempotency_key)

    def recipe_blend(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/recipe:blend", payload, idempotency_key=idempotency_key)

    def route(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/route:optimize", payload, idempotency_key=idempotency_key)

    def schedule(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/schedule:optimize", payload, idempotency_key=idempotency_key)

    def network(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/network:optimize", payload, idempotency_key=idempotency_key)

    def xray(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/xray", payload, idempotency_key=idempotency_key)

    def india_darkstore_mesh(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/india:darkstore-mesh", payload, idempotency_key=idempotency_key)

    def india_intraday_waves(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/india:intraday-waves", payload, idempotency_key=idempotency_key)

    def india_dispatch_batch(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/india:dispatch-batch", payload, idempotency_key=idempotency_key)

    def india_siting(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/india:siting", payload, idempotency_key=idempotency_key)

    def india_xray(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/food/india:xray", payload, idempotency_key=idempotency_key)


class _RoutingResource:
    """Thin-client wrapper for SwiftRoute Logistics, CVRPTW, PDPTW & EV Fleet OS (`/v1/routing/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def vrptw(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/vrptw:optimize", payload, idempotency_key=idempotency_key)

    def pdptw(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/pdptw:optimize", payload, idempotency_key=idempotency_key)

    def ev(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/ev:optimize", payload, idempotency_key=idempotency_key)

    def last_mile(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/last-mile:dispatch", payload, idempotency_key=idempotency_key)

    def fleet(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/fleet:optimize", payload, idempotency_key=idempotency_key)

    def ev_fleet(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/routing/ev-fleet:optimize", payload, idempotency_key=idempotency_key)


class _GridResource:
    """Thin-client wrapper for GridPulse Energy AC-OPF & BESS OS (`/v1/grid/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def acopf(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/grid/acopf:dispatch", payload, idempotency_key=idempotency_key)


class _SupplyChainResource:
    """Thin-client wrapper for ChainFlow Supply Chain MEIO & FlowNet Cold-Chain (`/v1/supply-chain/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def inventory(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/supply-chain/inventory:optimize", payload, idempotency_key=idempotency_key)

    def cold_chain(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/supply-chain/cold-chain:optimize", payload, idempotency_key=idempotency_key)


class _PackingResource:
    """Thin-client wrapper for PackCube 3D Container & 2D Cutting-Stock (`/v1/packing/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def container_3d(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/packing/container-3d:solve", payload, idempotency_key=idempotency_key)

    def cutting_stock(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/packing/cutting-stock:solve", payload, idempotency_key=idempotency_key)


class _ComputeResource:
    """Thin-client wrapper for PodPack Cloud & GPU Cluster Packing (`/v1/compute/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def gpu_packing(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/compute/gpu-packing:solve", payload, idempotency_key=idempotency_key)


class _ManufacturingResource:
    """Thin-client wrapper for JobForge Manufacturing Flexible Job-Shop (`/v1/manufacturing/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def job_shop(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/manufacturing/job-shop:schedule", payload, idempotency_key=idempotency_key)


class _PricingResource:
    """Thin-client wrapper for PriceCurve Markdown & MediaCone Media-Mix (`/v1/pricing/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def markdown(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/pricing/markdown:optimize", payload, idempotency_key=idempotency_key)

    def media_mix(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/pricing/media-mix:optimize", payload, idempotency_key=idempotency_key)


class _SchedulingResource:
    """Thin-client wrapper for ShiftPulse Workforce, SurgFlow OR & TransitSync (`/v1/scheduling/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def workforce(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/scheduling/workforce:solve", payload, idempotency_key=idempotency_key)

    def surgical_or(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/scheduling/surgical-or:solve", payload, idempotency_key=idempotency_key)

    def transit(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/scheduling/transit:solve", payload, idempotency_key=idempotency_key)


class _ProcessResource:
    """Thin-client wrapper for RefinOpt Chemical & Refinery Blending OS (`/v1/process/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def blending(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/process/blending:solve", payload, idempotency_key=idempotency_key)


class _NetworksResource:
    """Thin-client wrapper for AeroLink Telecom, Cloud & Satellite Networks OS (`/v1/networks/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def allocate(self, mode: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint(f"/v1/networks/{mode}:allocate", payload, idempotency_key=idempotency_key)


class _CreditResource:
    """Thin-client wrapper for Parama Credit & Lending RAROC Book OS (`/v1/credit:*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def optimize_book(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/credit:optimize_book", payload, idempotency_key=idempotency_key)

    def underwrite_and_allocate(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        return self._client._post_portfolio_endpoint("/v1/credit:underwrite_and_allocate", payload, idempotency_key=idempotency_key)


class _OrbitSatResource:
    """Thin-client wrapper for OrbitSat Space, Constellations, Powered-Descent & SatCom (`/v1/orbitsat:*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def catalog(self) -> Dict[str, Any]:
        """Discover all OrbitSat Space & Satellite engines via GET /v1/orbitsat/catalog."""
        raw = self._client._request("GET", f"{self._client.root}/v1/orbitsat/catalog").json()
        return _validate_api_response(raw, require_certificate=False)

    def constellation_tasking(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Multi-satellite AEOS imaging & downlink scheduler via POST /v1/orbitsat:constellation_tasking."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:constellation_tasking", payload, idempotency_key=idempotency_key)

    def powered_descent(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Lossless Convexification (LCvx) rocket powered-descent guidance via POST /v1/orbitsat:powered_descent."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:powered_descent", payload, idempotency_key=idempotency_key)

    def conjunction_avoidance(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Orbital conjunction & debris Collision Avoidance Maneuver (CAM) via POST /v1/orbitsat:conjunction_avoidance."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:conjunction_avoidance", payload, idempotency_key=idempotency_key)

    def rf_satcom_beam(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Anti-jam multi-beam SatCom & tactical RF link-budget optimizer via POST /v1/orbitsat:rf_satcom_beam."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:rf_satcom_beam", payload, idempotency_key=idempotency_key)

    def rendezvous_rpo(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Autonomous 6-state CWH Spacecraft Rendezvous & Docking (RPO) via POST /v1/orbitsat:rendezvous_rpo."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:rendezvous_rpo", payload, idempotency_key=idempotency_key)

    def station_keeping(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Low-Thrust Electric Propulsion Station-Keeping MPC via POST /v1/orbitsat:station_keeping."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:station_keeping", payload, idempotency_key=idempotency_key)

    def oisl_routing(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Optical Inter-Satellite Link (OISL) Mega-Constellation Routing via POST /v1/orbitsat:oisl_routing."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:oisl_routing", payload, idempotency_key=idempotency_key)

    def launch_rideshare(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Launch Vehicle Rideshare Manifest & Orbital Phasing via POST /v1/orbitsat:launch_rideshare."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:launch_rideshare", payload, idempotency_key=idempotency_key)

    def walker_constellation(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Walker-Delta Constellation Design & Ground-Station Siting via POST /v1/orbitsat:walker_constellation."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:walker_constellation", payload, idempotency_key=idempotency_key)

    def orbital_transfer(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """OrbitSat: Multi-Impulse Hohmann, Split-Inclination, Bi-Elliptic & Phasing Transfer via POST /v1/orbitsat:orbital_transfer."""
        return self._client._post_portfolio_endpoint("/v1/orbitsat:orbital_transfer", payload, idempotency_key=idempotency_key)

    def show_charts(
        self,
        engine_endpoint: str,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetch executive 2-panel PNG dashboard + analytics from any `/v1/orbitsat:*` endpoint."""
        return self._client.verticals.show_charts(engine_endpoint, payload, save_path=save_path, show=show, idempotency_key=idempotency_key)


class _AeroLinkResource:
    """Thin-client wrapper for AeroLink Aviation, Fleet Readiness, Airlift & Resilient Networks (`/v1/aerolink:*`, `/v1/networks/*`)."""

    def __init__(self, client: ConicFolioClient):
        self._client = client

    def catalog(self) -> Dict[str, Any]:
        """Discover all AeroLink Aviation, Fleet & Network engines via GET /v1/aerolink/catalog."""
        raw = self._client._request("GET", f"{self._client.root}/v1/aerolink/catalog").json()
        return _validate_api_response(raw, require_certificate=False)

    def fleet_readiness(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: RAND METRIC fleet maintenance & multi-echelon LRU spares optimizer via POST /v1/aerolink:fleet_readiness."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:fleet_readiness", payload, idempotency_key=idempotency_key)

    def airlift_mission(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Strategic airlift mission routing & aircraft CG balance optimizer via POST /v1/aerolink:airlift_mission."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:airlift_mission", payload, idempotency_key=idempotency_key)

    def tanker_refueling(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Aerial Refueling Tanker & Receiver Co-Optimization (KARMA/AROE) via POST /v1/aerolink:tanker_refueling."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:tanker_refueling", payload, idempotency_key=idempotency_key)

    def tail_mro_recovery(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Integrated Tail Assignment, MRO Checks & IROPS Disruption Recovery via POST /v1/aerolink:tail_mro_recovery."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:tail_mro_recovery", payload, idempotency_key=idempotency_key)

    def atfm_ground_delay(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Air Traffic Flow Management (ATFM) & Ground Delay Program (GDP) via POST /v1/aerolink:atfm_ground_delay."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:atfm_ground_delay", payload, idempotency_key=idempotency_key)

    def contrail_trajectory(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: 4D Fuel & Contrail-Avoidance Eco-Trajectory Optimizer via POST /v1/aerolink:contrail_trajectory."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:contrail_trajectory", payload, idempotency_key=idempotency_key)

    def crew_pairing(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Airline Crew Pairing & FAR 117 / DGCA FDTL Legality Set-Covering via POST /v1/aerolink:crew_pairing."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:crew_pairing", payload, idempotency_key=idempotency_key)

    def utm_evtol_corridor(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Urban Air Mobility (eVTOL) & UTM 4D Drone Corridor Deconfliction via POST /v1/aerolink:utm_evtol_corridor."""
        return self._client._post_portfolio_endpoint("/v1/aerolink:utm_evtol_corridor", payload, idempotency_key=idempotency_key)

    def allocate_network(self, mode: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """AeroLink: Resilient N-1 aviation/telecom/satellite flow allocation via POST /v1/networks/{mode}:allocate."""
        return self._client._post_portfolio_endpoint(f"/v1/networks/{mode}:allocate", payload, idempotency_key=idempotency_key)

    def show_charts(
        self,
        engine_endpoint: str,
        payload: Dict[str, Any],
        *,
        save_path: Optional[str] = None,
        show: bool = True,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetch executive 2-panel PNG dashboard + analytics from any `/v1/aerolink:*` endpoint."""
        return self._client.verticals.show_charts(engine_endpoint, payload, save_path=save_path, show=show, idempotency_key=idempotency_key)


class ConicFolioClient(BaseAPIClient):
    """
    Unified Stripe-style SDK Client for the ConicFolio Optimization Platform:
      - Resource namespaces: ``.portfolio``, ``.industries``, ``.studies``,
        ``.catalog``, ``.telemetry``, ``.admin``
      - Lifecycle & validation: ``.connect()``, ``.validate()``, ``.reset()``,
        ``.reload()``, ``.close()``, ``with ConicFolioClient(...) as client:``
      - Direct estimators: ``.optimize(...)``, ``.fit(...)``, ``.predict()``,
        ``.fit_predict(...)``, ``.solve(...)``
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        endpoint_url: Optional[str] = None,
        default_model: str = "min_variance",
        max_retries: int = 2,
        timeout: float = 15.0,
        **parameters: Any,
    ):
        super().__init__(
            model_name=default_model,
            api_key=api_key,
            endpoint_url=endpoint_url,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            **parameters,
        )
        self.portfolio = _PortfolioResource(self)
        self.valuation = _ValuationResource(self)
        self.options = _OptionsResource(self)
        self.institutions = _InstitutionsResource(self)
        self.verticals = _VerticalsResource(self)
        self.food = _FoodResource(self)
        self.routing = _RoutingResource(self)
        self.grid = _GridResource(self)
        self.supply_chain = _SupplyChainResource(self)
        self.packing = _PackingResource(self)
        self.compute = _ComputeResource(self)
        self.manufacturing = _ManufacturingResource(self)
        self.pricing = _PricingResource(self)
        self.scheduling = _SchedulingResource(self)
        self.process = _ProcessResource(self)
        self.networks = _NetworksResource(self)
        self.credit = _CreditResource(self)
        self.orbitsat = _OrbitSatResource(self)
        self.aerolink = _AeroLinkResource(self)
        self.factors = _FactorsResource(self)
        self.backtest = _BacktestResource(self)
        self.agents = _AgentsResource(self)
        self.industries = _IndustriesResource(self)
        self.cookbook = _CookbookResource(self)
        self.keys = _KeysResource(self)
        self.studies = _StudiesResource(self)
        self.catalog = _CatalogResource(self)
        self.telemetry = _TelemetryResource(self)
        self.admin = _AdminResource(self)

    def optimize(
        self,
        model: Optional[str] = None,
        covariance_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        returns_matrix: Optional[Union[np.ndarray, Sequence[Sequence[float]]]] = None,
        expected_returns: Optional[Union[np.ndarray, Sequence[float]]] = None,
        parameters: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        self.weights_ = None
        payload: Dict[str, Any] = {
            "model": model or self.model_name or "min_variance",
            "parameters": {**self.parameters, **(parameters or {})},
        }
        exp_arr = np.asarray(expected_returns, dtype=np.float64) if expected_returns is not None else None
        expected_assets: Optional[int] = None
        if covariance_matrix is not None:
            mat = np.asarray(covariance_matrix, dtype=np.float64)
            self.validate(mat, exp_arr)
            if mat.shape[0] != mat.shape[1]:
                raise ValidationError("Covariance must be a square matrix.")
            payload["covariance_matrix"] = mat.tolist()
            expected_assets = int(mat.shape[1])
        if returns_matrix is not None:
            mat = np.asarray(returns_matrix, dtype=np.float64)
            self.validate(mat, exp_arr)
            if mat.shape[0] < 2:
                raise ValidationError("Scenario data requires at least two observations.")
            if expected_assets is not None and int(mat.shape[1]) != expected_assets:
                raise ValidationError("Covariance and scenarios must cover the same assets.")
            payload["returns_matrix"] = mat.tolist()
            expected_assets = int(mat.shape[1])
        elif covariance_matrix is None:
            raise ValidationError("Either covariance_matrix or returns_matrix must be provided.")
        if exp_arr is not None:
            payload["expected_returns"] = exp_arr.tolist()

        raw = self._request(
            "POST",
            self.endpoint_url,
            json_payload=payload,
            idempotency_key=idempotency_key,
        ).json()
        res = _validate_api_response(raw, expected_assets=expected_assets, require_certificate=False)
        if "weights" not in res or res["weights"] is None:
            raise ConicFolioAPIError("Backend response did not include portfolio weights.")
        self.weights_ = np.asarray(res["weights"], dtype=np.float64)
        self.solve_time_ms_ = res.get("solve_time_ms")
        self.effective_assets_ = res.get("effective_assets")
        self.rate_limit_info_ = res.get("rate_limit", {})
        self.last_result_ = res
        return res

    def cross_industry(
        self, problem_type: str, idempotency_key: Optional[str] = None, **params: Any
    ) -> Dict[str, Any]:
        res = self._request(
            "POST",
            f"{self.root}/v1/public/cross-industry/solve",
            json_payload={"problem_type": problem_type, "params": params},
            idempotency_key=idempotency_key,
        ).json()
        self.last_result_ = res
        return res

    def recommend(self, **spec: Any) -> Dict[str, Any]:
        return self._request("POST", f"{self.root}/v1/catalog/recommend", json_payload=spec).json()

    def study(
        self,
        bounds: Sequence[Tuple[float, float]],
        strategy: str = "gp_ei",
        n_startup_trials: int = 6,
    ) -> OptimizationStudyClient:
        return OptimizationStudyClient(
            bounds=bounds,
            strategy=strategy,
            n_startup_trials=n_startup_trials,
            api_key=self.api_key,
            base_url=self.root,
        )

    def fit(
        self,
        X: np.ndarray,
        y: Optional[np.ndarray] = None,
        model: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ):
        mat = np.asarray(X, dtype=np.float64)
        if _uses_covariance(mat, model or self.model_name):
            self.optimize(model=model, covariance_matrix=mat, expected_returns=y, parameters=params, idempotency_key=idempotency_key)
        else:
            self.optimize(model=model, returns_matrix=mat, expected_returns=y, parameters=params, idempotency_key=idempotency_key)
        return self

    def predict(self, X: Optional[np.ndarray] = None) -> np.ndarray:
        if self.weights_ is None:
            raise RuntimeError("ConicFolioClient has not solved a portfolio yet. Call fit() or optimize() first.")
        return self.weights_

    def fit_predict(
        self,
        X: np.ndarray,
        y: Optional[np.ndarray] = None,
        model: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> np.ndarray:
        return self.fit(X, y=y, model=model, idempotency_key=idempotency_key, **params).predict()

    def solve(
        self,
        target: Union[str, np.ndarray],
        y: Optional[np.ndarray] = None,
        model: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **params: Any,
    ) -> Dict[str, Any]:
        """Dispatch either a cross-industry problem string or a portfolio matrix cleanly."""
        if isinstance(target, str):
            return self.cross_industry(target, idempotency_key=idempotency_key, **params)
        mat = np.asarray(target, dtype=np.float64)
        if mat.ndim == 2 and mat.shape[0] == mat.shape[1]:
            return self.optimize(
                model=model, covariance_matrix=mat, expected_returns=y, parameters=params, idempotency_key=idempotency_key
            )
        return self.optimize(
            model=model, returns_matrix=mat, expected_returns=y, parameters=params, idempotency_key=idempotency_key
        )

    # ── Institutional Buy-Side FolioQuant Engines (AMCs, ETFs, Hedge Funds, PE, VC, Family Offices) ──

    def _post_portfolio_endpoint(
        self, path: str, payload: Dict[str, Any], idempotency_key: Optional[str] = None
    ) -> Dict[str, Any]:
        res = self._request(
            "POST",
            f"{self.root}{path}",
            json_payload=dict(payload),
            idempotency_key=idempotency_key,
        ).json()
        self.last_result_ = res
        return res

    def portfolio_dcc_garch(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Estimate dynamic GJR-GARCH(1,1) + DCC(1,1) conditional covariance via POST /v1/portfolio:dcc_garch."""
        return self._post_portfolio_endpoint("/v1/portfolio:dcc_garch", payload, idempotency_key=idempotency_key)

    def portfolio_index_tracking(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize AMC index tracking with buy-only SIP inflows & ADV caps via POST /v1/portfolio:index_tracking."""
        return self._post_portfolio_endpoint("/v1/portfolio:index_tracking", payload, idempotency_key=idempotency_key)

    def portfolio_fixed_income(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize debt-fund & target-maturity bond ladders via POST /v1/portfolio:fixed_income."""
        return self._post_portfolio_endpoint("/v1/portfolio:fixed_income", payload, idempotency_key=idempotency_key)

    def portfolio_liquidity_stress(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Run SEBI-protocol redemption liquidity stress & swing pricing via POST /v1/portfolio:liquidity_stress."""
        return self._post_portfolio_endpoint("/v1/portfolio:liquidity_stress", payload, idempotency_key=idempotency_key)

    def portfolio_attribution(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Compute Carino-linked Brinson-Fachler attribution & factor MCTE via POST /v1/portfolio:attribution."""
        return self._post_portfolio_endpoint("/v1/portfolio:attribution", payload, idempotency_key=idempotency_key)

    def portfolio_pe_pacing(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize PE & Private Credit J-curve pacing, desmoothing & waterfall via POST /v1/portfolio:pe_pacing."""
        return self._post_portfolio_endpoint("/v1/portfolio:pe_pacing", payload, idempotency_key=idempotency_key)

    def portfolio_vc_reserves(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize VC power-law fund construction & pro-rata follow-on reserves via POST /v1/portfolio:vc_reserves."""
        return self._post_portfolio_endpoint("/v1/portfolio:vc_reserves", payload, idempotency_key=idempotency_key)

    def portfolio_family_office(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize Family Office TPA, multi-entity asset location & survival via POST /v1/portfolio:family_office."""
        return self._post_portfolio_endpoint("/v1/portfolio:family_office", payload, idempotency_key=idempotency_key)

    def portfolio_multi_prime(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize Hedge Fund multi-prime margin, borrow & cross-margin netting via POST /v1/portfolio:multi_prime."""
        return self._post_portfolio_endpoint("/v1/portfolio:multi_prime", payload, idempotency_key=idempotency_key)

    def portfolio_etf_basket(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """Optimize AMC ETF custom creation/redemption baskets & tax-free heartbeats via POST /v1/portfolio:etf_basket."""
        return self._post_portfolio_endpoint("/v1/portfolio:etf_basket", payload, idempotency_key=idempotency_key)

    def folioquant_catalog(
        self,
        *,
        persona: Optional[str] = None,
        pillar: Optional[str] = None,
        audience: str = "all",
        query: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Discover all FolioQuant features grouped by persona & pillar via GET /v1/folioquant/catalog."""
        params: Dict[str, Any] = {"audience": audience}
        if persona is not None:
            params["persona"] = persona
        if pillar is not None:
            params["pillar"] = pillar
        if query is not None:
            params["q"] = query
        raw = self._request("GET", f"{self.root}/v1/folioquant/catalog", params=params).json()
        return _validate_api_response(raw, require_certificate=False)

    def folioquant_recommend(
        self,
        query: str,
        *,
        persona: Optional[str] = None,
        audience: str = "all",
        top_k: int = 4,
    ) -> Dict[str, Any]:
        """Describe a financial goal in plain English to get matched FolioQuant endpoints & starter payloads."""
        body: Dict[str, Any] = {"query": query, "audience": audience, "top_k": int(top_k)}
        if persona is not None:
            body["persona"] = persona
        return self._post_portfolio_endpoint("/v1/folioquant:recommend", body)

    def folioquant_autopilot(
        self,
        payload: Dict[str, Any],
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Run dual-audience FolioQuant Autopilot (CVaR-DRO + Risk Parity + MVO + stress tests + plain-English summary)."""
        return self._post_portfolio_endpoint("/v1/folioquant:autopilot", payload, idempotency_key=idempotency_key)

    def folioquant_goal_plan(
        self,
        payload: Dict[str, Any],
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Run heavy-tailed Student-t Monte Carlo wealth, SIP & safe-withdrawal-rate planner via POST /v1/folioquant:goal_plan."""
        return self._post_portfolio_endpoint("/v1/folioquant:goal_plan", payload, idempotency_key=idempotency_key)
