# SDK Architecture & Trust Boundaries

The `conicfolio` repository contains the **thin-client Python SDK, CLI, optional local cookbook recipes, and documentation**. All core mathematical solvers execute remotely on the stateless HTTPS Cloud API (`https://api.conicfolio.com`).

## Component Layout

| Path | Responsibility |
|---|---|
| `conicfolio/client.py` | Typed HTTP client, retries/timeouts, response parsing, certificate verification checks, and 18 vertical resource namespaces |
| `conicfolio/cli.py` | Lightweight CLI (`doctor`, `cookbook`, `info`) |
| `conicfolio/data.py` | Optional BYOD market & database loader helpers |
| `conicfolio/cookbook/` | Optional local CVXPY / SciPy educational recipes |
| `fuzz/` | Atheris fuzzing harness validating client payload handling |
| `tests/` | Unit & contract test suite (`pytest`, >90% statement coverage) |

## Trust Boundaries & Security Controls

1. **Transport:** All API and MCP calls use HTTPS/TLS 1.3 via `requests` / `urllib3` / OpenSSL (`certifi` CA bundle verification enabled by default; no plaintext HTTP fallback).
2. **Input Validation:** Client-side parameter checks combined with server-side strict Pydantic validation (`extra="forbid"`) and finiteness guards (`NaN` / `Inf` rejection).
3. **Output Verification:** Responses checked for literal `verified=True` and finite certificate metrics before returning `OPTIMAL` results.
4. **Minimal Core Dependencies:** Runtime dependencies limited strictly to `numpy`, `requests`, and `pandas` (no GPL or bundled datasets).
5. **Supply Chain:** SHA-256 hash-pinned CI lockfiles, SHA-pinned GitHub Actions, Dependabot alerts, CodeQL SAST, SLSA Level 3 provenance, and PyPI Trusted Publishing (OIDC).

## External Runtime Dependencies

| Package | Purpose | License |
|---|---|---|
| `numpy` | Dense array serialization & finiteness checks | BSD-3-Clause |
| `requests` | HTTPS/TLS REST client | Apache-2.0 |
| `pandas` | Optional tabular helpers / DataFrame inputs | BSD-3-Clause |

## Reproducible Wheel Build Verification

Wheels are bit-for-bit reproducible with a fixed `SOURCE_DATE_EPOCH`:

```bash
SOURCE_DATE_EPOCH=1767091200 python3 -m build --no-isolation --wheel -o dist1
SOURCE_DATE_EPOCH=1767091200 python3 -m build --no-isolation --wheel -o dist2
shasum -a 256 dist1/*.whl dist2/*.whl
```

Verified for this revision of `conicfolio 2026.12.1` with Python 3.12.12,
`setuptools 84.2.1` and `wheel 0.48.0`. The README is part of the wheel
metadata, so edits to it change the checksum. Both builds produced
`2695d256671a50f60a22d2f8ab3a780adf16778e5134195210a27fd3fbdc7c0e`.

## Assurance Case Summary

- **Claim:** The `conicfolio` Python SDK safely mediates HTTPS communication between caller code and the stateless `conicfolio` Cloud API without retaining user data, bundling credentials, or executing unsafe native code.
- **Evidence:**
  - Zero runtime persistence or credential logging (`conicfolio/client.py`, `SECURITY.md`)
  - Automated CI: strict `ruff`, `mypy`, `pytest` (`93%` statement / `80%+` branch coverage), `CodeQL`, `Atheris` fuzzing, `OpenSSF Scorecard (8/10)`
  - Cryptographic release integrity: PyPI OIDC + PEP 740 provenance + SLSA Level 3 `.intoto.jsonl` attestations
