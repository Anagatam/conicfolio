# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""RefinOpt SDK Example: Minimum-Cost Refinery Crude Blending with Sulfur & Octane Shadow Duals.

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/refinopt_blending.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.process.blending(
        {
            "feeds": [
                {"name": "Sweet_Crude", "unit_cost": 80.0, "sulfur_pct": 0.4, "octane": 92.0, "max_supply": 600.0},
                {"name": "Sour_Crude", "unit_cost": 60.0, "sulfur_pct": 2.0, "octane": 86.0, "max_supply": 600.0},
                {"name": "Reformate", "unit_cost": 96.0, "sulfur_pct": 0.1, "octane": 98.0, "max_supply": 300.0},
            ],
            "target_demand": 1000.0,
            "max_sulfur_pct": 1.0,
            "min_octane": 90.0,
            "include_charts_base64": True,
        }
    )
    print(f"RefinOpt Blending: status={res.get('status')} | total_cost={res.get('total_cost')}")


if __name__ == "__main__":
    main()
