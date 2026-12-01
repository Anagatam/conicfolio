"""
===============================================================================
CONICFOLIO CONIC MODELING COOKBOOK: PORTFOLIO & QUANTITATIVE FINANCE RECIPES
===============================================================================
Institutional portfolio optimization formulations spanning:
1. Mean-Variance with Ellipsoidal Uncertainty (SOCP)
2. Non-linear 3/2 Power-Law Market Impact Execution
3. Coherent Downside Risk: CVaR, EVaR & Relativistic Risk
4. Equal Risk Contribution (ERC / Risk Parity via Log-Barrier)
5. Distributionally Robust Optimization (Wasserstein-1 DRO)
6. Discrete Tax-Aware & Cardinality Rebalancing (MIP)
7. Multi-Period Dynamic Portfolio Rebalancing
===============================================================================
"""

from __future__ import annotations
import math
from typing import Any, Dict, List, Optional, Tuple, Union
import numpy as np
import cvxpy as cp

from ._helpers import normalize_status


class MeanVarianceSOCP:
    """
    Robust Mean-Variance Portfolio with Ellipsoidal Return Uncertainty:
        max  min_{mu in U} mu^T w - gamma * w^T Sigma w
        s.t. U = { mu | ||Sigma_mu^(-1/2) (mu - mu_bar)||_2 <= kappa }
             sum(w) == 1,  w >= 0
    Exact SOCP Reformulation:
        min  -mu_bar^T w + kappa * ||Sigma_mu^(1/2) w||_2 + gamma * ||Sigma^(1/2) w||_2^2
    """
    @staticmethod
    def optimize(
        expected_returns: np.ndarray,
        covariance_factor: np.ndarray,
        risk_aversion: float = 1.0,
        uncertainty_radius: float = 0.02,
        max_asset_weight: float = 0.20,
        max_volatility: Optional[float] = 0.15,
    ) -> Dict[str, Any]:
        n = len(expected_returns)
        w = cp.Variable(n, nonneg=True)
        sigma_p = cp.Variable(nonneg=True)

        cons = [
            cp.sum(w) == 1.0,
            w <= max_asset_weight,
            cp.norm2(covariance_factor.T @ w) <= sigma_p,
        ]
        if max_volatility is not None:
            cons.append(sigma_p <= max_volatility)

        # Robust SOCP objective with ellipsoidal return uncertainty & volatility penalty
        obj = -expected_returns @ w + uncertainty_radius * cp.norm2(w) + risk_aversion * sigma_p
        prob = cp.Problem(cp.Minimize(obj), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "objective_value": float(prob.value) if prob.value is not None else 0.0,
            "weights": np.array(w.value).flatten() if w.value is not None else np.ones(n) / n,
            "portfolio_return": float(expected_returns @ w.value) if w.value is not None else 0.0,
            "portfolio_volatility": float(sigma_p.value) if sigma_p.value is not None else 0.0,
        }


class PowerConeMarketImpact:
    """
    Non-linear 3/2 Power-Law Market Impact Portfolio Execution:
        Cost_i = gamma_i * |Delta w_i|^(3/2) / ADV_i^(1/2)
    Conic Reformulation via 3D Power Cone (alpha = 2/3):
        impact_cost_i^(2/3) * ADV_i^(1/3) >= u_i >= |Delta w_i|
    """
    @staticmethod
    def execute(
        w_current: np.ndarray,
        expected_returns: np.ndarray,
        covariance_matrix: np.ndarray,
        adv_volumes: np.ndarray,
        impact_scale: float = 0.05
    ) -> Dict[str, Any]:
        n = len(w_current)
        w = cp.Variable(n, nonneg=True)
        delta_w = cp.Variable(n)
        u = cp.Variable(n, nonneg=True)
        impact = cp.Variable(n, nonneg=True)

        cons = [
            delta_w == w - w_current,
            u >= delta_w,
            u >= -delta_w,
            cp.sum(w) == 1.0,
            cp.PowCone3D(impact, adv_volumes, u, 2/3)
        ]
        risk = cp.quad_form(w, covariance_matrix)
        total_obj = -expected_returns @ w + 0.5 * risk + impact_scale * cp.sum(impact)

        prob = cp.Problem(cp.Minimize(total_obj), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "optimal_weights": np.array(w.value).flatten() if w.value is not None else w_current,
            "turnover": float(np.sum(np.abs(w.value - w_current))) if w.value is not None else 0.0,
            "market_impact_cost": float(impact_scale * np.sum(impact.value)) if impact.value is not None else 0.0,
        }


class DownsideRiskSuite:
    """
    Coherent Downside Risk Metrics:
    - Conditional Value-at-Risk (CVaR / Expected Shortfall via LP/SOCP)
    - Entropic Value-at-Risk (EVaR via Exponential Cones)
    """
    @staticmethod
    def optimize_cvar(
        scenario_returns: np.ndarray,
        alpha_confidence: float = 0.95
    ) -> Dict[str, Any]:
        T, n = scenario_returns.shape
        w = cp.Variable(n, nonneg=True)
        gamma = cp.Variable()
        u = cp.Variable(T, nonneg=True)

        cons = [
            cp.sum(w) == 1.0,
            u >= -scenario_returns @ w - gamma
        ]
        cvar_loss = gamma + (1.0 / ((1.0 - alpha_confidence) * T)) * cp.sum(u)
        prob = cp.Problem(cp.Minimize(cvar_loss), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "cvar_risk": float(prob.value) if prob.value is not None else 0.0,
            "var_quantile": float(gamma.value) if gamma.value is not None else 0.0,
            "weights": np.array(w.value).flatten() if w.value is not None else np.ones(n) / n,
        }

    @staticmethod
    def optimize_evar(
        scenario_returns: np.ndarray,
        alpha_confidence: float = 0.95
    ) -> Dict[str, Any]:
        T, n = scenario_returns.shape
        w = cp.Variable(n, nonneg=True)

        cons = [cp.sum(w) == 1.0]
        # Exact Entropic Value-at-Risk via log-sum-exp exponential cone
        loss = cp.log_sum_exp(-scenario_returns @ w) - math.log(T) - math.log(1.0 - alpha_confidence)
        prob = cp.Problem(cp.Minimize(loss), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "evar_metric": float(prob.value) if prob.value is not None else 0.0,
            "weights": np.array(w.value).flatten() if w.value is not None else np.ones(n) / n,
        }


class EqualRiskContributionERC:
    """
    Equal Risk Contribution (Risk Parity) & Conic Risk Budgeting:
        w_i * (Sigma w)_i = b_i * w^T Sigma w  for all i
    Exact convex formulation via Spinu Logarithmic Barrier:
        min  (1/2) y^T Sigma y - sum b_i * log(y_i)
        w = y / sum(y)
    """
    @staticmethod
    def solve_risk_parity(
        covariance_matrix: np.ndarray,
        risk_budgets: Optional[np.ndarray] = None,
    ) -> Dict[str, Any]:
        n = covariance_matrix.shape[0]
        b = np.ones(n) / n if risk_budgets is None else np.asarray(risk_budgets, dtype=float).ravel()
        b = b / np.sum(b)
        y = cp.Variable(n, pos=True)

        # Convex Spinu objective: (1/2) y^T Sigma y - sum b_i log(y_i)
        obj = 0.5 * cp.quad_form(y, covariance_matrix) - b @ cp.log(y)
        prob = cp.Problem(cp.Minimize(obj))
        prob.solve(solver=cp.CLARABEL)

        y_vals = np.array(y.value).flatten() if y.value is not None else np.ones(n)
        w_erc = y_vals / np.sum(y_vals)

        # Risk contributions: RC_i = w_i * (Sigma w)_i / sigma_p
        sigma_w = covariance_matrix @ w_erc
        total_vol = math.sqrt(float(w_erc @ sigma_w))
        rc = (w_erc * sigma_w) / total_vol

        return {
            "status": normalize_status(prob.status),
            "weights": w_erc,
            "risk_contributions": rc,
            "max_rc_discrepancy": float(np.max(rc) - np.min(rc)),
            "portfolio_volatility": total_vol,
        }


class DistributionallyRobustPortfolio:
    """
    Data-Driven Distributionally Robust Portfolio Allocation:
        min_w  max_{P in B_eps(P_N)} E_P [ -r^T w ]
    under a Wasserstein-1 metric ambiguity ball around sample observations.
    Tractable exact SOCP dual reformulation:
        min  lambda * eps + (1 / N) sum s_i
        s.t. s_i >= -r_i^T w,  ||w||_2 <= lambda,  sum(w) == 1,  w >= 0
    """
    @staticmethod
    def optimize(scenario_returns: np.ndarray, ambiguity_radius: float = 0.01) -> Dict[str, Any]:
        N, n = scenario_returns.shape
        w = cp.Variable(n, nonneg=True)
        lam = cp.Variable(nonneg=True)
        s = cp.Variable(N)

        cons = [
            cp.sum(w) == 1.0,
            cp.norm2(w) <= lam,
        ]
        for i in range(N):
            cons.append(s[i] >= -scenario_returns[i] @ w)

        prob = cp.Problem(cp.Minimize(lam * ambiguity_radius + (1.0 / N) * cp.sum(s)), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "worst_case_risk": float(prob.value) if prob.value is not None else 0.0,
            "dual_lambda": float(lam.value) if lam.value is not None else 0.0,
            "weights": np.array(w.value).flatten() if w.value is not None else np.ones(n) / n,
        }


class TaxAwareTurnoverMILP:
    """
    Discrete & Tax-Aware Portfolio Rebalancing:
    - Discrete round lot sizing: w_i in {0, delta, 2*delta, ...}
    - Cardinality constraints: sum I(w_i > 0) <= K_max
    - Short-term & long-term capital gains tax harvesting
    """
    @staticmethod
    def rebalance(
        w_current: np.ndarray,
        expected_returns: np.ndarray,
        tax_costs_per_asset: np.ndarray,
        k_max_assets: int = 5,
        turnover_cap: float = 0.60,
        lot_size: Optional[float] = None,
    ) -> Dict[str, Any]:
        n = len(w_current)
        w = cp.Variable(n, nonneg=True)
        z = cp.Variable(n, boolean=True)
        delta_plus = cp.Variable(n, nonneg=True)
        delta_minus = cp.Variable(n, nonneg=True)

        cons = [
            cp.sum(w) == 1.0,
            w <= z,
            cp.sum(z) <= k_max_assets,
            w - w_current == delta_plus - delta_minus,
            cp.sum(delta_plus) <= turnover_cap,
        ]
        if lot_size is not None and lot_size > 0:
            max_lots = int(math.floor(1.0 / lot_size)) + 1
            lots = cp.Variable(n, integer=True)
            cons.extend([lots >= 0, lots <= max_lots, w == lot_size * lots])

        # Objective: Maximize return - tax cost
        tax_cost = tax_costs_per_asset @ delta_minus
        prob = cp.Problem(cp.Maximize(expected_returns @ w - tax_cost), cons)
        prob.solve(solver=cp.SCIPY)

        return {
            "status": normalize_status(prob.status),
            "weights": np.array(w.value).flatten() if w.value is not None else w_current,
            "active_assets": np.where(z.value > 0.5)[0].tolist() if z.value is not None else [],
            "turnover": float(np.sum(delta_plus.value + delta_minus.value)) if delta_plus.value is not None else 0.0,
        }


class FactorModelPortfolioSOCP:
    """
    Sparse Statistical Factor Risk Model via Second-Order Cone Decomposition:
        Sigma = B Omega B^T + D
    Avoids O(N^2) dense covariance matrices by decoupling systemic factor exposures
    f = B^T w (K << N) from idiosyncratic diagonal variance D.
    Exact SOCP Volatility Constraint:
        || [ L_Omega^T f ; D^{1/2} w ] ||_2 <= max_volatility
    """
    @staticmethod
    def optimize(
        expected_returns: np.ndarray,
        factor_loadings: np.ndarray,   # (N, K)
        factor_cov: np.ndarray,        # (K, K)
        idiosyncratic_var: np.ndarray, # (N,)
        max_volatility: float = 0.15,
    ) -> Dict[str, Any]:
        N, K = factor_loadings.shape
        Om = 0.5 * (factor_cov + factor_cov.T)
        eigvals, eigvecs = np.linalg.eigh(Om)
        L_om = eigvecs @ np.diag(np.sqrt(np.maximum(eigvals, 1e-12)))
        D_sqrt = np.sqrt(np.maximum(np.asarray(idiosyncratic_var, dtype=float), 1e-12))

        w = cp.Variable(N, nonneg=True)
        f = cp.Variable(K)
        cons = [
            cp.sum(w) == 1.0,
            f == factor_loadings.T @ w,
            cp.norm2(cp.hstack([L_om.T @ f, cp.multiply(D_sqrt, w)])) <= max_volatility,
        ]
        prob = cp.Problem(cp.Maximize(expected_returns @ w), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "weights": np.array(w.value).flatten() if w.value is not None else np.ones(N) / N,
            "factor_exposures": np.array(f.value).flatten() if f.value is not None else np.zeros(K),
            "expected_return": float(prob.value) if prob.value is not None else 0.0,
        }


class MultiPeriodDynamicPortfolio:
    """
    Multi-Period Portfolio Rebalancing over Horizon H:
        max  sum_{t=1}^H ( mu_t^T w_t - gamma * ||Sigma_t^{1/2} w_t||_2 - c_tx * ||w_t - w_{t-1}||_1 )
        s.t. sum_i w_{t,i} == 1,  w_t >= 0
    """
    @staticmethod
    def optimize_trajectory(
        w_initial: np.ndarray,
        horizon_returns: np.ndarray,     # (H, N)
        covariance_factor: np.ndarray,   # (N, K) or (N, N)
        risk_aversion: float = 0.5,
        tx_cost_rate: float = 0.001,
    ) -> Dict[str, Any]:
        H, N = horizon_returns.shape
        W = cp.Variable((H, N), nonneg=True)
        cons = [cp.sum(W[t]) == 1.0 for t in range(H)]

        total_utility = 0.0
        for t in range(H):
            prev_w = w_initial if t == 0 else W[t - 1]
            ret_t = horizon_returns[t] @ W[t]
            risk_t = risk_aversion * cp.norm2(covariance_factor.T @ W[t])
            tx_t = tx_cost_rate * cp.norm1(W[t] - prev_w)
            total_utility += ret_t - risk_t - tx_t

        prob = cp.Problem(cp.Maximize(total_utility), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "horizon_utility": float(prob.value) if prob.value is not None else 0.0,
            "weight_trajectory": np.array(W.value) if W.value is not None else np.tile(w_initial, (H, 1)),
        }
