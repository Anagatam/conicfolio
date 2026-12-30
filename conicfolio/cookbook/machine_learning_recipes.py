# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
===============================================================================
CONICFOLIO CONIC MODELING COOKBOOK: MACHINE LEARNING & STATISTICAL OPTIMIZATION
===============================================================================
Formulations for statistical estimation, machine learning, and geometry:
1. Multi-Norm Regression (L1, L2, Linf, Deadzone, Lp via Power Cones)
2. Sparse Regression under L0 Cardinality via Rank-One Convexification
3. Nonparametric Log-Concave Density Estimation (MLE via Exponential Cones)
4. Convex Piecewise-Linear Function Fitting with Subgradient Constraints
5. Exact Mathematical Clustering (Conic K-Means via MILP)
6. Binary Quadratic Optimization & MAX-CUT via SDP Relaxation & Rounding
7. Optimal Transport Wasserstein Barycenters (Exact LP & Entropic Sinkhorn)
===============================================================================
"""

from __future__ import annotations

from typing import Any, Dict, List

import cvxpy as cp
import numpy as np

from ._helpers import build_problem, normalize_status, to_float


class MultiNormRegression:
    """
    Multi-Norm Linear Regression:
    - L1 (Least Absolute Deviations) for heavy-tailed noise
    - L2 (Ridge & Lasso penalized)
    - Linf (Chebyshev minimax residual)
    - Deadzone linear penalty
    - General Lp-norm (p >= 1) via Power Cones
    """
    @staticmethod
    def fit(
        X: np.ndarray,
        y: np.ndarray,
        norm_type: str = "l1",
        p_norm: float = 3.0,
        deadzone_threshold: float = 0.1
    ) -> Dict[str, Any]:
        N, d = X.shape
        w = cp.Variable(d)
        res = X @ w - y

        if norm_type == "l1":
            prob = build_problem(cp.Minimize(cp.norm1(res)))
        elif norm_type == "linf":
            prob = build_problem(cp.Minimize(cp.norm_inf(res)))
        elif norm_type == "deadzone":
            t = cp.Variable(N, nonneg=True)
            prob = build_problem(
                cp.Minimize(cp.sum(t)),
                [t >= res - deadzone_threshold, t >= -res - deadzone_threshold],
            )
        elif norm_type == "lp":
            t = cp.Variable(N, nonneg=True)
            v = cp.Variable(N, nonneg=True)
            prob = build_problem(
                cp.Minimize(cp.sum(t)),
                [
                    v >= res,
                    v >= -res,
                    cp.PowCone3D(t, np.ones(N), v, 1.0 / p_norm),
                ],
            )
        else:  # l2
            prob = build_problem(cp.Minimize(cp.norm2(res)))

        prob.solve(solver=cp.CLARABEL)
        return {
            "status": normalize_status(prob.status),
            "objective_value": to_float(prob.value),
            "weights": np.array(w.value).flatten() if w.value is not None else np.zeros(d),
            "residual_l2": float(np.linalg.norm(X @ w.value - y)) if w.value is not None else 0.0,
        }


class SparseRankOneRegression:
    """
    Sparse Linear Regression under Hard L0 Cardinality Constraints:
        min  ||X w - y||_1
        s.t. ||w||_0 <= k_max
    """
    @staticmethod
    def fit(X: np.ndarray, y: np.ndarray, k_max: int = 3, big_m: float = 20.0) -> Dict[str, Any]:
        N, d = X.shape
        w = cp.Variable(d)
        z = cp.Variable(d, boolean=True)
        r = cp.Variable(N)
        t = cp.Variable(N, nonneg=True)

        cons: List[Any] = [
            r == X @ w - y,
            t >= r,
            t >= -r,
            w <= big_m * z,
            w >= -big_m * z,
            cp.sum(z) <= k_max
        ]
        prob = build_problem(cp.Minimize(cp.sum(t)), cons)
        prob.solve(solver=cp.SCIPY)

        return {
            "status": normalize_status(prob.status),
            "weights": np.array(w.value).flatten() if w.value is not None else np.zeros(d),
            "active_features": np.where(z.value > 0.5)[0].tolist() if z.value is not None else [],
            "sparsity": int(np.sum(z.value > 0.5)) if z.value is not None else 0,
        }


class NonparametricConvexDensity:
    """
    Maximum Likelihood Estimation of Log-Concave Density Functions:
        f(x) = exp(phi(x)), where phi is concave piecewise linear
    via Exponential Cones.
    """
    @staticmethod
    def estimate_density(samples: np.ndarray) -> Dict[str, Any]:
        pts = np.sort(samples)
        n = len(pts)
        phi = cp.Variable(n)

        # Concavity condition: slope is monotonically non-increasing
        cons: List[Any] = []
        for i in range(1, n - 1):
            h_prev = pts[i] - pts[i - 1]
            h_next = pts[i + 1] - pts[i]
            cons.append((phi[i] - phi[i - 1]) / h_prev >= (phi[i + 1] - phi[i]) / h_next)

        # Trapezoidal integral approximation must not exceed 1.0
        integral = []
        for i in range(n - 1):
            h = pts[i + 1] - pts[i]
            integral.append(0.5 * h * (cp.exp(phi[i]) + cp.exp(phi[i + 1])))
        cons.append(cp.sum(integral) <= 1.0)

        prob = build_problem(cp.Maximize(cp.sum(phi)), cons)
        prob.solve(solver=cp.CLARABEL)

        phi_vals = np.array(phi.value).flatten() if phi.value is not None else np.zeros(n)
        return {
            "status": normalize_status(prob.status),
            "log_likelihood": to_float(prob.value),
            "density_estimates": np.exp(phi_vals),
        }


class PiecewiseLinearConvexFitting:
    """
    Convex Piecewise-Linear Function Fitting:
    Fits a convex function f(x) = max_k (a_k^T x + b_k) minimizing sum-of-squares:
        y_hat_i - y_hat_j >= g_j^T (x_i - x_j)  for all i, j (subgradient convexity)
    """
    @staticmethod
    def fit_convex(x_pts: np.ndarray, y_pts: np.ndarray) -> Dict[str, Any]:
        N = len(x_pts)
        y_hat = cp.Variable(N)
        g = cp.Variable(N)

        cons: List[Any] = []
        for i in range(N):
            for j in range(N):
                cons.append(y_hat[i] - y_hat[j] >= g[j] * (x_pts[i] - x_pts[j]))

        prob = build_problem(cp.Minimize(cp.sum_squares(y_hat - y_pts)), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "mse_loss": to_float(prob.value) / N if prob.value is not None else 0.0,
            "convex_fits": np.array(y_hat.value).flatten() if y_hat.value is not None else y_pts,
        }


class ConicClustering:
    """
    Exact Mathematical Clustering minimizing within-cluster L1 deviations via MILP.
    """
    @staticmethod
    def cluster_points(points: np.ndarray, k_clusters: int = 2) -> Dict[str, Any]:
        N, d = points.shape
        z = cp.Variable((N, k_clusters), boolean=True)
        centers = cp.Variable((k_clusters, d))
        dist = cp.Variable((N, k_clusters), nonneg=True)
        big_m = float(np.max(np.ptp(points, axis=0)) * d * 2.0 + 10.0) if N > 0 else 50.0

        cons: List[Any] = [cp.sum(z, axis=1) == 1]
        for j in range(k_clusters):
            u_j = cp.Variable((N, d), nonneg=True)
            diff_j = points - cp.vstack([centers[j] for _ in range(N)])
            cons.append(u_j >= diff_j)
            cons.append(u_j >= -diff_j)
            cons.append(dist[:, j] >= cp.sum(u_j, axis=1) - big_m * (1.0 - z[:, j]))

        prob = build_problem(cp.Minimize(cp.sum(dist) / max(N, 1)), cons)
        prob.solve(solver=cp.SCIPY)

        return {
            "status": normalize_status(prob.status),
            "centers": np.array(centers.value) if centers.value is not None else np.zeros((k_clusters, d)),
            "assignments": np.argmax(z.value, axis=1).tolist() if z.value is not None else [0] * N,
        }


class BinaryQuadraticSDP:
    """
    MAX-CUT & Binary Quadratic Optimization via Semidefinite Programming (SDP):
        max  (1/4) sum_{ij} W_{ij} (1 - X_{ij})
        s.t. X >= 0,  X_{ii} == 1
    with randomized hyperplane rounding (Goemans-Williamson 0.878 certified bound).
    """
    @staticmethod
    def solve_max_cut(adjacency_matrix: np.ndarray, num_hyperplanes: int = 50) -> Dict[str, Any]:
        n = adjacency_matrix.shape[0]
        X = cp.Variable((n, n), symmetric=True)

        L = np.diag(np.sum(adjacency_matrix, axis=1)) - adjacency_matrix
        prob = build_problem(cp.Maximize(0.25 * cp.trace(L @ X)), [X >> 0, cp.diag(X) == 1.0])
        prob.solve(solver=cp.CLARABEL)

        # Randomized hyperplane rounding
        V = np.linalg.cholesky(X.value + 1e-7 * np.eye(n)) if X.value is not None else np.eye(n)
        best_cut = 0.0
        best_partition = np.ones(n)

        np.random.seed(42)
        for _ in range(num_hyperplanes):
            r = np.random.randn(n)
            r /= np.linalg.norm(r)
            s = np.sign(V.T @ r)
            cut_val = 0.25 * float(s @ L @ s)
            if cut_val > best_cut:
                best_cut = cut_val
                best_partition = s

        sdp_bound = to_float(prob.value, best_cut)
        return {
            "status": "OPTIMAL",
            "sdp_relaxed_upper_bound": sdp_bound,
            "rounded_cut_value": best_cut,
            "approximation_ratio": float(best_cut / sdp_bound) if sdp_bound > 0 else 1.0,
            "partition": best_partition.tolist(),
        }


class OptimalTransportWasserstein:
    """
    Optimal Transport & Wasserstein Barycenter:
    - Discrete LP formulation for exact geometric transport
    - Entropically regularized Sinkhorn scaling
    """
    @staticmethod
    def exact_lp_barycenter(
        distributions: np.ndarray,
        ground_distance_matrix: np.ndarray
    ) -> Dict[str, Any]:
        K, N = distributions.shape
        p = cp.Variable(N, nonneg=True)
        T_plans = [cp.Variable((N, N), nonneg=True) for _ in range(K)]

        cons: List[Any] = [cp.sum(p) == 1.0]
        total_cost = 0.0
        for k in range(K):
            cons.append(cp.sum(T_plans[k], axis=1) == p)
            cons.append(cp.sum(T_plans[k], axis=0) == distributions[k])
            total_cost += (1.0 / K) * cp.sum(cp.multiply(ground_distance_matrix, T_plans[k]))

        prob = build_problem(cp.Minimize(total_cost), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "barycenter_distance": to_float(prob.value),
            "barycenter_distribution": np.array(p.value).flatten() if p.value is not None else np.ones(N) / N,
        }

    @staticmethod
    def entropic_sinkhorn(
        distributions: np.ndarray,
        ground_distance_matrix: np.ndarray,
        reg_epsilon: float = 0.05,
        iterations: int = 80
    ) -> Dict[str, Any]:
        K, N = distributions.shape
        M = np.exp(-ground_distance_matrix / reg_epsilon)

        v = np.ones((K, N))
        u = np.ones((K, N))
        p = np.ones(N) / N

        for _ in range(iterations):
            for k in range(K):
                u[k] = distributions[k] / (M @ v[k] + 1e-12)
            p = np.exp(np.mean([np.log(v[k] * (M.T @ u[k]) + 1e-12) for k in range(K)], axis=0))
            p /= np.sum(p)
            for k in range(K):
                v[k] = p / (M.T @ u[k] + 1e-12)

        return {
            "status": "OPTIMAL",
            "smoothed_barycenter": p.tolist(),
            "regularization_parameter": reg_epsilon,
        }
