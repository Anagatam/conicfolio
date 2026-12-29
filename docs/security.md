# Security & Zero-Retention Architecture

`conicfolio` is architected around **data minimization**, **stateless cloud execution**, and **independently verifiable computation** across both core products — **Krama** (Forecasting & Sequence AI) and **Parama** (Mathematical Optimization across 18 canonical industry verticals).

---

## 1. Execution Model: Stateless HTTPS Cloud API

`conicfolio` operates exclusively as a **stateless HTTPS Cloud API** (`https://api.conicfolio.com`) and native **Streamable HTTP MCP server** (`https://api.conicfolio.com/mcp`). We do not distribute offline solver binaries, self-hosted containers, or on-premise solver appliances.

Every request flows through four deterministic stages:

1. **Gateway Validation:** TLS 1.3 transport enforcement, strict Pydantic v2 (`extra="forbid"`) schema and dimension validation, finiteness checks (`NaN` / `Inf` rejection), and scoped API key quota enforcement.
2. **Isolated Compute:** Payloads compile directly in volatile RAM and execute inside isolated worker processes powered by a pure-safe-Rust core (`#![deny(unsafe_code)]`).
3. **Independent Proof Gate:** Every output passes an independent verification gate (`Certify-Forecast` or `Certify-Parama` + `Heal-IIS`) sealed with a deterministic `SHA-256` audit digest.
4. **Immediate Memory Release:** Responses return over HTTPS while request matrices, time series, and intermediate buffers are released immediately from volatile memory (**0 B** retained).

---

## 2. Data Handling & Zero-Retention Policy

- **Zero Payload Persistence:** Analytics and optimization workers have no persistent database or disk cache attached for client payloads or computed outputs.
- **No Payload Logging:** Application logs never record request bodies, covariance/return matrices, time series, or computed allocations/schedules.
- **Sanitized Operational Metadata Only:** Gateway logs capture only UTC timestamp, HTTP method/route, response status code, execution latency, and a hashed API key identifier for rate-limit enforcement.
- **Strict BYOD:** Hosted endpoints never scrape or redistribute licensed third-party data.
- **No Training on Client Data:** Client payloads are never retained or used to train models.
- **Structured Error Handling:** Solver exceptions return structured error categories (and `Heal-IIS` conflict certificates when infeasible) without echoing raw client matrices or internal stack traces.

---

## 3. Transport & Latency Transparency

- **TLS 1.3 / HTTPS Only:** Plaintext HTTP requests are rejected or redirected; forward-secret cipher suites protect both REST (`/v1/...`) and MCP (`/mcp`) traffic.
- **Explicit Latency Boundaries:** Published benchmarks separate **warm kernel execution** (`time.perf_counter()`, e.g., `0.126 ms` Factor QP, `0.80 ms` IEEE 14-Bus AC-OPF) from **authenticated end-to-end API round-trip latency** (which includes TLS, auth, validation, metering, and independent KKT verification — e.g., `3.40 ms` p50 via CFPB v2 retained workspaces on Apple M4).

---

## 4. Supply-Chain Security & Continuous Verification

- **Minimal Thin-Client SDK:** The public Apache-2.0 Python package (`conicfolio`) depends only on `numpy`, `requests`, and `pandas`.
- **Zero Backend Source in Public Repo:** This repository contains strictly the thin-client SDK, CLI, optional local cookbook recipes, examples, and documentation.
- **Automated Security Controls:**
  - Multi-version Python CI matrix (`3.9`–`3.13`), `ruff` linting, and `mypy` static type checking.
  - **CodeQL SAST** scanning on every push and pull request.
  - **Atheris** fuzz testing harness (`fuzz/fuzz_client_payloads.py`) for payload validation resilience.
  - **SHA-pinned GitHub Actions** and **hash-verified CI dependencies** with least-privilege `GITHUB_TOKEN` permissions (`contents: read`).
  - **Cryptographic SLSA Level 3 Build Provenance** (`.intoto.jsonl`) attached to official GitHub Releases.
  - **Dependabot** monitoring and continuous **OpenSSF Scorecard** auditing.

---

## 5. Supported Versions & Disclosure

Starting with **`2026.12.0`**, `conicfolio` uses **Calendar Versioning (`YYYY.MM.PATCH`)**.

- **`2026.12.x`** (current): Fully supported with active security fixes.
- **`6.x`** (legacy transition): Security fixes only — please upgrade via `pip install --upgrade conicfolio`.
- **`< 6.0` (incl. `2.9.0`)**: End of life.

Report security vulnerabilities privately via email rather than public GitHub issues:

- **Security & Technical Support:** [support@conicfolio.com](mailto:support@conicfolio.com)
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Initial Triage SLA:** Within 24 business hours.
