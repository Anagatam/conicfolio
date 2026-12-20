---
description: "Straight, verified answers to the most common engineering, security, compliance, and pricing questions about conicfolio's Krama, Sankhya, and Parama cloud APIs."
---

# Enterprise & Technical FAQ

Straight, verifiable answers for engineering leaders, quants, operations teams, and security reviewers evaluating **`conicfolio`**.

---

## General & Capabilities

### What does `conicfolio` actually do?
`conicfolio` is a stateless HTTPS Cloud API built by **Anagatam Technologies** around **three core products** behind one API key and lightweight Python SDK (`pip install conicfolio`):
- **Krama (Product · 10 engines):** Calibrated 9-decile time-series & exogenous tabular forecasting, hierarchical reconciliation, and drift monitoring.
- **Sankhya (Product · 16 domains):** Robust econometrics & statistical inference (`HC0`–`HC3`, clustered/HAC SEs, quantile regression, volatility clustering, `VAR`, causal inference, survival analysis).
- **Parama (Product · 18 industries):** Deterministic mathematical optimization across conic LP/QP/SOCP/SDP, exact MIQP/MISOCP, SDDP, routing, and scheduling.

Together, these three core products power **18+ vertical Industry Solutions**—including **`FolioQuant`** (Institutional Buy-Side Finance for AMCs, ETFs, Hedge Funds, PE, VC, and Family Offices), **`GridPulse`** (Energy), **`FlowNet`/`SwiftRoute`** (Supply Chain & Fleet), **`SurgFlow`/`ShiftPulse`** (Healthcare), and **`PriceCurve`/`MediaCone`** (Retail & Pricing).

### How does `conicfolio` verify every result?
Every response passes an independent verification gate and returns sealed with a deterministic **`SHA-256` receipt**:
- **`Certify-Forecast`** checks quantile monotonicity (`0` crossings), finiteness, and calibration metadata.
- **`Certify-Stat`** verifies numerical convergence, standard-error finiteness, and statistical diagnostics.
- **`Certify-Parama`** checks primal constraint satisfaction and certified optimality gaps (`0.00%` proven gap on exact discrete benchmarks). Whenever an operational model has contradictory constraints, **`Heal-IIS`** automatically pinpoints the minimal conflicting constraint group instead of returning a silent `"INFEASIBLE"` error.

### Can AI agents call `conicfolio` directly?
Yes. `conicfolio` exposes a native **Model Context Protocol (`/mcp`)** endpoint at `https://api.conicfolio.com/mcp` so autonomous AI agents can delegate forecasting, statistical hypothesis testing, and constrained optimization to deterministic, proof-checked engines rather than hallucinating arithmetic.

---

## Security, Privacy & Compliance

### Is my proprietary business or financial data stored or used to train models?
**Never.** `conicfolio` operates exclusively as a **stateless, zero-retention HTTPS Cloud API**. Your numerical arrays execute in isolated volatile memory (RAM) and clear immediately when the HTTP response completes—never written to disk, never logged, and never used to train models.

### Does installing `pip install conicfolio` pull in heavy dependencies or expose backend logic?
No. The public Apache-2.0 repository (`Anagatam/conicfolio`) contains strictly the lightweight thin-client Python SDK (`numpy`, `requests`, `pandas`), CLI, and documentation. It is scanned continuously with **CodeQL SAST**, **Atheris fuzzing**, SHA-256 hash-pinned CI, **SLSA Level 3 cryptographic release provenance**, and **OpenSSF Scorecard (`8.0/10`)**.

### Does `conicfolio` provide investment, financial, or medical advice?
**No.** `conicfolio` is strictly a deterministic computational software API. Finance endpoints operate solely on caller-supplied BYOD numerical arrays and never output buy/sell recommendations or redistribute licensed market data. Healthcare examples strictly demonstrate statistical and operational computation.

---

## Getting Started & Pricing

### Can I test `conicfolio` for free before upgrading?
Yes. You can test Krama, Sankhya, and Parama immediately using the interactive browser sandbox at **[conicfolio.com](https://conicfolio.com)** or mint a free sandbox API key (no credit card required). Verified `.edu` and global university researchers also receive a dedicated **Free Academic Tier**.

### How do I contact the team for enterprise SLAs or technical support?
- **General & Enterprise Inquiries:** [contact@conicfolio.com](mailto:contact@conicfolio.com)
- **Technical Support & Security Disclosure:** [support@conicfolio.com](mailto:support@conicfolio.com)
