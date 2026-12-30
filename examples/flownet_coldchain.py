# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""FlowNet SDK Example: Perishable Cold-Chain FEFO Inventory & Spoilage CVaR Optimization.

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/flownet_coldchain.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.food.coldchain(
        {
            "skus": [
                {
                    "id": "FRESH-MILK-1L",
                    "shelf_life_days": 5,
                    "unit_cost": 42.0,
                    "selling_price": 64.0,
                    "spoilage_cost": 30.0,
                    "shortage_penalty": 25.0,
                    "initial_stock_by_age": [120.0, 80.0, 40.0, 0.0, 0.0],
                    "demand_forecast": [180.0, 195.0, 210.0, 200.0, 190.0],
                }
            ],
            "horizon_days": 5,
            "cvar_alpha": 0.95,
            "include_charts_base64": True,
        }
    )
    print(f"FlowNet Cold-Chain: status={res.get('status')} | net_cost={res.get('obj_net_cost')}")


if __name__ == "__main__":
    main()
