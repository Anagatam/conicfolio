# Public Roadmap

This roadmap tracks planned improvements for the **Apache-2.0 `conicfolio` Python SDK, CLI, and documentation**.

## Completed (`2026.12.x`)

- Typed resource namespaces across all 18 industry verticals (`FolioQuant`, `FlowNet`, `OrbitSat`, `AeroLink`, `GridPulse`, `SwiftRoute`, `ChainFlow`, `VoltRoute`, `RefinOpt`, `WaveSlice`, `PodPack`, `PackCube`, `JobForge`, `SurgFlow`, `ShiftPulse`, `PriceCurve`, `MediaCone`, `TransitSync`)
- Strict Ruff (`E, F, W, B, I, UP, SIM, C4, PIE, PT, RUF`) and `mypy` CI enforcement
- Tokenless PyPI Trusted Publishing (OIDC) with PEP 740 provenance & SLSA Level 3 build attestations
- OpenSSF Scorecard (`8/10`) and OpenSSF Best Practices (`silver`, `235%`, `#19058`)
- 76 MCP tools published in the Official MCP Registry (`io.github.Anagatam/conicfolio`)

## Planned (2027)

- **Async SDK Client:** Native `asyncio` / `httpx` client option with identical typed namespaces
- **Expanded Input Validation Tests:** Additional Atheris fuzzing targets and schema boundary tests
- **GPG/SSH Signed Release Tags:** Enforce signed git tags on all CalVer releases
- **Reproducible Build Verification:** Document deterministic wheel checksum verification instructions
- **Good-First-Issue Track:** Curated beginner-friendly documentation and cookbook tasks labeled `good first issue`
