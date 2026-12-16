# 1-Line CVXPY & PuLP Cloud Drop-In

Keep your existing modeling code and offload computation, KKT certification, and `Heal-IIS` diagnostics to `conicfolio` in one line.

---

## CVXPY Drop-In (`conicfolio.CVXPY_SOLVER`)

Install with the `cvxpy` extra:

```bash
pip install "conicfolio[cvxpy]"
```

Pass `solver=conicfolio.CVXPY_SOLVER` directly to `Problem.solve(...)`. The adapter extracts canonical sparse CSC matrices $(P, q, A, b)$ and cone dimensions cleanly and dispatches them over the zero-JSON binary wire protocol (`POST /v1/models:solveBinary`):

```python
import cvxpy as cp
import numpy as np
import conicfolio

n = 50
rng = np.random.default_rng(42)
factor = rng.normal(0, 0.08, size=(n, 8))
sigma = factor @ factor.T + np.diag(rng.uniform(0.01, 0.04, size=n))
mu = rng.uniform(0.05, 0.16, size=n)

w = cp.Variable(n)
prob = cp.Problem(
    cp.Minimize(0.5 * cp.quad_form(w, sigma) - 0.25 * (mu @ w)),
    [cp.sum(w) == 1.0, w >= 0.0, w <= 0.15],
)

prob.solve(solver=conicfolio.CVXPY_SOLVER)
print("Status:", prob.status, "Optimal value:", round(float(prob.value), 6))
```

### Passing Custom Client Options

```python
prob.solve(
    solver=conicfolio.CVXPY_SOLVER,
    api_key="cf_live_your_key",
    base_url="https://api.conicfolio.com",
    idempotency_key="rebalance-2026-12-13",
)
```

---

## PuLP Cloud Dispatch

Install with the `pulp` extra (`pip install "conicfolio[pulp]"`), export linear coefficients directly to `ConicfolioClient.solve_binary_csc`, and load optimal primal variables back onto your PuLP variables:

```python
import numpy as np
from scipy import sparse
from conicfolio import ConicfolioClient

client = ConicfolioClient()
res = client.solve_binary_csc(
    c=np.array([-3.0, -5.0]),
    A=sparse.csc_matrix([[1.0, 0.0], [0.0, 2.0], [3.0, 2.0]]),
    b=np.array([4.0, 12.0, 18.0]),
    cones=[{"kind": "nonneg", "dimension": 3}],
    lower_bounds=np.array([0.0, 0.0]),
)
print("Status:", res.status, "x*:", res.solution)
```
