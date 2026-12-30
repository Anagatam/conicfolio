# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""GridPulse SDK Example: SOCP AC-OPF Dispatch & 24-Hour BESS Storage Arbitrage.

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/gridpulse_acopf_bess.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.grid.acopf(
        {
            "generators": [
                {"id": "SOLAR-1", "p_min": 0.0, "p_max": 120.0, "cost_linear": 8.0, "cost_quad": 0.02, "bus": 0},
                {"id": "CCGT-1", "p_min": 20.0, "p_max": 180.0, "cost_linear": 42.0, "cost_quad": 0.05, "bus": 1},
                {"id": "PEAKER-1", "p_min": 0.0, "p_max": 90.0, "cost_linear": 88.0, "cost_quad": 0.10, "bus": 2},
            ],
            "bus_loads": [75.0, 95.0, 60.0],
            "lines": [
                {"from_bus": 0, "to_bus": 1, "r": 0.02, "x": 0.08, "s_max": 150.0},
                {"from_bus": 1, "to_bus": 2, "r": 0.03, "x": 0.10, "s_max": 120.0},
                {"from_bus": 0, "to_bus": 2, "r": 0.04, "x": 0.12, "s_max": 100.0},
            ],
            "include_charts_base64": True,
        }
    )
    print(f"GridPulse AC-OPF: status={res.get('status')} | total_cost={res.get('total_cost')}")


if __name__ == "__main__":
    main()
