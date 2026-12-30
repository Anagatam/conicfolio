# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""AeroLink SDK Example: Boom-vs-Drogue Tanker Refueling & RAND METRIC Fleet Readiness.

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/aerolink_tanker_and_fleet.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])

    refuel = client.aerolink.tanker_refueling(
        {
            "tankers": [
                {"id": "KC-46A-BOOM", "refueling_system": "boom", "transferable_fuel_kg": 96000.0},
                {"id": "IL-78-DROGUE", "refueling_system": "drogue", "transferable_fuel_kg": 85000.0},
            ],
            "receivers": [
                {"id": "F-35A-01", "refueling_system": "boom", "fuel_required_kg": 14000.0, "priority": 120.0},
                {"id": "RAFALE-01", "refueling_system": "drogue", "fuel_required_kg": 12000.0, "priority": 130.0},
                {"id": "SU-30MKI-02", "refueling_system": "drogue", "fuel_required_kg": 15000.0, "priority": 115.0},
            ],
            "tracks": [{"id": "AR-NORTH", "distance_from_tanker_base_km": 420.0, "max_tankers": 2}],
            "include_charts_base64": True,
        }
    )
    print(f"Tanker Refueling: status={refuel['status']} | tankers_deployed={refuel['tankers_deployed']}")

    spares = client.aerolink.fleet_readiness(
        {
            "fleet_size": 24,
            "spares_budget": 2_500_000.0,
            "lrus": [
                {"lru_id": "AESA-RADAR-TX", "unit_cost": 320_000.0, "failure_rate_per_day": 0.008, "repair_tat_days": 18.0},
                {"lru_id": "FADEC-CTRL", "unit_cost": 180_000.0, "failure_rate_per_day": 0.012, "repair_tat_days": 12.0},
                {"lru_id": "HUD-COMBINER", "unit_cost": 110_000.0, "failure_rate_per_day": 0.015, "repair_tat_days": 9.0},
            ],
            "include_charts_base64": True,
        }
    )
    print(f"Fleet Readiness: status={spares['status']} | availability={spares.get('operational_availability_pct')}%")


if __name__ == "__main__":
    main()
