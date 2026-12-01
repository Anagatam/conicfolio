"""
===============================================================================
CONICFOLIO CONIC MODELING COOKBOOK: CANONICAL CONE RECIPES
===============================================================================
Canonical mathematical representations, duality mappings, and high-performance
interior-point solvers for standard and specialized convex cones:
1. Second-Order Cones & Rotated Quadratic Cones (SOCP)
2. 3D & Multidimensional Power Cones (p-Norm Decomposition)
3. Exponential Cones (Entropy, Softplus, Log-Sum-Exp, Lambert-W)
4. Semidefinite Cones & Matrix Inequalities (SDP, LMIs, SOS)
5. Geometric & Harmonic Mean Conic Towers
===============================================================================
"""

from __future__ import annotations
import math
from typing import Any, Dict, List, Optional, Tuple, Union
import numpy as np
import cvxpy as cp

from ._helpers import normalize_status


class SecondOrderCone:
    """
    Second-Order Cone (Lorentz / Ice-Cream Cone) & Rotated Quadratic Cone Recipes:
        Q_n = { (x, t) in R^n x R | ||x||_2 <= t }
        Q_r = { (x, y, z) in R x R x R^n | ||z||_2^2 <= 2 x y,  x >= 0, y >= 0 }
    """
    @staticmethod
    def solve_socp_ball_constraint(
        c: np.ndarray,
        A_list: List[np.ndarray],
        b_list: List[np.ndarray],
        d_list: List[float]
    ) -> Dict[str, Any]:
        """
        Solves:
            min  c^T x
            s.t. ||A_i x + b_i||_2 <= d_i,  i = 1, ..., m
        """
        n = len(c)
        x = cp.Variable(n)
        cons = [cp.norm2(A_list[i] @ x + b_list[i]) <= d_list[i] for i in range(len(A_list))]
        prob = cp.Problem(cp.Minimize(c @ x), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "objective_value": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.zeros(n),
        }

    @staticmethod
    def solve_rotated_quadratic_cone(
        Q_matrix: np.ndarray,
        c_vector: np.ndarray,
        radius_bound: float = 1.0
    ) -> Dict[str, Any]:
        """
        Solves convex quadratic minimization via explicit Rotated Second-Order Cone:
            min  s + c^T x
            s.t. (s, 1, L^T x) in Q_r^{k+2}  <=>  ||L^T x||_2^2 <= 2 s,  s >= 0
                 ||x||_2 <= radius_bound
        """
        n = len(c_vector)
        Q_sym = 0.5 * (Q_matrix + Q_matrix.T)
        eigvals, eigvecs = np.linalg.eigh(Q_sym)
        L = eigvecs @ np.diag(np.sqrt(np.maximum(eigvals, 1e-12)))

        x = cp.Variable(n)
        s = cp.Variable(nonneg=True)
        cons = [
            cp.SOC(s + 0.5, cp.hstack([s - 0.5, L.T @ x])),
            cp.norm2(x) <= radius_bound,
        ]
        prob = cp.Problem(cp.Minimize(s + c_vector @ x), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "objective_value": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.zeros(n),
        }


class PowerConeRecipes:
    """
    3-Dimensional & General Power Cone Formulations:
        K_alpha = { (x, y, z) in R^3 | x^alpha * y^(1 - alpha) >= |z|,  x >= 0, y >= 0 }
    Applications:
    - Fractional powers & p-norm minimization (p >= 1)
    - 3/2 Power-law transaction execution cost
    """
    @staticmethod
    def minimize_p_norm(A: np.ndarray, b: np.ndarray, p: float = 3.0) -> Dict[str, Any]:
        """
        Solves: min ||A x - b||_p via 3D power cone decomposition.
        """
        m, n = A.shape
        x = cp.Variable(n)
        res = A @ x - b
        t = cp.Variable(m, nonneg=True)
        v = cp.Variable(m, nonneg=True)

        cons = [
            v >= res,
            v >= -res,
            cp.PowCone3D(t, np.ones(m), v, 1.0 / p)
        ]

        prob = cp.Problem(cp.Minimize(cp.sum(t)), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "p_norm_value": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.zeros(n),
        }


class ExponentialConeRecipes:
    """
    Exponential Cone Mathematical Recipes:
        K_exp = cl { (x, y, z) in R^3 | y * exp(x / y) <= z,  y > 0 }
    Applications:
    - Maximum Shannon entropy: sum -p_i * log(p_i)
    - Relative entropy / Kullback-Leibler divergence
    - Softplus & log-sum-exp
    - Lambert-W function
    """
    @staticmethod
    def maximum_entropy(A: np.ndarray, b: np.ndarray) -> Dict[str, Any]:
        """
        Maximizes Shannon entropy subject to linear expectation constraints:
            max  sum -p_i log(p_i)
            s.t. A p == b,  sum(p) == 1,  p >= 0
        """
        n = A.shape[1]
        p = cp.Variable(n, nonneg=True)
        cons = [
            cp.sum(p) == 1.0,
            A @ p == b
        ]
        prob = cp.Problem(cp.Maximize(cp.sum(cp.entr(p))), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "shannon_entropy": float(prob.value) if prob.value is not None else 0.0,
            "probabilities": np.array(p.value).flatten() if p.value is not None else np.ones(n) / n,
        }

    @staticmethod
    def minimize_log_sum_exp(A: np.ndarray, b: np.ndarray) -> Dict[str, Any]:
        """
        Solves: min log sum exp(A x + b)
        """
        n = A.shape[1]
        x = cp.Variable(n)
        prob = cp.Problem(cp.Minimize(cp.log_sum_exp(A @ x + b)))
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "log_sum_exp": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.zeros(n),
        }

    @staticmethod
    def minimize_kl_divergence(
        q_prior: np.ndarray,
        A: Optional[np.ndarray] = None,
        b: Optional[np.ndarray] = None,
    ) -> Dict[str, Any]:
        """
        Minimizes relative entropy (KL divergence) D_KL(p || q) subject to linear moment constraints:
            min  sum p_i log(p_i / q_i)
            s.t. sum(p) == 1,  p >= 0,  A p == b
        """
        q_arr = np.asarray(q_prior, dtype=float).ravel()
        q_arr = np.maximum(q_arr, 1e-12)
        q_arr /= np.sum(q_arr)
        n = len(q_arr)

        p = cp.Variable(n, nonneg=True)
        cons = [cp.sum(p) == 1.0]
        if A is not None and b is not None:
            cons.append(A @ p == b)
        prob = cp.Problem(cp.Minimize(cp.sum(cp.kl_div(p, q_arr))), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "kl_divergence": float(prob.value) if prob.value is not None else 0.0,
            "probabilities": np.array(p.value).flatten() if p.value is not None else q_arr,
        }


class SemidefiniteConeRecipes:
    """
    Semidefinite Programming (SDP) & Linear Matrix Inequality (LMI) Recipes:
        S_+^n = { X in S^n | X >= 0 (positive semidefinite) }
    """
    @staticmethod
    def nearest_correlation_matrix(A_corrupt: np.ndarray) -> Dict[str, Any]:
        """
        Nearest Valid Correlation Matrix via SDP:
            min  ||X - A_corrupt||_F
            s.t. X >= 0,  diag(X) == 1
        """
        n = A_corrupt.shape[0]
        X = cp.Variable((n, n), symmetric=True)
        cons = [
            X >> 0,
            cp.diag(X) == 1.0
        ]
        prob = cp.Problem(cp.Minimize(cp.norm(X - A_corrupt, "fro")), cons)
        prob.solve(solver=cp.CLARABEL)

        min_eig = float(np.min(np.linalg.eigvalsh(X.value))) if X.value is not None else 0.0
        return {
            "status": normalize_status(prob.status),
            "frobenius_distance": float(prob.value) if prob.value is not None else 0.0,
            "correlation_matrix": np.array(X.value) if X.value is not None else np.eye(n),
            "min_eigenvalue": min_eig,
        }

    @staticmethod
    def log_determinant_sdp(A_matrices: List[np.ndarray], b_bounds: np.ndarray) -> Dict[str, Any]:
        """
        Max-Det / Log-Det Optimization over positive semidefinite cones:
            max  log det(X)
            s.t. tr(A_i X) <= b_i,  X >= 0
        """
        n = A_matrices[0].shape[0]
        X = cp.Variable((n, n), PSD=True)
        cons = [cp.trace(A_matrices[i] @ X) <= b_bounds[i] for i in range(len(A_matrices))]
        prob = cp.Problem(cp.Maximize(cp.log_det(X)), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "log_det": float(prob.value) if prob.value is not None else 0.0,
            "matrix_X": np.array(X.value) if X.value is not None else np.eye(n),
        }

    @staticmethod
    def matrix_fractional_minimization(
        c_vec: np.ndarray,
        trace_budget: float = 1.0,
    ) -> Dict[str, Any]:
        """
        Schur Complement LMI Matrix Fractional Minimization:
            min  c^T X^{-1} c
            s.t. tr(X) <= trace_budget,  X >= 0
        Equivalent LMI:
            min  t   s.t.  [[X, c], [c^T, t]] >= 0,  tr(X) <= trace_budget
        """
        c_arr = np.asarray(c_vec, dtype=float).ravel()
        n = len(c_arr)
        X = cp.Variable((n, n), PSD=True)
        t = cp.Variable(nonneg=True)

        lmi = cp.bmat([[X, c_arr.reshape(-1, 1)], [c_arr.reshape(1, -1), cp.reshape(t, (1, 1), order="C")]])
        prob = cp.Problem(cp.Minimize(t), [lmi >> 0, cp.trace(X) <= trace_budget])
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "optimal_value": float(prob.value) if prob.value is not None else 0.0,
            "matrix_X": np.array(X.value) if X.value is not None else np.eye(n),
        }


class GeometricAndHarmonicMeanRecipes:
    """
    Conic Geometric Mean, Harmonic Mean & Euclidean Ball Formulations:
        t <= (x_1 * ... * x_n)^(1/n)
        t <= (sum x_i^(-1))^(-1)
    """
    @staticmethod
    def maximize_geometric_mean(budget: float = 4.0, n: int = 4) -> Dict[str, Any]:
        x = cp.Variable(n, nonneg=True)
        prob = cp.Problem(cp.Maximize(cp.geo_mean(x)), [cp.sum(x) <= budget])
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "geometric_mean": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.ones(n),
        }

    @staticmethod
    def maximize_harmonic_mean(budget: float = 4.0, n: int = 4) -> Dict[str, Any]:
        """
        Maximizes harmonic mean n / sum(1 / x_i) via rotated second-order cones:
            max  t   s.t.  sum z_i <= n / t (or max 1 / sum inv_pos(x_i)), sum x_i <= budget
        """
        x = cp.Variable(n, pos=True)
        prob = cp.Problem(cp.Maximize(cp.harmonic_mean(x)), [cp.sum(x) <= budget])
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "harmonic_mean": float(prob.value) if prob.value is not None else 0.0,
            "x": np.array(x.value).flatten() if x.value is not None else np.ones(n),
        }

    @staticmethod
    def smallest_enclosing_ball(points: np.ndarray) -> Dict[str, Any]:
        """
        Smallest Enclosing Euclidean Ball via SOCP:
            min  r   s.t.  ||p_i - c||_2 <= r
        """
        pts = np.asarray(points, dtype=float)
        m, d = pts.shape
        c = cp.Variable(d)
        r = cp.Variable(nonneg=True)
        cons = [cp.norm2(pts[i] - c) <= r for i in range(m)]
        prob = cp.Problem(cp.Minimize(r), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "radius": float(prob.value) if prob.value is not None else 0.0,
            "center": np.array(c.value).flatten() if c.value is not None else np.zeros(d),
        }

    @staticmethod
    def chebyshev_center(A: np.ndarray, b: np.ndarray) -> Dict[str, Any]:
        """
        Computes exact Chebyshev center (largest inscribed Euclidean ball) in {x | A x <= b}:
            max  r
            s.t. a_i^T x_c + r * ||a_i||_2 <= b_i,  r >= 0
        """
        m, n = A.shape
        r = cp.Variable(nonneg=True)
        x_c = cp.Variable(n)

        a_norms = np.linalg.norm(A, axis=1)
        cons = [A[i] @ x_c + r * a_norms[i] <= b[i] for i in range(m)]
        prob = cp.Problem(cp.Maximize(r), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "radius": float(prob.value) if prob.value is not None else 0.0,
            "center": np.array(x_c.value).flatten() if x_c.value is not None else np.zeros(n),
        }
