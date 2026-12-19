# Security & Data Handling Architecture

`conicfolio` is designed around **data minimization**, **stateless cloud execution**, and **independently verifiable computation** across all three pillars — **Krama** (Forecasting), **Sankhya** (Econometrics & Statistics), and **Parama** (Mathematical Optimization across 18 industries).

---

## 1. Execution Architecture: Stateless Cloud API

`conicfolio` operates exclusively as a **stateless HTTPS Cloud API** (`https://api.conicfolio.com`). We do not distribute offline binaries, self-hosted containers, or on-premise appliances.

Every request flows through four deterministic stages:

1. **Gateway Validation:** TLS 1.3 transport enforcement, strict schema and dimension validation, finiteness checks (`NaN` / `Inf` rejection), and scoped API key quota enforcement.
2. **Isolated Compute:** Payloads compile directly in volatile RAM and execute inside isolated OS worker processes.
3. **Independent Proof Gate:** Every output passes an independent verification gate (`Certify-Forecast`, `Certify-Stat`, or `Certify-Parama` + `Heal-IIS`) sealed with a deterministic SHA-256 audit digest.
4. **Immediate Memory Release:** Responses return over HTTPS while request matrices, time series, and intermediate buffers are released immediately from volatile memory.

---

## 2. Data Handling & Zero-Retention Policy

- **Zero Payload Persistence:** Analytics and optimization workers have no persistent database or disk cache attached for client data or outputs.
- **No Payload Logging:** Application logs never record request bodies, input arrays, or computed outputs.
- **Sanitized Operational Metadata Only:** Gateway logs capture only UTC timestamp, HTTP method/route, response status code, execution latency, and a hashed API key identifier for rate limiting.
- **Strict BYOD:** Hosted endpoints never scrape or redistribute licensed third-party data.
- **No Training on Client Data:** Client payloads are never retained or used to train models.

---

## 3. Transport & Supply-Chain Security

- **HTTPS / TLS 1.3 Only:** Plaintext HTTP requests are rejected or redirected; forward-secret cipher suites protect all data in transit.
- **Minimal Thin-Client SDK:** The public Python SDK (`conicfolio`) depends only on `numpy`, `requests`, and `pandas` to keep the downstream attack surface small.
- **Continuous Security Verification:**
  - Automated multi-version Python test matrix (`3.9`–`3.13`), `ruff` linting, and `mypy` static type checking.
  - **CodeQL SAST** static security analysis on every push and pull request.
  - **Atheris** fuzz testing harness (`fuzz/fuzz_client_payloads.py`) for payload validation resilience.
  - **SHA-pinned GitHub Actions** and **hash-verified CI dependencies** with least-privilege `GITHUB_TOKEN` permissions (`contents: read`).
  - **Cryptographic SLSA Build Provenance** attached to official GitHub Releases.
  - **Dependabot** automated dependency monitoring and continuous **OpenSSF Scorecard** auditing.

---

## 4. Supported Versions

| Version | Supported |
| :--- | :--- |
| `6.x` (current) | Yes |
| `< 6.0` | No — please upgrade via `pip install --upgrade conicfolio` |

---

## 5. Vulnerability Disclosure & Contact

If you identify a potential security vulnerability or have questions regarding data governance:

- **Security & Technical Support:** [support@conicfolio.com](mailto:support@conicfolio.com)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Response SLA:** Initial triage within 24 business hours; transparent remediation updates based on severity.
- Please report security vulnerabilities privately via email rather than opening public GitHub issues.
