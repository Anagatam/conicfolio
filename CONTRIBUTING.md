# Contributing to `conicfolio`

Thank you for contributing to the **public `conicfolio` Python SDK, Cookbook, and Documentation**.

We welcome contributions to the thin-client SDK (`conicfolio/`), runnable examples (`examples/`), notebooks (`notebooks/`), documentation (`docs/`), and test suite (`tests/`).

> **Scope note:** This Apache-2.0 repository contains strictly the public thin-client SDK, CLI, optional local cookbook recipes, and documentation. Core mathematical solver kernels execute exclusively inside the stateless HTTPS Cloud API (`https://api.conicfolio.com`).

---

## Development Environment Setup

### 1. Clone & Install Editable Package

```bash
git clone https://github.com/Anagatam/conicfolio.git
cd conicfolio
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Run the Full Quality Checks

All checks below mirror the CI workflow configured in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) and [`pyproject.toml`](pyproject.toml):

```bash
# Unit & contract test suite (7 test modules)
pytest tests -v --tb=short

# Linting (line-length = 120, rules E, F, W; E501 ignored)
ruff check conicfolio tests

# Static type checking (config in pyproject.toml)
mypy conicfolio
```

---

## Engineering & Style Standards

1. **Naming Conventions:** Follow the language-native conventions documented in [`AGENTS.md`](AGENTS.md) (`snake_case.py` modules, `PascalCase` classes/exceptions, `snake_case` functions/parameters, `UPPER_SNAKE_CASE` constants). Preserve public aliases (`ConicfolioClient`, `ConicFolioClient`, `ConicFolioAPIError`) and backward-compatible wire contracts.
2. **Type Annotations:** Public classes, functions, and methods should carry complete PEP 484 type annotations (the package ships PEP 561 `py.typed`).
3. **Minimal Runtime Dependencies:** Keep core runtime dependencies limited to `numpy`, `requests`, and `pandas`. Optional modeling/data packages belong under `[project.optional-dependencies]` (`cookbook`, `data`, `dev`).
4. **Tests Required:** Every bug fix, connector update, or vertical namespace addition must include unit tests under `tests/` (`test_sdk.py`, `test_client_coverage.py`, `test_vertical_namespaces.py`, `test_portfolio_fast.py`, `test_valuation_client.py`, `test_data_and_cli.py`, `test_cookbook.py`).
5. **No Bundled Third-Party Data:** Examples and tests must use synthetic arrays or BYOD connectors (`conicfolio.data`) without bundling licensed market datasets.
6. **Zero Backend IP:** Do not commit server internals, private solver source, or API keys (`cf_live_...`) to this repository.
7. **Versioning:** Releases follow **Calendar Versioning (`YYYY.MM.PATCH`)** starting at `2026.12.0` across `pyproject.toml`, `conicfolio/__init__.py`, `server.json`, `CITATION.cff`, and `CHANGELOG.md`.

---

## Pull Request Checklist

- [ ] `pytest tests -v --tb=short` passes locally.
- [ ] `ruff check conicfolio tests examples` reports zero errors.
- [ ] `mypy conicfolio` reports zero errors.
- [ ] Documentation / `examples/` match actual `conicfolio/client.py` method signatures (e.g., `payload` dicts on vertical resource methods).
- [ ] No credentials, licensed datasets, or backend solver internals are included.
- [ ] Contributions follow the [Developer Certificate of Origin (DCO)](https://developercertificate.org/) (`git commit -s` recommended) and project governance in [`GOVERNANCE.md`](GOVERNANCE.md).

## Starter Tasks

New contributors can look for issues labeled `good first issue` on [GitHub Issues](https://github.com/Anagatam/conicfolio/issues).

---

## Benchmarking Protocol

When submitting benchmark numbers or performance documentation PRs:

- Use monotonic timers (`time.perf_counter()`) and separate kernel execution time from network round-trip latency.
- Perform warm-up runs before measuring medians / p95 latencies.
- Cite hardware specs, software versions, problem scale, and independent verification residuals (e.g., KKT gap, HiGHS parity, or physics error).

---

## License

By contributing to `conicfolio`, you agree that your contributions will be licensed under the [Apache-2.0 License](LICENSE).
