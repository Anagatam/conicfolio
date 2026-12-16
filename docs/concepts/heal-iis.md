# Heal-IIS Automated Infeasibility Repair

Real-world operations frequently produce contradictory constraints: a generator goes offline during peak load, a sudden trauma case breaches operating-room hours, or portfolio sector caps sum to less than 100%.

Instead of halting your pipeline with an opaque `INFEASIBLE` status, **`Heal-IIS`** diagnoses the exact conflict and computes the minimal relaxation needed to recover feasibility.

---

## How Heal-IIS Works

1. **Conflict Isolation (IIS):** Identifies the smallest Irreducible Infeasible Subsystem — the exact subset of 2 to `k` constraints that cannot hold simultaneously.
2. **Minimum-L1 Slack Relaxation:** Solves the convex feasibility restoration problem:

```text
minimize    ||δ||_1
subject to  A x <= b + δ,   δ >= 0
```

3. **Structured Repair Plan:** Returns the exact constraint indices, human-readable slack deltas, and a repaired feasible decision vector.

---

## Invoking Heal-IIS

=== "cURL"

    ```bash
    curl -s -X POST "https://api.conicfolio.com/v1/models/mdl_9f2a1c/diagnose" \
      -H "X-API-Key: $CONICFOLIO_API_KEY"
    ```

=== "Response JSON"

    ```json
    {
      "status": "INFEASIBLE_DIAGNOSED",
      "iis_constraints": [2, 5],
      "minimal_relaxation": [
        { "constraint_index": 2, "required_slack": 0.05, "reason": "Sector cap sum below 1.00" }
      ],
      "repaired_objective": -0.0612,
      "kkt_certificate": {
        "verified": true,
        "primal_residual": 1.2e-10,
        "sha256": "7d1a4c92b0e184f3..."
      }
    }
    ```
