# Verified CPU Benchmarks & Methodology (`conicfolio_native v6.1.0`)

All benchmarks below were measured live on **Apple Silicon ARM64 CPU** (`conicfolio_native v6.1.0`, Python `3.13.5`, **0 compiler warnings**, **0 unsafe Rust blocks**, **444+ tests passing**) with independent unscaled `Certify-KKT` verification ($\le 10^{-9}$) and independent pure-NumPy dual-tree proof checks ($\sum 2^{-\text{depth}} = 1.0$).

---

## Exact MIQP / MISOCP & Institutional Portfolio Shootout (`v6.1.0`)

| Benchmark Workload | Dimensions | `conicfolio` Latency | Proven Gap / Accuracy | Reference Comparison | Verification |
|---|---|---:|---|---|---|
| **Exact Cardinality MIQP** (Frangioni–Gentile) | $N = 200, K = 10\text{–}20$ | **0.77–0.79 ms** | `0.0000%` proven gap | **124x–182x faster** vs. HiGHS-OA (`95.8–143.8 ms`) | `Certify-KKT` + Pure-NumPy Tree |
| **Exact Cardinality MIQP** (Frangioni–Gentile) | $N = 400, K = 20$ | **4.61 ms** | `0.0000%` proven gap | **56.2x faster** vs. HiGHS-OA (`258.9 ms`) | `Certify-KKT` + Pure-NumPy Tree |
| **Large-Scale Factor MIQP** | $N = 1{,}000, k = 15, K = 50$ | **3.21 ms** | `0.0058%` proven gap | **225.3x faster** vs. HiGHS-OA (`723.7 ms`) | `Certify-KKT` + Pure-NumPy Tree |
| **Large-Scale Factor MIQP** | $N = 2{,}000, k = 15, K = 50$ | **7.55 ms** | `0.0467%` proven gap | **136.3x faster** vs. HiGHS-OA (`1,029.1 ms`) | `Certify-KKT` + Pure-NumPy Tree |
| **10,000-Account Rebalance + Internal Crossing** | $10{,}000 \text{ accts} \times N = 100$ | **241.2 ms** | `10,000/10,000` KKT verified | `44,267 accts/sec` · `85.5%` crossing rate | Conservation $< 10^{-10}$ |
| **Intraday Active-Set Polish** | $N = 200$ rolling tick | **35.2 µs** median | Exact KKT | Sub-50 µs warm-start polish | Unscaled KKT |
| **Implicit KKT Gradient VJP** ($\partial L / \partial \mu$) | $N = 200$ | **4.9 µs** | Exact adjoint | Max rel. err $< 10^{-5}$ vs. finite differences | Finite-Diff Check |
| **Multi-Pod Central Risk Book** | $20 \text{ pods} \times N = 100$ | **7.24 ms** | Exact `PowerCone(2/3)` + SOCP | Firm factor neutrality $< 10^{-6}$ | Unscaled `Certify-KKT` |
| **Charnes-Cooper Max-Sharpe** | $N = 100$ | **1.07 ms** | Global optimum | Single convex solve, zero grid search | Unscaled `Certify-KKT` |
| **Fractional Kelly Log-Growth** | $N = 50, S = 500$ | **1.08 ms** | Exact `ExponentialConeT` | Zero Taylor-series error | Unscaled `Certify-KKT` |
| **Almgren-Chriss Intraday Slicing** | $N = 100 \times 26$ slices | **0.69 ms** | Exact share sum & POV cap | Parallel Rayon across assets | Conservation Check |
| **Derivatives Delta-Gamma-Vega Crash Hedge** | Underlying + options | **4.95 ms** | Exact 99% Stress CVaR | Nonlinear crash-grid convexity | Unscaled `Certify-KKT` |
| **BYOD Benchmark `$25M` Equity Exact-MIQP** | $N = 68, K = 15$ (35% sector cap) | **18.00 ms** | `0.0000%` proven gap | Client OHLCV + RMT denoising + integer blotter | `Certify-KKT` + Pure-NumPy Tree |

---

## `folioquant` v6.1 Institutional Desk SOTA Benchmarks

Measured live on Apple Silicon ARM64 CPU (`tests/benchmarks/test_folioquant_desk_sota_benchmark.py` & `test_folioquant_desk_deep_torture.py`, `22/22` passing):

| Desk Workload | Dimensions | `conicfolio v6.1.0` | Baseline Solver | Speedup | Accuracy & Verification |
|---|---|---:|---|---:|---|
| **Active-Tail CVaR** ($\alpha=0.95$) | $N=100, T=500$ / $N=200, T=2{,}000$ | **9.03 ms** / **157.89 ms** | `29.71 / 292.62 ms` SciPy(HiGHS) · `245.50 / 2,117 ms` CVXPY · `241.00 / 1,864 ms` Riskfolio | **3.3× / 1.9×** HiGHS · **27.2×** CVXPY | Rel diff `6.53e-13` / `9.00e-14` |
| **Delage-Ye Moment-Ambiguity DRO** | $N=60$ ($(N+1)\times(N+1)$ SDP equiv.) | **10.45 ms** (`9.83 ms` Rust) | `10,815.49 ms` CVXPY(CLARABEL PSD) | **1,035.4×** | Matched `2.25e-06` vs literal 2-LMI PSD SDP |
| **Homotopy 50-Pt Frontier + KKT VJP** | $N=100$, 50 lambda grid points | **0.64 ms** (`5 µs` KKT VJP) | `487.23 ms` 50× PyPortfolioOpt | **761.0×** | Central finite-diff VJP verified ($\le 10^{-5}$) |
| **General Risk Budgeting (Spinu CCD)** | $N=100$ / $N=500$ | **0.26 ms** / **4.76 ms** Rust | `68.70 ms` Riskfolio · `64.74 ms` SciPy SLSQP | **57.1× / 53.8×** | Max budget err `2.57e-16` / `3.62e-16` |
| **3/2 Power-Cone Multi-Period MPC** | $N=200, H=5$ / $N=500, H=5$ | **61.87 ms** / **173.07 ms** | `509.56 ms` CVXPY (`N=200`) | **8.2×** | Exact `PowerConeT(2/3)` parity + no-trade zone |
| **Multi-PM CRB Crossing + Attribution** | $20 \text{ pods} \times N=200$ + hedges | **18.20 ms** | Uncoordinated street flow | `78.6%` cross · `23.11 bps` saved | Exact dual attribution sum error $< 10^{-9}$ |
| **Tax-Loss Harvest + 30d Wash-Sale MILP** | $N=100, L=400$ / $N=300, L=1{,}200$ | **265.69 ms** (`0.15 ms` CSR) / **775.03 ms** | Rust CSR + HiGHS (`0.25 s` cap) | `$84,069` / `$323,347` tax alpha | **0** wash-sale / substitute-group violations |
| **Round-Lot + HTB Borrow + Stress MIQP** | $N=150, K=25$, min trade, stress | **562.70 ms** | Parallel Rayon B&B (`256`-node cap) | Dual-tree `mass=1.000000` (`28.05%` gap) | All lots, neutrality & stress margin verified |
| **Intraday Warm-Start `ModelUpdate`** | $N=500$ rolling alpha tick | **69.8 µs** median (`0.96 ms` cold) | Cold Woodbury re-solve | **13.7×** (`15/15` fast polish hits) | Active-set KKT certified per tick |

---

## Continuous Scaling Matrix ($N = 100 \rightarrow 10{,}000$ Variables)

| Engine Class | Problem Structure | $N = 100$ | $N = 1{,}000$ | $N = 5{,}000$ | $N = 10{,}000$ | Peak RSS ($N = 10\text{k}$) | Certification |
|---|---|---:|---:|---:|---:|---:|:---:|
| **conicfolio Factor QP Engine** | Low-rank factor + diagonal QP | **0.27 ms** | **2.73 ms** | **15.19 ms** | **27.66 ms** | 13.2 MB | KKT $4.3 \times 10^{-11}$ |
| **conicfolio Warm-Start Engine** | Rolling-horizon warm re-solve | **0.21 ms** | **2.66 ms** | **13.27 ms** | **28.14 ms** | 13.2 MB | KKT $4.3 \times 10^{-11}$ |
| **conicfolio Sparse LP Engine** | Direct sparse CSC LP | 0.57 ms | 5.00 ms | 35.02 ms | 97.94 ms | 20.7 MB | 100% Exact Basis |
| **conicfolio Unified Conic Engine** | SOCP · Exponential · 3/2 Power | 5.21 ms | 53.25 ms | 296.50 ms | 669.80 ms | 30.3 MB | KKT $6.7 \times 10^{-12}$ |

---

## Food, Beverage & Cold Chain Native Rust Acceleration (`conicfolio_native`)

Measured live on Apple Silicon ARM64 CPU (`tests/benchmarks/test_food_sota_benchmark.py` & `tests/benchmarks/test_food_chain_deep_torture.py`, `28/28` passing, zero `unsafe` Rust):

| Engine / Workload | Dimensions | `conicfolio_native` Rust API | Baseline Solver & Time | Speedup & Accuracy Parity | Verification |
|---|---|---:|---|---|---|
| **FlowNet-ColdChain DW** (`rust_rayon_dw_coldchain`) | $50 \text{ SKUs} \times 14\text{d} \times 7\text{ ages}$ | **3.56–6.64 ms** | `80.37 ms` HiGHS · `196.71 ms` CVXPY | **12.1×–29.6×** (`1.22e-10` / `5.28e-16` parity) | `Certify-Food` + DW Duals |
| **FlowNet-ColdChain DW** (Large Warehouse) | $200 \text{ SKUs} \times 14\text{d} \times 7\text{ ages}$ | **12.36 ms** | `462.09 ms` HiGHS LP | **37.4× faster** (`9.95e-10` rel err) | `Certify-Food` + Shadow Duals |
| **ChemBlend-Recipe Gelbrich DRO SOCP** | $N = 100$ / $500$ / $1,000$ ing. | **9.72** / **69.99** / **201.33 ms** | `37.43` / `172.80` / `326.73 ms` CVXPY | **3.9×** / **2.5×** / **1.6×** (`<= 8.6e-10` err) | `Certify-Food` + Tight SOCP |
| **ChemBlend-Recipe Exact MISOCP** | $N=200, K\le 10$ / $N=400, K\le 12$ | **7.02 ms** / **16.43 ms** | `23.24 ms` / `27.94 ms` HiGHS MILP | **3.3×** / **1.7×** (`0.0000%` gap, `mass=1.0`) | Pure-NumPy Leaf Tree |
| **ChemBlend-Recipe Coupled Product-Mix** | $15 \text{ SKUs} \times 60 \text{ ing.}$ | **18.95 ms** | Compact Rust Clarabel LP/SOCP | Verified per-SKU + global raw supply balance | `Certify-Food` Multi-SKU |
| **ColdRoute-MCVRP** (Set-Partition + HGS) | $12$ / $50$ / $100$ stops | **13.93** / **226.84** / **254.80 ms** | `0.00%` gap vs Exact MILP; `578.47` vs `578.45 km` PyVRP (`50s`); `1055.99` vs `1121.82 km` OR-Tools (`100s`) | Exact `0.0000%` gap (`12s`); `+0.00%` vs PyVRP (`50s`); **beats OR-Tools** (`50/100s`) | `Certify-Food` Multi-Zone |
| **FoodLine-Schedule Exact B&B** (`cip_matrix`) | $10$ batches $\times 2$ lines | **16.73 ms** | `1865.22 ms` Cold OR-Tools CP-SAT | **111.5× faster** (`obj=260`, exact `0.00%` gap) | `Certify-Food` CIP Proof |
| **FoodLine-Schedule Rayon ILS** | $50$ batches $\times 5$ lines $\times 5$ allergens | **188.94 ms** | Cold CP-SAT (`1.5s` cap): no feasible found | Feasible verified (`obj=435`) + `< 10 ms` pinning re-opt | `Certify-Food` CIP Proof |
| **Certify-Food Independent Verifier** | $100$-ingredient SOCP audit | **0.0090 ms** Rust kernel | `0.159 ms` NumPy | **17.7×** independent verification + SHA-256 receipt | Deterministic Proof |

---

## Methodology

- **Zero Unbuilt Claims:** All results are pure CPU measurements on Apple Silicon ARM64 (`conicfolio_native v6.1.0`, `#![deny(unsafe_code)]`).
- **Independent Verification:** Every continuous solve passes unscaled `Certify-KKT`; every exact MIQP/MISOCP solve exports its closed B&B leaf tree with explicit Fenchel-Perspective dual witnesses verified independently in pure NumPy.
- **Machine-Readable Feed:** Published at `https://conicfolio.com/benchmarks.json`.
