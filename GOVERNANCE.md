# Project Governance

`conicfolio` (public Python SDK, CLI, cookbook, and documentation) is stewarded by **Anagatam Technologies Private Limited** (Gujarat, India).

## Roles & Responsibilities

| Role | Responsibility |
|---|---|
| **Maintainer / Lead (`@Anagatam`)** | Roadmap curation, pull request review, security triage (`support@conicfolio.com`), CI/CD enforcement, release signing, and PyPI publication |
| **Contributors** | Bug reports, documentation improvements, SDK enhancements, tests, and cookbook recipes submitted via GitHub Issues and Pull Requests |

## Decision-Making

- Changes are proposed via GitHub Pull Requests against `main`.
- Every PR must pass automated CI checks (`ruff` strict lint, `mypy` static type check, `pytest` across Python 3.11–3.13, `build`/`twine`, `mkdocs --strict`, and `CodeQL`).
- Breaking wire-contract changes follow Calendar Versioning (`YYYY.MM.PATCH`) and are documented in `CHANGELOG.md`.

## Access Continuity

- Repository administration, domain DNS (`conicfolio.com`), PyPI Trusted Publishing (OIDC), and security contacts (`support@conicfolio.com` / `contact@conicfolio.com`) are held under corporate accounts controlled by **Anagatam Technologies Private Limited** with documented recovery procedures.

## Developer Certificate of Origin (DCO)

Contributors certify that they have the right to submit their contribution under the repository's Apache-2.0 license by opening a Pull Request or signing commits with `-s` (`Signed-off-by:`).
