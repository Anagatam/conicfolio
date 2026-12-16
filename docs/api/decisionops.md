# DecisionOps & Signed Webhooks

`conicfolio` ships built-in **DecisionOps** endpoints for deterministic scenario comparison, replay auditing, and cryptographically signed async webhooks.

---

## Scenario Comparison (`POST /v1/decisionops/compare`)

Evaluate candidate policy parameters side-by-side against identical inputs and inspect exact objective deltas, constraint binding changes, and KKT certificates:

```bash
curl -s -X POST "https://api.conicfolio.com/v1/decisionops/compare" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -d '{
    "baseline": { "name": "conservative", "risk_aversion": 3.0 },
    "candidate": { "name": "balanced", "risk_aversion": 1.5 },
    "endpoint": "/v1/portfolio:optimize",
    "shared_payload": {
      "universe": ["ASSET_A", "ASSET_B", "ASSET_C"],
      "expected_returns": [0.10, 0.14, 0.08],
      "covariance_matrix": [[0.04, 0.01, 0.003], [0.01, 0.07, 0.009], [0.003, 0.009, 0.02]]
    }
  }'
```

---

## Deterministic Replay (`POST /v1/decisionops/replay`)

Re-execute a historical solve snapshot to audit compliance or verify policy updates against past market, grid, or disruption regimes:

```bash
curl -s -X POST "https://api.conicfolio.com/v1/decisionops/replay" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $CONICFOLIO_API_KEY" \
  -d '{
    "run_id": "run_01948a2b",
    "override_parameters": { "max_weight": 0.40 }
  }'
```

---

## Signed Webhooks (`X-conicfolio-Signature`)

Register webhook endpoints via `POST /v1/webhooks` or the **Webhooks** view in the Developer Dashboard. Every delivery is signed with HMAC-SHA256 using your workspace's one-time signing secret (`whsec_...`):

```python
import hashlib
import hmac

def verify_signature(raw_body: bytes, header_sig: str, secret: str) -> bool:
    expected = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    provided = header_sig.replace("sha256=", "").strip()
    return hmac.compare_digest(expected, provided)
```

Supported events:

- `solve.completed`
- `operation.completed`
- `infeasibility.repaired`
