# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""OrbitSat SDK Example: Mars MSL Pinpoint Powered Descent (Acikmese-Ploen LCvx).

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/orbitsat_mars_powered_descent.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.orbitsat.powered_descent(
        {
            "initial_position_m": [2000.0, 0.0, 1500.0],
            "initial_velocity_mps": [-100.0, 0.0, -75.0],
            "wet_mass_kg": 1905.0,
            "dry_mass_kg": 1505.0,
            "gravity_mps2": 3.7114,
            "min_thrust_n": 4972.0,
            "max_thrust_n": 13260.0,
            "isp_s": 225.0,
            "glide_slope_deg": 4.0,
            "n_steps": 40,
            "include_charts_base64": True,
        }
    )
    print(
        f"Status={res['status']} | Fuel={res['fuel_consumed_kg']:.2f} kg | "
        f"Flight={res['optimal_flight_time_s']:.2f} s | "
        f"Touchdown err={res['touchdown_position_error_m']:.2e} m | "
        f"LCvx gap={res['lcvx_tightness_gap']:.2e}"
    )


if __name__ == "__main__":
    main()
