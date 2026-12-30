# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""SurgFlow SDK Example: Clinical Surgical Operating-Room Block Scheduling (CP-SAT).

Run with:
    CONICFOLIO_API_KEY=cf_live_... python examples/surgflow_or_scheduling.py
"""

from __future__ import annotations

import os

from conicfolio import ConicfolioClient


def main() -> None:
    client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
    res = client.scheduling.surgical_or(
        {
            "surgeries": [
                {"id": "CARDIAC-01", "duration_min": 180, "priority": 10, "sterile_turnover_min": 30},
                {"id": "ORTHO-02", "duration_min": 120, "priority": 8, "sterile_turnover_min": 25},
                {"id": "NEURO-03", "duration_min": 150, "priority": 9, "sterile_turnover_min": 30},
                {"id": "GEN-04", "duration_min": 75, "priority": 6, "sterile_turnover_min": 20},
            ],
            "num_rooms": 2,
            "room_capacity_min": 480,
            "include_charts_base64": True,
        }
    )
    print(f"SurgFlow OR Schedule: status={res.get('status')} | makespan={res.get('makespan_min')} min")


if __name__ == "__main__":
    main()
