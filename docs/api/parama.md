# Parama — 18-Industry Mathematical Optimization API

Knowing what might happen is only half the decision—real operations must satisfy hard capacities, time windows, safety limits, and physical laws simultaneously. **Parama** delivers globally optimal operational decisions across **18 production industries**, verified independently by **`Certify-Parama`** and protected by **`Heal-IIS`** automatic infeasibility diagnostics.

> **Computation-Only Notice:** Finance endpoints perform deterministic mathematical computation on caller-supplied BYOD matrices only. `conicfolio` does not provide investment, financial, or trading advice.

## Real-World Visual Highlights

### Energy Grids · IEEE 14-Bus Certified AC Power Dispatch (`0.000%` Max Gap)

![Parama IEEE 14-Bus AC dispatch](../assets/gallery/eng_parama_01_ieee14_acopf.png)

### Urban Fleet Logistics · 25 Real Manhattan Landmarks (`20.6%` Shorter Routes)

![Parama Manhattan 25-stop fleet routing](../assets/gallery/scm_parama_01_manhattan_routes.png)

### Industrial Manufacturing · 1,713-Order Roll Cutting Blueprint (`98.41%` Yield · `0.00%` Gap)

![Parama industrial cutting-stock blueprint](../assets/gallery/ind_parama_01_cutting_stock.png)

> Explore all **12 Parama real-data charts** (including Efficient Frontier, Risk Parity, 24h BESS Arbitrage, Distribution Network Design, Surgical OR Gantt, Clinician Rostering, Retail Price Ladders, Marketing Mix, and Job-Shop Scheduling) in the [Real-Data API Visual Gallery](../gallery/index.md).

## All 18 Production Industries

| # | Industry Vertical | Endpoint (`POST`) | Operational Scope |
| :-: | :--- | :--- | :--- |
| 01 | **Energy & Power Grids** | `/v1/grid/acopf:dispatch` | AC power dispatch, thermal ramping, and 24-hour BESS storage scheduling |
| 02 | **Supply Chain & MEIO** | `/v1/supply-chain/inventory:optimize` | Capacitated facility design, multi-echelon flow, and safety stock |
| 03 | **Last-Mile Fleet Routing** | `/v1/routing/last-mile:dispatch` | Multi-depot capacitated vehicle routing with time windows |
| 04 | **Electric Vehicle Fleets** | `/v1/routing/ev-fleet:optimize` | EV fleet routing with state-of-charge limits and partial charging |
| 05 | **Food & Cold-Chain** | `/v1/food/coldchain:optimize` | Perishable shelf-life replenishment, Arrhenius spoilage CVaR, recipe blending, and washdown scheduling |
| 06 | **Municipal Public Transit** | `/v1/scheduling/transit:solve` | Periodic timetable synchronization and transfer-wait minimization |
| 07 | **3D Packing & Cutting Stock** | `/v1/packing/container-3d:solve` | 3D container load planning and minimal-waste 1D/2D roll & sheet cutting |
| 08 | **Chemical, Refining & Mining** | `/v1/process/blending:solve` | Multi-tank quality blending and open-pit precedence scheduling |
| 09 | **Workforce & Crew Rostering** | `/v1/scheduling/workforce:solve` | Fair shift, rest-window, zero-clopening, and skill-coverage rostering |
| 10 | **Manufacturing & Projects** | `/v1/manufacturing/job-shop:schedule` | Flexible shop-floor sequencing with setup and maintenance blackouts |
| 11 | **Healthcare Surgical OR** | `/v1/scheduling/surgical-or:solve` | Operating-room block scheduling with sterile turnover enforcement |
| 12 | **Cloud Compute Placement** | `/v1/compute/gpu-packing:solve` | Exact MILP GPU/VRAM/vCPU cluster placement with anti-affinity constraints |
| 13 | **Retail & Assortment Pricing** | `/v1/pricing/markdown:optimize` | Elasticity-aware markdown ladders and cross-SKU assortment optimization |
| 14 | **Marketing Mix Modeling** | `/v1/pricing/media-mix:optimize` | Diminishing-return channel saturation and optimal ad budget allocation |
| 15 | **Aviation & Defense Fleet** | `/v1/aerolink:tanker_refueling` *(+ 8 engines)* | Boom-vs-drogue tanker refueling, RAND METRIC spares, crew pairing, eVTOL UTM & hub allocation |
| 16 | **Aerospace, Space & SatCom** | `/v1/orbitsat:powered_descent` *(+ 9 engines)* | Mars/lunar LCvx landing, Walker-Delta OISL laser routing, Ka-band RF SatCom & debris CAM |
| 17 | **Telecom 5G Slicing** | `/v1/networks/telecom:allocate` | Latency-bounded slice allocation and N-1 link-failure resilient routing |
| 18 | **Quantitative Finance** | `/v1/portfolio:optimize` | Factor risk allocation, cardinality construction, risk parity, and tail-risk control |
