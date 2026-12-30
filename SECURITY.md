# Security & Data Handling Policy

`conicfolio` is designed around **data minimization**, **stateless cloud execution**, and **independently verifiable computation** across both core pillars — **Krama** (Forecasting & Sequence AI) and **Parama** (Mathematical Optimization across 18 canonical industry verticals).

For the full architectural breakdown, see [docs/security.md](docs/security.md).

---

## 1. Execution Architecture: Stateless Cloud API

`conicfolio` operates exclusively as a **stateless HTTPS Cloud API** (`https://api.conicfolio.com`) and native **Streamable HTTP MCP server** (`https://api.conicfolio.com/mcp`). We do not distribute offline binaries, self-hosted solver containers, or on-premise solver appliances.

Every request flows through four deterministic stages:

1. **Gateway Validation:** TLS 1.3 transport enforcement, strict Pydantic v2 (`extra="forbid"`) schema and dimension validation, finiteness checks (`NaN` / `Inf` rejection), and scoped API key quota enforcement.
2. **Isolated Compute:** Payloads compile directly in volatile RAM and execute inside isolated worker processes powered by a pure-safe-Rust core (`#![deny(unsafe_code)]`).
3. **Independent Proof Gate:** Every output passes an independent verification gate (`Certify-Forecast` or `Certify-Parama` + `Heal-IIS`) sealed with a deterministic `SHA-256` audit digest.
4. **Immediate Memory Release:** Responses return over HTTPS while request matrices, time series, and intermediate buffers are released immediately from volatile memory (**0 B** retained).

---

## 2. Data Handling & Zero-Retention Policy

- **Zero Payload Persistence:** Analytics and optimization workers have no persistent database or disk cache attached for client data or computed outputs.
- **No Payload Logging:** Application logs never record request bodies, input arrays, time series, or computed outputs.
- **Sanitized Operational Metadata Only:** Gateway logs capture only UTC timestamp, HTTP method/route, response status code, execution latency, and a hashed API key identifier for rate limiting.
- **Strict BYOD:** Hosted endpoints never scrape or redistribute licensed third-party data.
- **No Training on Client Data:** Client payloads are never retained or used to train models.

---

## 3. Transport & Supply-Chain Security

- **HTTPS / TLS 1.3 Only:** Plaintext HTTP requests are rejected or redirected; forward-secret cipher suites protect all data in transit on both REST (`/v1/...`) and MCP (`/mcp`) endpoints.
- **Minimal Thin-Client SDK:** The public Python SDK (`conicfolio`) depends only on `numpy`, `requests`, and `pandas` to keep the downstream attack surface minimal.
- **Continuous Security Verification:**
  - Automated multi-version Python test matrix (`3.9`–`3.13`), `ruff` linting, and `mypy` static type checking.
  - **CodeQL SAST** static security analysis on every push and pull request.
  - **Atheris** fuzz testing harness (`fuzz/fuzz_client_payloads.py`) for payload validation resilience.
  - **SHA-pinned GitHub Actions** and **hash-verified CI dependencies** with least-privilege `GITHUB_TOKEN` permissions (`contents: read`).
  - **Cryptographic SLSA Level 3 Build Provenance** (`.intoto.jsonl`) attached to official GitHub Releases.
  - **Dependabot** automated dependency monitoring and continuous **OpenSSF Scorecard** auditing.

---

## 4. Supported Versions

Starting with **`2026.12.0`**, `conicfolio` uses **Calendar Versioning (`YYYY.MM.PATCH`)** across PyPI, the Cloud API, and the Official MCP Registry (`io.github.Anagatam/conicfolio`).

| Release Series | Supported | Notes |
| :--- | :--- | :--- |
| **`2026.12.x`** (current) | **Yes** | Active security fixes and feature releases |
| `6.x` (legacy transition) | Security fixes only | Upgrade via `pip install --upgrade conicfolio` |
| `< 6.0` (incl. `2.9.0`) | No | End of life — please upgrade |

---

## 5. Vulnerability Disclosure & Contact

If you identify a potential security vulnerability or have questions regarding data governance:

- **Security & Technical Support:** [support@conicfolio.com](mailto:support@conicfolio.com)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Response SLA:** Initial triage within 24 business hours; transparent remediation updates based on severity.
- **Coordinated Disclosure & Credit:** Please report security vulnerabilities privately via email rather than opening public GitHub issues. Once a fix is released, we credit reporters in our release notes / `CHANGELOG.md` (with their permission).
