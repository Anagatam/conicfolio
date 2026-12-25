# Verified Cross-Pillar Benchmarks

Measured live on a single-node **Apple Silicon ARM64 CPU**—reporting both sub-millisecond production wins and honest open-source reference baselines across **Krama** and **Parama**.

| Pillar · Workload | Industry | Problem Scale | `conicfolio` | Independent Verification / Reference |
|---|---|---|---:|---|
| **Parama** · Open-Pit Mine Closure (`RefinOpt`) | Mining | 100 blocks, precedence graph | **0.08 ms** | `0.00%` proven optimality gap · `Certify-Parama: PASS` |
| **Parama** · Retail Markdown Ladder (`PriceCurve`) | Retail Pricing | 6 SKUs, inventory + sell-through caps | **0.20 ms** | `+7.02%` gross margin lift · `100%` sell-through |
| **Parama** · Marketing Mix Allocation (`MediaCone`) | Marketing | 5 diminishing-return ad channels | **0.41 ms** | Duality gap `< 1e-12` · `Certify-Parama: PASS` |
| **Parama** · 1D Roll Cutting Stock (`PackCube`) | Packaging & Metals | 1,713 roll demands, 5 widths | **0.76 ms** | `0.00%` proven optimality gap · `98.41%` material yield |
| **Parama** · IEEE 14-Bus AC Dispatch (`GridPulse`) | Energy Grids | 14-bus network, 19 load regimes | **0.80 ms** | `0.000%` max optimality gap · `19/19 PASS` |
| **Parama** · Factor Portfolio Allocation (`FolioQuant`) | Finance | `N=1,000`, box + sector bounds | **0.99 ms** | **32.8×** vs. CVXPY baseline (`32.36 ms`) · KKT `4.66e-15` |
| **Parama** · 24h Grid Battery Arbitrage (`GridPulse`) | Energy Storage | 100 MWh / 25 MW BESS, 92% eff. | **1.90 ms** | `$9,997` daily arbitrage value · `Certify-Parama: PASS` |
| **Parama** · Flexible Job-Shop Schedule (`JobForge`) | Manufacturing | 4 machines, 5 jobs, maintenance gaps | **9.40 ms** | `0.00%` proven optimality gap · `85.5%` utilization |
| **Parama** · Zero-Clopening Roster (`ShiftPulse`) | Healthcare | 12 clinicians, 10 days, 3 shifts | **36.00 ms** | `0` clopening violations · `±0` fairness spread |
| **Krama** · 18-Month Calibrated Forecast (`Auto`) | Aviation Demand | `T=126`, `H=18`, 9 deciles | **43.00 ms** | `94.4%` band coverage · `0` quantile crossings |
| **Parama** · Multi-Vehicle Fleet Routing (`SwiftRoute`) | Fleet Logistics | 25 Manhattan landmarks, 5 vehicles | **55.20 ms** | **20.6% shorter** vs. greedy baseline · `Certify-Parama` |
| **Parama** · Tail-Risk Allocation (`α=0.95`) | Finance | `N=100, T=500` | **127.96 ms** | `2.51×` vs. CVXPY (`320.85 ms`); `0.24×` vs. SciPy LP (`30.33 ms`) |

---

## Visual Verification Gallery

Inspect live-computed charts and reproducible BYOD Python API snippets for every benchmark above in the **[Real-Data API Visual Gallery (24 Charts)](gallery/index.md)**.
