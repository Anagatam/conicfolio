# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Shared internal helpers for the ConicFolio Cookbook package."""

from __future__ import annotations

from typing import Any, List, Optional, Sequence, cast

import cvxpy as cp


def normalize_status(status: Optional[str]) -> str:
    """Normalize solver status strings to uppercase canonical status labels."""
    if status is None:
        return "UNKNOWN"
    if status in ("optimal", "optimal_inaccurate"):
        return "OPTIMAL"
    return status.upper()


def to_float(value: Any, default: float = 0.0) -> float:
    """Safely convert a scalar solver output to Python float."""
    if value is None:
        return default
    return float(value)


def build_problem(objective: Any, constraints: Optional[Sequence[Any]] = None) -> cp.Problem:
    """Construct a typed CVXPY Problem from generic constraint expressions."""
    if constraints is None:
        return cp.Problem(objective)
    return cp.Problem(objective, cast(List[cp.Constraint], list(constraints)))
