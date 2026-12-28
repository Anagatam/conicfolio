# Python SDK Client Reference

Install the lightweight, Apache-2.0 thin-client SDK (`numpy`, `requests`, `pandas`):

```bash
pip install conicfolio
```

---

## `ConicfolioClient`

```python
import os
from conicfolio import ConicfolioClient

client = ConicfolioClient(
    api_key=os.environ["CONICFOLIO_API_KEY"],
    base_url="https://api.conicfolio.com",
    timeout=30.0,
)
```

### Complete Cross-Industry SDK Namespaces (All 18 Parama Verticals + Krama + MCP)

| Resource / Method | Vertical / Pillar | Description |
| :--- | :--- | :--- |
| `client.krama_forecast(series, horizon, mode="auto" \| "fast" \| "deep", ...)` | **Krama** | Calibrated 9-decile non-crossing forecasts, unit-root I(1) NAV awareness, pooled deep panels, Adaptive Conformal Inference (ACI) & `Certify-Forecast` |
| `client.orbitsat.powered_descent(...)`, `.oisl_routing(...)`, `.rf_satcom_beam(...)`, `.constellation_tasking(...)`, `.conjunction_avoidance(...)`, `.rendezvous_rpo(...)`, `.station_keeping(...)`, `.launch_rideshare(...)`, `.walker_constellation(...)`, `.orbital_transfer(...)` | **OrbitSat** (Space & SatCom) | 10 space & orbital mechanics engines: Mars/lunar LCvx powered descent (`1.22 s`, `0.00 m` error), 24-node Walker-Delta N-1 OISL routing (`40.1 ms`), 16-beam Ka-band anti-jam RF SatCom (`1.33 ms`), Foster $P_c$ CAM, CWH docking & rideshare |
| `client.aerolink.tanker_refueling(...)`, `.fleet_readiness(...)`, `.airlift_mission(...)`, `.tail_mro_recovery(...)`, `.atfm_ground_delay(...)`, `.contrail_trajectory(...)`, `.crew_pairing(...)`, `.utm_evtol_corridor(...)`, `.allocate_network(...)` | **AeroLink** (Aviation & Defense) | 9 aviation engines: boom-vs-drogue tanker refueling MILP, RAND METRIC LRU spares readiness, strategic airlift MTOW/CG balance, IROPS recovery, ATFM GDP, 4D contrail routing, FAR 117/DGCA crew pairing & eVTOL UTM |
| `client.grid.acopf(...)` | **GridPulse** (Power Grids & BESS) | Exact SOCP AC-OPF dispatch (`0.80 ms` IEEE 14-Bus, `0.000%` gap), 24h BESS arbitrage, nodal LMP duals & `allow_negative_costs` curtailment guard |
| `client.supply_chain.inventory(...)`, `.cold_chain(...)` | **ChainFlow** (Supply Chain) | Two-stage stochastic multi-echelon inventory (MEIO) with CVaR tail risk & direct Krama forecast handoff |
| `client.routing.last_mile(...)`, `.vrptw(...)`, `.pdptw(...)`, `.ev_fleet(...)`, `.ev(...)` | **SwiftRoute & VoltRoute** (Fleet & EV) | Compiled Rust HGS/ALNS CVRPTW/PDPTW (`20.6%` shorter routes) and nonlinear CC-CV electric-vehicle routing with guaranteed SoC floors |
| `client.food.coldchain(...)`, `.recipe_blend(...)`, `.route(...)`, `.schedule(...)`, `.network(...)`, `.india_darkstore_mesh(...)`, `.india_dispatch_batch(...)`, `.india_siting(...)`, `.xray(...)` | **FlowNet** (Food & Cold Chain) | 12 engines: Arrhenius spoilage CVaR network (`8.35 ms`), FEFO age cohorts (`25.1×`), allergen CIP scheduling (`49.9×`), and pan-India 2,500+ dark-store lateral EV rebalancing |
| `client.scheduling.workforce(...)`, `.surgical_or(...)`, `.transit(...)` | **ShiftPulse, SurgFlow & TransitSync** | Exact CP-SAT zero-clopening workforce rostering, clinical surgical OR block packing with sterile turnover buffers, and public transit headway timetabling |
| `client.manufacturing.job_shop(...)` | **JobForge** (Manufacturing FJSP) | Exact CP-SAT flexible job-shop Gantt scheduling across alternative machines with sequence setups & maintenance blackouts |
| `client.packing.container_3d(...)`, `.cutting_stock(...)` | **PackCube** (3D Packing & Yield) | Collision-free 3D `(x, y, z)` bin packing (gravity/fragile/CG) and exact 2D roll cutting stock (`98.41%` yield, `0.00%` gap in `0.76 ms`) |
| `client.pricing.markdown(...)`, `.media_mix(...)` | **PriceCurve & MediaCone** (Retail & Ad-Tech) | Elasticity markdown pricing under sell-through floors and global exponential-cone Marketing Mix Modeling (Hill saturation + adstock) |
| `client.networks.allocate(...)` | **WaveSlice** (Telecom & 5G Slicing) | Conic SLA-fair 5G network slicing (`0.982` Jain fairness, `<= 95%` congestion cap) with 2-panel PNG dashboards |
| `client.compute.gpu_packing(...)` | **PodPack** (Cloud & AI GPU Clusters) | Exact MILP GPU/VRAM/vCPU cluster bin-packing across spot & on-demand nodes with anti-affinity spread |
| `client.process.blending(...)` | **RefinOpt** (Oil, Gas & Refining) | Minimum-cost crude/fuel LP & chance-constrained SOCP (`0.00e+00` exact parity vs SciPy HiGHS) with sulfur/octane shadow duals |
| `client.portfolio.*`, `client.valuation.*`, `client.options.*`, `client.factors.*`, `client.backtest.*`, `client.institutions.*` | **FolioQuant** (Quant Finance — Computation-Only) | Factor QP (`0.126 ms`), Exact MIQP (`5.68 ms`), retained CFPB v2 workspaces (`solve_fast`), 10-tab live-formula Excel valuation (`full_model`), 19-model Options & Dealer GEX OS, 3,480-item Factor Library, CPCV Backtest OS & 8 Institutional OS engines |
| `client.agents.get_tool_schemas(...)`, `.verify_and_repair(...)` | **AI Agents & MCP** | Native tool schemas (`openai` / `anthropic` / `gemini` / `mcp`) across all 18 verticals (`76` deduplicated MCP tools) + sub-millisecond KKT verification firewall |
| `client.industries.solve(problem_type, **payload)` & `client.verticals.catalog()` | **Universal Parama Router** | Unified dispatcher and zero-auth catalog across all 18 canonical Parama verticals |

---

## Direct HTTPS Endpoints (`https://api.conicfolio.com/v1/`)

- **Space & Aerospace (`OrbitSat`):** `POST /v1/orbitsat:powered_descent`, `:oisl_routing`, `:rf_satcom_beam`, `:constellation_tasking`, `:conjunction_avoidance`, `:rendezvous_rpo`, `:station_keeping`, `:launch_rideshare`, `:walker_constellation`, `:orbital_transfer`, `/v1/networks/space:allocate`
- **Aviation & Defense (`AeroLink`):** `POST /v1/aerolink:tanker_refueling`, `:fleet_readiness`, `:airlift_mission`, `:tail_mro_recovery`, `:atfm_ground_delay`, `:contrail_trajectory`, `:crew_pairing`, `:utm_evtol_corridor`, `/v1/networks/aviation:allocate`
- **Energy, Process, Telecom & Cloud:** `POST /v1/grid/acopf:dispatch`, `/v1/process/blending:solve`, `/v1/networks/telecom:allocate`, `/v1/compute/gpu-packing:solve`
- **Supply Chain, Cold Chain, Fleet & Packing:** `POST /v1/supply-chain/inventory:optimize`, `/v1/food/*`, `/v1/food/india:*`, `/v1/routing/last-mile:dispatch`, `/v1/routing/ev-fleet:optimize`, `/v1/packing/container-3d:solve`, `/v1/packing/cutting-stock:solve`
- **Healthcare, Manufacturing, Retail & Transit:** `POST /v1/scheduling/surgical-or:solve`, `/v1/scheduling/workforce:solve`, `/v1/scheduling/transit:solve`, `/v1/manufacturing/job-shop:schedule`, `/v1/pricing/markdown:optimize`, `/v1/pricing/media-mix:optimize`
- **Quantitative Finance (`FolioQuant`):** `POST /v1/portfolio:solveFast`, `/v1/portfolio:optimize`, `/v1/portfolio:exact_miqp`, `/v1/valuation:full_model`, `/v1/options:price`, `/v1/options:strategy`, `/v1/options:chain_analytics`, `/v1/factors:screen`, `/v1/backtest:run`, `/v1/backtest:cpcv`, `/v1/institutions:*`
- **Forecasting (`Krama`):** `POST /v1/krama/forecast`, `/v1/krama/backtest`, `/v1/krama/reconcile`, `/v1/krama/monitor`
- **AI Agents & MCP:** `POST /mcp`, `GET /mcp/tools` (`76` deduplicated tools), `GET /v1/agents/tools`, `GET /v1/verticals/catalog`, `GET /openapi.json` (`313` paths, `308` strict schemas)

See all 36 working end-to-end BYOD examples in the **[Real-Data API Visual Gallery](gallery/index.md)**.
