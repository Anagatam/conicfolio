# Certify-KKT Optimality Proofs

Every continuous optimization solve on `conicfolio` undergoes an **independent, un-presolved Karush-Kuhn-Tucker (KKT) verification** against your original raw problem matrices $(P, q, A, b)$ before returning.

---

## Why Independent Certification Matters

Numerical preconditioning and presolve transformations can occasionally mask constraint violations in the original coordinate system. `conicfolio` computes raw residuals directly on your unscaled inputs `(P, q, A, b)`:

```text
1. Primal Feasibility Residual:
   r_p = || A x* + s* - b ||_inf / (1 + max(||A x*||_inf, ||s*||_inf, ||b||_inf))

2. Dual Feasibility Residual:
   r_d = || P x* + q + A^T y* ||_inf / (1 + max(||P x*||_inf, ||q||_inf, ||A^T y*||_inf))

3. Relative Duality Gap:
   g   = | p* - d* | / (1 + max(|p*|, |d*|))
```

When `r_p <= 1e-9`, `r_d <= 1e-9`, and `g <= 1e-8`, `conicfolio` seals the primal vector, objective value, and residuals into a deterministic **SHA-256 receipt**.

---

## Sample `kkt_certificate` Payload

```json
{
  "kkt_certificate": {
    "verified": true,
    "primal_residual": 4.3e-11,
    "dual_residual": 2.9e-11,
    "duality_gap": 1.8e-11,
    "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  }
}
```

Store `sha256` alongside trade orders, grid dispatch schedules, or audit logs to provide cryptographic proof that every automated decision satisfied mathematical optimality at execution time.
