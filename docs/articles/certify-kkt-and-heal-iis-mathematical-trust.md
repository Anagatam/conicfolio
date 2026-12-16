# Why Every Optimization API Needs Independent `Certify-KKT` Proofs and `Heal-IIS` Repair

Most numerical solvers simply return a status string—`"OPTIMAL"` or `"INFEASIBLE"`—and expect downstream production systems to trust them blindly. Across finance, power grids, vehicle routing, and automated manufacturing, blind trust fails in two costly ways:

1. **Scaled "Optimal" Drift:** Pre-conditioning inside a solver can make an objective look converged on scaled matrices while primal feasibility, dual feasibility, or complementarity still violate real-world tolerances by `1e-3` or `1e-2` when mapped back to original units.
2. **Opaque Infeasibility Failures:** When constraints conflict (tight delivery windows plus vehicle capacity, or contradictory bounds), getting back a bare `"INFEASIBLE"` message forces engineers to binary-search through hundreds of rules manually.

Every request sent to **`conicfolio`** runs through built-in mathematical verification and repair guardrails so neither silent drift nor opaque failures reach your application.

---

## 1. Independent Unscaled `Certify-KKT` Verification

After the numerical engine terminates, `conicfolio` evaluates Karush-Kuhn-Tucker (KKT) optimality conditions **strictly against your original, unscaled matrices** $(P, q, A, l, u)$:

- **Primal Feasibility Residual:** Checks that equality, linear inequality, box bounds, and cone constraints (`LP`, `QP`, `SOCP`, `Exponential`, `3/2 Power`, `SDP`) hold in real problem units (`<= 1e-8` typical target).
- **Dual Feasibility & Stationarity Residual:** Verifies Lagrange multiplier non-negativity, dual cone membership, and gradient balance.
- **Complementarity & Relative Duality Gap:** Measures $|\text{primal} - \text{dual}| / \max(1, |\text{primal}|)$ cleanly on original units.
- **Cryptographic Receipt (`sha256`):** Seals the verification record into a deterministic `SHA-256` receipt returned directly inside every JSON response for compliance and auditability.

For **Exact Cardinality Mixed-Integer (MIQP/MISOCP)** problems, `conicfolio` goes a step further and returns an **independently verifiable dual partition certificate** verifying complete tree coverage ($\sum 2^{-\text{depth}} = 1.0$) and proven optimality gap (`0.0000%` on converged solves).

---

## 2. Automated Conflict Diagnosis with `Heal-IIS`

When a set of caller constraints has no feasible solution, `conicfolio` computes an **Irreducible Inconsistent Subsystem (`Heal-IIS`)**:

- Isolates the **minimal conflicting subset** of constraints rather than dumping every constraint in the model.
- Computes minimal bound/capacity relaxations needed to restore feasibility (for example, which minimum truck load, shelf-life horizon, or upper concentration bound conflicts with an equality target).
- Surfaces structured conflict IDs directly over REST JSON, Python SDK exceptions (`ConicfolioInfeasibleError.heal_iis`), and `/mcp` AI agent tool responses.

---

## Production Takeaway

Deterministic optimization is only trustworthy when verification lives outside the solver loop. With `Certify-KKT` and `Heal-IIS` built into every `conicfolio` vertical—from energy grids to `folioquant`—teams deploy constrained optimization without silent numerical surprises.
