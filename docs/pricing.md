# Pricing & Quotas

Start free with instant self-serve API keys — no credit card and no sales call required. Upgrade seamlessly as your variable counts, throughput, and governance needs grow.

---

## Production Tier Matrix

| Tier | USD / Month | INR / Month | Solves | Scale | Rate & Workers | Included Capabilities |
|---|---:|---:|---|---|---|---|
| **Free Sandbox** | `$0` (forever) | `₹0` | `25 / day (500/mo)` | `250 vars · 1k cons` | `10 RPM · 1 worker` | All 18 industry APIs & `/mcp` server; `folioquant` core (`exact_miqp`, `max_sharpe`, BYOD `analyze` up to `N=50`); `Certify-KKT` & tree-of-leaves proofs + `Heal-IIS` repair; 7-day audit logs |
| **Builder** | `$19` | `₹1,499` | `500 / day (10k/mo)` | `2.5k vars · 10k cons` | `60 RPM · 3 workers` | `folioquant` Frontier (`kelly`, `cdar`, `gelbrich_dro`, `conic_nco`, `almgren_chriss`); Exact MIQP/MISOCP (3/2-power impact & tax-lot wash-sale up to `N=400`); BYOD & client-side market connectors (`/v1/portfolio:analyze`) & HMAC-SHA256 webhooks; 30-day audit logs |
| **Pro** *(Most Popular)* | `$99` | `₹7,999` | `5k / day (100k/mo)` | `25k vars · 100k cons` | `300 RPM · 10 workers` | Institutional suite (`batch_rebalance` up to 1k accts, `multi_period` MPC, `capacity_curve`, `derivatives_hedge`, `implicit_grad`); Exact MIQP/MISOCP up to `N=2,000` & symbolic warm-start cache; DecisionOps shadow-replay, scenario compare & OMS blotter; 90-day immutable logs |
| **Scale** | `$399` | `₹32,999` | `25k / day (500k/mo)` | `100k vars · 500k cons` | `1k RPM · 25 workers` | 10,000-account `batch_rebalance_and_cross` & multi-pod `central_risk_book`; Binary Wire CSC & `application/octet-stream` ingestion; priority multi-engine dispatch, webhooks & DecisionOps; 365-day compliance logs (UCITS / SEBI-ready certificates) |
| **Academic (`.edu`)** | `$0` | `₹0` | `5k / day (100k/mo)` | `25k vars · 100k cons` | `120 RPM · 5 workers` | Full Pro-scale research access for verified `.edu` emails |
| **Enterprise** | Custom | Custom | Dedicated | Dedicated | Dedicated | Dedicated bare-metal ARM64/x86 or on-prem clusters & custom SLAs (`enterprise@conicfolio.com`) |

---

## Rate-Limit & Entitlement Responses

- Tier-gated endpoints or universe caps return structured **HTTP `402 Payment Required`** (`PLAN_UPGRADE_REQUIRED`) with `current_plan`, `required_plan`, and `upgrade_url`.
- Daily quota exhaustion returns **HTTP `429 Too Many Requests`** (`DAILY_QUOTA_EXHAUSTED`) with `Retry-After` and live headers:

```http
X-conicfolio-Plan: builder
X-RateLimit-Limit-Minute: 60
X-RateLimit-Limit-Day: 500
X-RateLimit-Remaining-Day: 482
```

Provision your free API key now at [conicfolio.com/#signup](https://conicfolio.com/#signup).
