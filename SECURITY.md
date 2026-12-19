# Security & Data Handling Architecture

`conicfolio` is architected around **data minimization**, **stateless cloud execution**, and **independently verifiable computation** across all three pillars — **Krama** (Forecasting), **Sankhya** (Econometrics & Statistics), and **Parama** (Mathematical Optimization).

---

## 1. Execution Architecture: Stateless Cloud API Only

`conicfolio` operates exclusively as a **stateless HTTPS Cloud API** (`https://api.conicfolio.com`). We do not ship offline binaries, self-hosted containers, or on-premise appliances.

Every request flows through four deterministic stages:

1. **Gateway Validation:** TLS 1.3 transport enforcement, strict schema & dimension validation, recursive finiteness (`NaN` / `Inf`) rejection, and scoped API key quota enforcement.
2. **Sparse Compilation & Isolation:** Payloads compile directly in volatile RAM and execute inside isolated OS worker processes backed by safe Rust (`#![deny(unsafe_code)]`, zero `unsafe` blocks).
3. **Independent Proof Gate:** Every answer passes an independent verifier (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama` / `Certify-KKT` + `Heal-IIS`) sealed with a deterministic SHA-256 digest.
4. **Immediate Volatile Memory Wipe:** Responses return over HTTPS while request matrices, series, and intermediate factor buffers are released immediately from RAM.

---

## 2. Data Handling & Zero-Retention Policy

- **Zero Payload Persistence:** Solver and analytics workers have no persistent database or disk cache attached for client matrices, time series, covariates, or outputs.
- **No Payload Logging:** Application logs never record request bodies, return matrices, covariates, or computed allocations/forecasts.
- **Sanitized Operational Metadata Only:** Gateway logs capture only UTC timestamp, HTTP method/route, response status code, execution latency, and hashed API key identifier for rate limiting.
- **Strict BYOD / BYO-Key:** Hosted endpoints never scrape or redistribute licensed market data. Clients supply their own numerical inputs per request.
- **No Model Training on Client Data:** Client payloads are never retained or used to train models.

---

## 3. Transport & Supply-Chain Security

- **HTTPS / TLS 1.3 Only:** Plaintext HTTP requests are rejected or redirected; forward-secret cipher suites protect all data in transit.
- **Minimal Thin-Client SDK:** The public Python SDK (`conicfolio`) depends only on `numpy`, `requests`, and `pandas` to minimize downstream supply-chain surface.
- **Continuous Security Verification:**
  - Automated multi-version Python test matrix (`3.9`–`3.13`), `ruff` linting, and `mypy` static type checking.
  - **CodeQL SAST** static security analysis on every push and pull request.
  - **Atheris** fuzz testing harness (`fuzz/fuzz_client_payloads.py`) for payload validation resilience.
  - **SHA-pinned GitHub Actions** with least-privilege `GITHUB_TOKEN` permissions (`contents: read`).
  - **Dependabot** automated dependency monitoring across Python packages, documentation dependencies, and GitHub Actions.
  - **OpenSSF Scorecard** continuous supply-chain posture auditing.

---

## 4. Supported Versions

| Version | Supported |
| :--- | :--- |
| `6.x` (current) | Yes |
| `< 6.0` | No — please upgrade via `pip install --upgrade conicfolio` |

---

## 5. Vulnerability Disclosure & Contact

If you identify a potential security vulnerability or have questions regarding data handling or compliance:

- **Security & Technical Support:** [support@conicfolio.com](mailto:support@conicfolio.com)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Response SLA:** Initial triage within 24 business hours; transparent remediation updates based on severity.
- Please report security vulnerabilities privately via email rather than opening public GitHub issues.
