# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""SwiftRoute & VoltRoute SDK Example: Last-Mile CVRPTW & Nonlinear CC-CV EV Fleet Routing.

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/swiftroute_ev_fleet.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])

    vrp = client.routing.last_mile(
        {
            "depot": [12.9716, 77.5946],
            "stops": [
                {"id": "BLR-IND", "lat": 12.9784, "lon": 77.6408, "demand": 4.0},
                {"id": "BLR-KOR", "lat": 12.9352, "lon": 77.6245, "demand": 3.0},
                {"id": "BLR-WFD", "lat": 12.9698, "lon": 77.7500, "demand": 5.0},
            ],
            "num_vehicles": 2,
            "vehicle_capacity": 10.0,
        }
    )
    print(f"SwiftRoute VRP: status={vrp.get('status')} | total_distance={vrp.get('total_distance')}")

    ev = client.routing.ev_fleet(
        {
            "depot": [0.0, 0.0],
            "stops": [
                {"id": "STOP-1", "x": 12.0, "y": 4.0, "demand": 2.0},
                {"id": "STOP-2", "x": 22.0, "y": 15.0, "demand": 3.0},
                {"id": "STOP-3", "x": 8.0, "y": 19.0, "demand": 2.0},
            ],
            "chargers": [{"id": "CHG-1", "x": 15.0, "y": 10.0, "charge_rate_kw": 120.0}],
            "battery_capacity_kwh": 75.0,
            "min_soc_kwh": 10.0,
        }
    )
    print(f"VoltRoute EV Fleet: status={ev.get('status')} | total_distance={ev.get('total_distance')}")


if __name__ == "__main__":
    main()
