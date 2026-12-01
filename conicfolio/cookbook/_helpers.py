"""Shared internal helpers for the ConicFolio Cookbook package."""

from __future__ import annotations
from typing import Optional


def normalize_status(status: Optional[str]) -> str:
    """Normalize solver status strings to uppercase canonical status labels."""
    if status is None:
        return "UNKNOWN"
    if status in ("optimal", "optimal_inaccurate"):
        return "OPTIMAL"
    return status.upper()
