# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Minimal asynchronous portfolio solve.

Install the optional HTTP client before running this example::

    pip install conicfolio httpx

Set ``CONICFOLIO_API_KEY`` to a key with access to the optimization API. The
example uses a small scenario-return matrix and prints the returned allocation.
"""

import asyncio
import os

import numpy as np

from conicfolio import AsyncConicClient


async def main() -> None:
    """Solve a small portfolio problem without blocking the event loop."""
    api_key = os.environ.get("CONICFOLIO_API_KEY")
    if not api_key:
        raise SystemExit("Set CONICFOLIO_API_KEY before running this example.")

    returns = np.array(
        [
            [0.010, -0.004],
            [0.006, 0.008],
            [-0.003, 0.011],
            [0.009, 0.002],
        ],
        dtype=np.float64,
    )
    client = AsyncConicClient(model_name="min_variance", api_key=api_key)
    result = await client.solve(returns)
    print("weights:", result["weights"])


if __name__ == "__main__":
    asyncio.run(main())

