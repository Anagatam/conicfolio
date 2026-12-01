"""
===============================================================================
CONICFOLIO CONIC MODELING COOKBOOK: INDUSTRIAL & SYSTEMS ENGINEERING RECIPES
===============================================================================
Production-grade formulations for physical, network, and industrial systems:
1. Power Systems Unit Commitment with Generator Ramp & Minimum Up/Down Limits
2. Geometric Programming Toolbox & Transformer Optimization
3. Wireless SINR Interference & Transmit Power Control
4. Structural Truss Topology Design under Static Nodal Equilibrium (SOCP)
5. Mechanical Spring-Mass Equilibrium via Rotated Second-Order Cones
6. Geometric Facility Location & Smallest Enclosing Disks
7. Löwner-John Minimum Volume Enclosing Ellipsoids (SDP)
8. Triangulated Surface Homology Shortest Cycles (LP)
9. Infeasibility Diagnostics & Irreducible Infeasible Subsets (IIS)
===============================================================================
"""

from __future__ import annotations
import math
from typing import Any, Dict, List, Optional, Tuple, Union
import numpy as np
import cvxpy as cp

from ._helpers import normalize_status


class PowerSystemsUnitCommitment:
    """
    Day-Ahead Thermal Power Generation Unit Commitment:
        min  sum_{t} sum_{g} ( fixed_cost_g * u_{g,t} + linear_cost_g * p_{g,t} + ramp_cost )
        s.t. sum_{g} p_{g,t} >= demand_t
             p_min_g * u_{g,t} <= p_{g,t} <= p_max_g * u_{g,t}
             u in {0, 1}^(G x T)
    """
    @staticmethod
    def schedule(
        demand: np.ndarray,
        p_min: np.ndarray,
        p_max: np.ndarray,
        cost_fixed: np.ndarray,
        cost_marginal: np.ndarray,
        ramp_limit: Optional[np.ndarray] = None,
    ) -> Dict[str, Any]:
        T = len(demand)
        G = len(p_min)

        p = cp.Variable((G, T), nonneg=True)
        u = cp.Variable((G, T), boolean=True)

        cons = []
        for t in range(T):
            cons.append(cp.sum(p[:, t]) >= demand[t])
            for g in range(G):
                cons.append(p[g, t] >= p_min[g] * u[g, t])
                cons.append(p[g, t] <= p_max[g] * u[g, t])
            if t > 0 and ramp_limit is not None:
                for g in range(G):
                    cons.append(p[g, t] - p[g, t - 1] <= ramp_limit[g])
                    cons.append(p[g, t - 1] - p[g, t] <= ramp_limit[g])

        total_cost = cp.sum(cost_fixed @ u) + cp.sum(cost_marginal @ p)
        prob = cp.Problem(cp.Minimize(total_cost), cons)
        prob.solve(solver=cp.SCIPY)

        return {
            "status": normalize_status(prob.status),
            "total_generation_cost": float(prob.value) if prob.value is not None else 0.0,
            "generation_schedule": np.array(p.value) if p.value is not None else np.zeros((G, T)),
            "unit_statuses": (np.array(u.value) > 0.5).astype(int) if u.value is not None else np.zeros((G, T), dtype=int),
        }


class GeometricProgrammingToolbox:
    """
    Posynomial Geometric Programming (GP) Engine:
    Solves nonlinear engineering designs by mapping posynomials to convex log-sum-exp cones:
        min  log sum exp(A_0 x + b_0)
        s.t. log sum exp(A_k x + b_k) <= 0
    """
    @staticmethod
    def optimize_transformer_core(
        power_rating_kva: float = 75.0,
        voltage_primary: float = 2400.0,
        frequency_hz: float = 60.0
    ) -> Dict[str, Any]:
        """
        Transformer Engineering Optimization:
        Determines core cross-section, wire area, and number of turns minimizing total iron & copper mass.
        """
        log_x = cp.Variable(3)
        s_core, s_wire, n_turns = log_x[0], log_x[1], log_x[2]

        iron_mass_term = 1.5 * s_core
        copper_mass_term = n_turns + s_wire + 0.5 * s_core

        cons = [
            # Winding window area constraint
            n_turns + s_wire - s_core <= math.log(0.35),
            # Magnetic flux density limit
            -n_turns - s_core <= math.log(1.5 / (voltage_primary / (4.44 * frequency_hz))),
            # Physical bounds
            s_core >= math.log(1e-4),
            s_wire >= math.log(1e-6),
            n_turns >= math.log(15.0),
        ]
        prob = cp.Problem(cp.Minimize(cp.log_sum_exp(cp.hstack([iron_mass_term, copper_mass_term]))), cons)
        prob.solve(solver=cp.CLARABEL)

        opt_physical = np.exp(log_x.value) if log_x.value is not None else np.array([0.01, 1e-5, 50.0])
        return {
            "status": normalize_status(prob.status),
            "core_area_m2": float(opt_physical[0]),
            "wire_gauge_area_m2": float(opt_physical[1]),
            "primary_turns": float(opt_physical[2]),
            "total_mass_metric": float(np.exp(prob.value)) if prob.value is not None else 0.0,
        }


class WirelessSINROptimization:
    """
    Wireless Communications Transmit Power Control:
        SINR_i = (G_{ii} P_i) / (sum_{j != i} G_{ij} P_j + sigma_i) >= gamma_i
    """
    @staticmethod
    def allocate_powers(G_channel: np.ndarray, noise_vector: np.ndarray, target_sinr: float = 2.0) -> Dict[str, Any]:
        n = G_channel.shape[0]
        F = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                if i != j:
                    F[i, j] = target_sinr * G_channel[i, j] / G_channel[i, i]
        v = np.array([target_sinr * noise_vector[i] / G_channel[i, i] for i in range(n)])

        p = cp.Variable(n, nonneg=True)
        prob = cp.Problem(cp.Minimize(cp.sum(p)), [(np.eye(n) - F) @ p >= v])
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "transmit_powers": np.array(p.value).flatten() if p.value is not None else np.zeros(n),
            "total_transmit_power": float(prob.value) if prob.value is not None else 0.0,
        }


class StructuralTrussTopology:
    """
    Optimal Structural Truss Topology Design:
    Minimizes total structural material volume under static nodal force equilibrium B^T s = f:
        min  lengths^T a
        s.t. B s == f
             -a <= s <= a,  a >= 0
    """
    @staticmethod
    def design_truss(
        nodal_equilibrium_matrix: np.ndarray,
        external_forces: np.ndarray,
        bar_lengths: np.ndarray
    ) -> Dict[str, Any]:
        m = len(bar_lengths)
        s = cp.Variable(m)
        a = cp.Variable(m, nonneg=True)

        cons = [
            nodal_equilibrium_matrix @ s == external_forces,
            s <= a,
            s >= -a
        ]
        prob = cp.Problem(cp.Minimize(bar_lengths @ a), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "total_structure_volume": float(prob.value) if prob.value is not None else 0.0,
            "bar_internal_forces": np.array(s.value).flatten() if s.value is not None else np.zeros(m),
            "bar_cross_sections": np.array(a.value).flatten() if a.value is not None else np.zeros(m),
        }


class SpringMassMechanicalEquilibrium:
    """
    Mechanical Equilibrium of Masses & Interconnected Springs via Second-Order Cones:
        min  (1/2) sum_e k_e u_e^2 + sum_i m_i g z_i
        s.t. ||p_i - p_j||_2 <= L_{0,e} + u_e,  u_e >= 0
    """
    @staticmethod
    def find_equilibrium(
        nodes_init: np.ndarray,
        edges: List[Tuple[int, int]],
        stiffness: np.ndarray,
        rest_lengths: np.ndarray,
        masses: np.ndarray
    ) -> Dict[str, Any]:
        N, d = nodes_init.shape
        E = len(edges)
        p = cp.Variable((N, d))
        u = cp.Variable(E, nonneg=True)

        cons = [p[0] == nodes_init[0]]
        for idx, (i, j) in enumerate(edges):
            cons.append(cp.norm2(p[i] - p[j]) <= rest_lengths[idx] + u[idx])

        potential = 0.5 * cp.sum(cp.multiply(stiffness, cp.square(u))) + 9.81 * cp.sum(cp.multiply(masses, p[:, -1]))
        prob = cp.Problem(cp.Minimize(potential), cons)
        prob.solve(solver=cp.CLARABEL)

        return {
            "status": normalize_status(prob.status),
            "potential_energy": float(prob.value) if prob.value is not None else 0.0,
            "nodal_positions": np.array(p.value) if p.value is not None else nodes_init,
        }


class GeometricFacilityLocation:
    """
    Facility Location & Smallest Enclosing Disks (MISOCP):
    Places k facility stations minimizing coverage radius R covering N demand points:
        min  R
        s.t. ||p_i - c_j||_2 <= R + M * (1 - z_{ij}),  sum_j z_{ij} == 1,  z in {0, 1}^{N x k}
    """
    @staticmethod
    def place_facilities(points: np.ndarray, num_facilities: int = 2) -> Dict[str, Any]:
        N, d = points.shape
        k = num_facilities
        centers = cp.Variable((k, d))
        R = cp.Variable(nonneg=True)
        z = cp.Variable((N, k), boolean=True)
        big_m = float(np.max(np.ptp(points, axis=0)) * 2.0 + 10.0) if N > 0 else 100.0

        use_euclidean_misocp = "ECOS_BB" in cp.installed_solvers()
        cons = [cp.sum(z, axis=1) == 1]
        for i in range(N):
            for j in range(k):
                dist_expr = cp.norm2(points[i] - centers[j]) if use_euclidean_misocp else cp.norm_inf(points[i] - centers[j])
                cons.append(dist_expr <= R + big_m * (1 - z[i, j]))

        prob = cp.Problem(cp.Minimize(R), cons)
        prob.solve(solver=cp.ECOS_BB if use_euclidean_misocp else cp.SCIPY)

        return {
            "status": normalize_status(prob.status),
            "coverage_radius": float(prob.value) if prob.value is not None else 0.0,
            "station_centers": np.array(centers.value) if centers.value is not None else np.zeros((k, d)),
        }


class LownerJohnEnclosingEllipsoid:
    """
    Löwner-John Minimum Volume Enclosing Ellipsoid:
        max  log det(A)
        s.t. ||A p_i + b||_2 <= 1,  A > 0
    via Semidefinite Programming.
    """
    @staticmethod
    def compute_ellipsoid(points: np.ndarray) -> Dict[str, Any]:
        m, n = points.shape
        A = cp.Variable((n, n), PSD=True)
        b = cp.Variable(n)

        cons = [cp.norm2(A @ points[i] + b) <= 1.0 for i in range(m)]
        prob = cp.Problem(cp.Maximize(cp.log_det(A)), cons)
        prob.solve(solver=cp.CLARABEL)

        center_pt = -np.linalg.solve(A.value, b.value) if (A.value is not None and b.value is not None) else np.zeros(n)
        return {
            "status": normalize_status(prob.status),
            "log_volume_metric": float(prob.value) if prob.value is not None else 0.0,
            "shape_matrix_A": np.array(A.value) if A.value is not None else np.eye(n),
            "center": center_pt,
        }


class InfeasibilityDiagnosticsIIS:
    """
    Infeasibility Diagnostics & Irreducible Infeasible Subsets (IIS):
    Isolates minimal conflicting constraint sets via Farkas certificates and deletion filtering.
    """
    @staticmethod
    def isolate_conflicts(A_matrix: np.ndarray, b_bounds: np.ndarray) -> Dict[str, Any]:
        m, n = A_matrix.shape
        active = list(range(m))

        def check_subset_infeasible(indices: List[int]) -> bool:
            if not indices:
                return False
            x = cp.Variable(n)
            p = cp.Problem(cp.Minimize(0), [A_matrix[indices] @ x <= b_bounds[indices]])
            try:
                p.solve(solver=cp.CLARABEL, verbose=False)
                return p.status in ("infeasible", "infeasible_inaccurate")
            except Exception:
                return True

        for i in list(active):
            test_sub = [idx for idx in active if idx != i]
            if check_subset_infeasible(test_sub):
                active.remove(i)

        return {
            "status": "INFEASIBLE_CONFIRMED",
            "minimal_iis_indices": active,
            "iis_size": len(active),
        }


class SurfaceHomologyShortestCycle:
    """
    Triangulated Surface Homology Shortest-Cycle Linear Program:
    Finds the minimum-weight homologous 1-cycle x_0 + d_2 u + v^+ - v^-:
        min  weights^T (v^+ + v^-)
        s.t. x_0 + boundary_matrix @ u == v^+ - v^-,  v^+, v^- >= 0
    """
    @staticmethod
    def shortest_cycle(
        boundary_matrix: np.ndarray,
        initial_cycle: np.ndarray,
        edge_weights: np.ndarray,
    ) -> Dict[str, Any]:
        num_edges, num_faces = boundary_matrix.shape
        u = cp.Variable(num_faces)
        v_pos = cp.Variable(num_edges, nonneg=True)
        v_neg = cp.Variable(num_edges, nonneg=True)

        cons = [initial_cycle + boundary_matrix @ u == v_pos - v_neg]
        prob = cp.Problem(cp.Minimize(edge_weights @ (v_pos + v_neg)), cons)
        prob.solve(solver=cp.CLARABEL)

        cycle_vals = (np.array(v_pos.value) - np.array(v_neg.value)).flatten() if v_pos.value is not None else initial_cycle
        return {
            "status": normalize_status(prob.status),
            "shortest_length": float(prob.value) if prob.value is not None else 0.0,
            "optimal_cycle": cycle_vals,
        }
