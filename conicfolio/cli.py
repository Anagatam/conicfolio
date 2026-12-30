# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""
ConicFolio Command-Line Interface (`conicfolio`).

Provides quick diagnostics (`doctor`), cookbook recipe listings (`cookbook`),
and package/API metadata inspection (`info`).
"""

from __future__ import annotations

import argparse
import importlib
import json
import platform
from typing import Any, Dict, List, Optional


def _check_optional_dependencies() -> Dict[str, str]:
    packages = ["numpy", "pandas", "requests", "scipy", "cvxpy", "clarabel", "yfinance", "pyarrow"]
    status: Dict[str, str] = {}
    for pkg in packages:
        try:
            mod = importlib.import_module(pkg)
            status[pkg] = str(getattr(mod, "__version__", "installed"))
        except ImportError:
            status[pkg] = "not installed"
    return status


def cmd_info() -> Dict[str, str]:
    """Return package metadata and platform details."""
    from . import __version__

    return {
        "package": "conicfolio",
        "version": __version__,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "homepage": "https://conicfolio.com",
        "repository": "https://github.com/Anagatam/conicfolio",
    }


def cmd_doctor() -> Dict[str, object]:
    """Inspect environment, optional cookbook solvers, and data connector availability."""
    deps = _check_optional_dependencies()
    solvers: List[str] = []
    if deps.get("cvxpy") != "not installed":
        import cvxpy as cp

        open_source = {"CLARABEL", "ECOS", "ECOS_BB", "HIGHS", "OSQP", "SCIP", "SCIPY", "SCS", "CBC", "GLPK", "GLPK_MI"}
        solvers = [s for s in cp.installed_solvers() if s.upper() in open_source]
    return {
        "environment": cmd_info(),
        "dependencies": deps,
        "installed_open_source_solvers": solvers,
        "cookbook_available": deps.get("cvxpy") != "not installed",
    }


def cmd_cookbook() -> Dict[str, object]:
    """Return the structured ConicFolio Cookbook formulation catalog."""
    try:
        from .cookbook import get_cookbook_catalog

        return {"status": "ok", "catalog": get_cookbook_catalog()}
    except ImportError:
        return {
            "status": "missing_optional_extra",
            "message": "Install optional cookbook dependencies via: pip install 'conicfolio[cookbook]'",
        }


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="conicfolio",
        description="ConicFolio SDK & Conic Optimization Cookbook CLI",
    )
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("info", help="Show ConicFolio SDK version and metadata")
    sub.add_parser("doctor", help="Inspect Python environment and installed conic solvers")
    sub.add_parser("cookbook", help="List available optimization recipes in conicfolio.cookbook")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)
    payload: Dict[str, Any]
    if args.command == "doctor":
        payload = cmd_doctor()
    elif args.command == "cookbook":
        payload = cmd_cookbook()
    elif args.command == "info":
        payload = cmd_info()
    else:
        parser.print_help()
        return 0
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
