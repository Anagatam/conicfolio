# All 18 Production Industry Verticals

Send structured domain JSON directly to any of `conicfolio`'s **18 specialized Parama industry endpoints** over HTTPS (`https://api.conicfolio.com`)—with direct uncertainty handoff from **Krama** (Forecasting & Sequence AI), independent **`Certify-Parama`** optimality verification, and automatic **`Heal-IIS`** conflict diagnostics.

> **BYOD & Zero-Retention Policy:** Bring your own numerical arrays per request over TLS 1.3. Request payloads execute strictly in isolated volatile memory and clear immediately upon response. `conicfolio` does not redistribute licensed market data and does not provide investment, financial, legal, medical, or trading advice.

---

## Complete 18-Industry Endpoint Directory

| # | Industry Vertical | Engine | Endpoint (`POST`) | Operational Scope |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **Energy & Power Grids** | `GridPulse` | `/v1/grid/acopf:dispatch` | AC power dispatch, thermal ramping, and 24-hour battery storage scheduling |
| **02** | **Supply Chain & MEIO** | `FlowNet` | `/v1/supply-chain/inventory:optimize` | Capacitated facility design, multi-echelon network flow, and safety stock |
| **03** | **Last-Mile Fleet Routing** | `SwiftRoute` | `/v1/routing/last-mile:dispatch` | Multi-depot capacitated vehicle routing with delivery time windows |
| **04** | **Electric Vehicle Fleets** | `SwiftRoute-EV` | `/v1/routing/ev-fleet:optimize` | EV fleet routing with state-of-charge limits and partial-charging schedules |
| **05** | **Food & Cold-Chain** | `FlowNet` | `/v1/food/coldchain:optimize` | Perishable shelf-life replenishment, Arrhenius spoilage CVaR, recipe blending, and allergen washdown |
| **06** | **Municipal Public Transit** | `TransitSync` | `/v1/scheduling/transit:solve` | Periodic timetable synchronization and transfer-wait minimization |
| **07** | **3D Packing & Cutting Stock** | `PackCube` | `/v1/packing/cutting-stock:solve` | 3D container load planning and minimal-waste 1D/2D roll & sheet cutting |
| **08** | **Chemical, Refining & Mining** | `RefinOpt` | `/v1/process/blending:solve` | Multi-tank quality blending and open-pit precedence scheduling |
| **09** | **Workforce & Crew Rostering** | `ShiftPulse` | `/v1/scheduling/workforce:solve` | Fair shift, rest-window, zero-clopening, and skill-coverage rostering |
| **10** | **Manufacturing & Projects** | `JobForge` | `/v1/manufacturing/job-shop:schedule` | Flexible shop-floor sequencing with setup and maintenance blackouts |
| **11** | **Healthcare Surgical OR** | `SurgFlow` | `/v1/scheduling/surgical-or:solve` | Operating-room block scheduling with sterile turnover enforcement |
| **12** | **Cloud Compute Placement** | `PodPack` | `/v1/compute/gpu-packing:solve` | Exact MILP GPU/VRAM/vCPU cluster placement with anti-affinity constraints |
| **13** | **Retail & Assortment Pricing** | `PriceCurve` | `/v1/pricing/markdown:optimize` | Elasticity-aware markdown ladders and cross-SKU assortment optimization |
| **14** | **Marketing Mix Modeling** | `MediaCone` | `/v1/pricing/media-mix:optimize` | Diminishing-return channel saturation and optimal ad budget allocation |
| **15** | **Aviation & Defense Fleet** | `AeroLink` | `/v1/aerolink:tanker_refueling` *(+ 8 engines)* | Boom-vs-drogue tanker refueling, RAND METRIC spares, crew pairing, eVTOL UTM & hub allocation |
| **16** | **Aerospace, Space & SatCom** | `OrbitSat` | `/v1/orbitsat:powered_descent` *(+ 9 engines)* | Mars/lunar LCvx landing, Walker-Delta OISL laser routing, Ka-band RF SatCom & debris CAM |
| **17** | **Telecom 5G Slicing** | `WaveSlice` | `/v1/networks/telecom:allocate` | Latency-bounded slice allocation and N-1 link-failure resilient routing |
| **18** | **Quantitative Finance** | `FolioQuant` | `/v1/portfolio:optimize` | Factor risk allocation, cardinality construction, risk parity, and tail-risk control *(computation-only)* |

---

## Live Real-Data Visual Examples

Explore reproducible BYOD Python API code and live-computed charts across all 6 industry domains in the **[Real-Data API Visual Gallery (24 Charts)](../gallery/index.md)**.
