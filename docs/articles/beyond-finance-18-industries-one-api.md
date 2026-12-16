# One Engine, Eighteen Industries: From Power Grids and Cold Chains to 5G and Fleet Routing

Mathematical optimization looks surprisingly unified once constraints leave spreadsheet scripts and hit production scale. Whether balancing megawatts across transmission lines, dispatching refrigerated delivery vans, packing shipping containers, or solving multi-asset risk budgets, the underlying mathematics shares the exact same linear, conic, mixed-integer, constraint-programming, and routing foundations.

**`conicfolio`** is deterministic mathematical optimization software covering **18 industries**, where each industry has its own specialized model suite (`folioquant`, `gridpulse`, `swiftroute`, `flownet`, `chainflow`, `packcube`, `jobforge`, `shiftpulse`, `aerolink`, `orbitsat`, `waveslice`, `surgflow`, `podpack`, `pricecurve`, `refinopt`, `voltroute`, `mediacone`, `transitsync`) over one stateless HTTPS API with zero-GPL commercial licensing.

---

## Highlighted Production Verticals

### Food, Beverage & Cold Chain (`flownet`: `flownet-coldchain`, `chemblend-recipe`, `foodline-schedule`)
- **`POST /v1/food/coldchain:optimize`:** Age-cohort perishable inventory tracking (`frozen`, `chilled`, `ambient`), FEFO issuing, quality-triggered clearance markdowns, donation channels, stochastic CVaR demand recourse, and Pareto-distinct near-optimal trade-offs (`12.36 ms` on `200 SKUs × 14d × 7`, **37.4× faster** than `SciPy(HiGHS)` at `<= 1e-10` optimality match).
- **`POST /v1/food/recipe:blend`:** Chance-constrained ingredient nutrient/fat/protein blending with exact allergen-line segregation and cardinality supplier limits (`7.02 ms` at `N=200, K<=10`, `0.0000%` proven gap, **3.3× faster** than `HiGHS`).
- **`POST /v1/food/route:optimize` & `:schedule:optimize`:** Multi-compartment freshness-decay routing (`578.47 km` exact match to `PyVRP` on 50 stops) and asymmetric allergen CIP washdown plant scheduling (`16.73 ms` on 10 batches vs `1,865.22 ms` `OR-Tools CP-SAT`—**111.5× faster**, `0.00%` gap).

### Last-Mile & Electric Vehicle Fleet Routing (`swiftroute` & `voltroute`)
- **`POST /v1/routing/last-mile:dispatch` & `/v1/routing/ev-fleet:optimize`:** Capacitated vehicle routing with hard time windows (`CVRPTW`), pickup-and-delivery precedence (`PDPTW`), driver hours-of-service, and nonlinear CC-CV battery charging schedules—verified post-solve with exact route physics checks.

### Power Grids & Energy Storage (`gridpulse`)
- **`POST /v1/grid/acopf:dispatch`:** Second-order cone AC Optimal Power Flow relaxations, nodal Locational Marginal Price (LMP) dual extraction, N-1 contingency reserves, and multi-period Battery Energy Storage System (BESS) arbitrage.

### Operations, Cloud, Aerospace & Aviation
- **Workforce & Surgical OR Scheduling** (`/v1/scheduling/workforce:solve`, `:surgical-or:solve`)
- **Cloud GPU Cluster & 3D Bin Packing** (`/v1/compute/gpu-packing:solve`, `/v1/packing/container-3d:solve`)
- **Aviation Crew/Tail Assignment, SatCom Link Budgets & 5G Slicing** (`/v1/networks/aviation:allocate`, `:space:allocate`, `:telecom:allocate`)

### Quantitative Finance (`folioquant`)
- **Specialized Finance Model Inside `conicfolio` (`POST /v1/portfolio*`):** Multi-asset Portfolio X-Ray up to `N=10,000`, Exact Cardinality MIQP (`1,125×–1,711×` faster than `highspy` OA), Active-Tail CVaR (`27.2×` faster than `CVXPY`), and `10,000`-account parallel rebalancing (`241.2 ms`).

---

See every endpoint payload live in the [18 Industry Verticals Directory](../api/verticals.md) or test directly in the browser at [conicfolio.com/verticals](https://conicfolio.com/verticals).
