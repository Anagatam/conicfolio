---
description: "See how Krama, Sankhya, and Parama solve real forecasting, statistical inference, and mathematical optimization challenges across Finance, Energy, Supply Chain, Healthcare, Retail, and Manufacturing."
---

# Real-World Solutions Across 18 Industries

Instead of forcing every operational problem into generic spreadsheets or low-level matrix code, **`conicfolio`** exposes **domain-native HTTPS APIs** where forecasts (**Krama**), statistical proofs (**Sankhya**), and constrained optimization (**Parama**) work together out of the box.

Below are the **6 core cross-pillar industry tracks** (backed by our 36 live real-data charts) plus full coverage of all **18 production Parama verticals**.

---

## 1. Quantitative Finance & Capital Markets *(Computation-Only)*

> **Computation-Only Notice:** Finance endpoints perform deterministic numerical computation on caller-supplied BYOD arrays only. `conicfolio` does not redistribute licensed market data and does not provide investment, financial, or trading advice.

- **Forecast Risk Cones (`Krama`):** Calibrated 9-decile expanding density cones (`q10`–`q90`) verified through **December 16, 2026** on real equity (`QQQ`: `95.2%` 21-day band coverage) and investment-grade bond (`LQD`: `100.0%` 30-day coverage, `0.47%` MAPE) closes.
- **Volatility & Factor Attribution (`Sankhya`):** Conditional volatility clustering (`GARCH` in `3.6 ms` across `n=751` trading days) and `HC3` robust multi-asset factor attribution (`R² = 0.792`, `6.9 ms`).
- **Certified Allocation (`Parama · FolioQuant`):** 24-point exact efficient frontier + Max-Sharpe tangency (`1.9 ms`), Equal Risk Contribution (`0.25%` max risk-budget deviation in `1.91 ms`), and factor allocation (`0.99 ms` at `N=1,000`).
- **See live charts & Python API code →** [01 · Finance & Markets Gallery](../gallery/finance.md)

---

## 2. Energy Grids, Battery Storage & Climate Systems

- **Climate & Weather Drivers (`Krama`):** 24-month calibrated atmospheric CO₂ (`95.8%` coverage, `0.42 ppm` MAE) and Tropical Pacific El Niño sea-surface temperature wave forecasting (`0.74 °C` MAE) for hydro, solar, and load planning.
- **Anomaly & Cross-Market Spillover (`Sankhya`):** Harmonic trend residual diagnostics (`R² = 0.99771`) and multivariate `VAR(3)` crude-oil to US Treasury impulse response (`2.17 ms`).
- **Grid Dispatch & Storage (`Parama · GridPulse`):** Standard **IEEE 14-Bus** AC power dispatch across 19 load regimes (`0.000%` max gap, `0.80 ms` median solve) and 24-hour `100 MWh / 25 MW` battery arbitrage (`$9,997/day` arbitrage value at `92%` round-trip efficiency in `1.9 ms`).
- **See live charts & Python API code →** [02 · Energy & Climate Gallery](../gallery/energy-climate.md)

---

## 3. Supply Chain, Freight & Last-Mile Fleet Logistics

- **Demand & Inventory Bands (`Krama`):** 18-month accelerating seasonal capacity forecast (`94.4%` coverage, `4.45%` MAPE, `43 ms`) and 19-quarter cyclical capital-goods demand envelope (`89.5%` coverage).
- **Bullwhip & Trade Risk (`Sankhya`):** Quantile amplification proving upstream orders magnify consumer demand swings (`1.62×` median, `2.36×` upper surge tail in `7.2 ms`) plus positive semi-definite 7-corridor trade correlation matrices.
- **Fleet Routing & Network Design (`Parama · SwiftRoute, SwiftRoute-EV, FlowNet, FoodChain`):** 5-vehicle capacitated routing across 25 real Manhattan NYC landmarks (**`20.6%` shorter** routes vs. greedy in `55.2 ms`) and 8-hub capacitated distribution network design (`0.00%` proven optimality gap in `53.3 ms`).
- **See live charts & Python API code →** [03 · Supply Chain & Fleet Gallery](../gallery/supply-chain.md)

---

## 4. Healthcare Operations & Biostatistics *(Research & Computation Only)*

> **Statistical & Operational Notice:** Healthcare examples use public research datasets strictly for statistical and operational computation—not medical, diagnostic, or clinical advice.

- **Cohort Calibration & Capacity (`Krama`):** Out-of-sample split-conformal clinical progression stratification (`83.8%` empirical coverage / `67/80` patients in `7.0 ms`) and 12-quarter public-health expenditure forecasting (`1.39%` MAPE).
- **Biomarker & Diagnostic Proof (`Sankhya`):** `HC3` robust clinical biomarker forest plot (`n=442`, `R²=0.518`, `5.22 ms`) and `HC1` logistic regression ROC validation (`n=569`, held-out `AUC=0.990`, `3.51 ms`).
- **Hospital OR & Clinician Scheduling (`Parama · SurgFlow, ShiftPulse`):** 4-room operating room block scheduling enforcing 25-minute sterile turnovers (`94.4%` suite utilization, `0.00%` gap in `83.5 ms`) and 12-clinician, 10-day, 3-shift rostering with **`0` clopening fatigue violations** and **`±0` shift fairness spread** (`36.0 ms`).
- **See live charts & Python API code →** [04 · Healthcare & Clinical Gallery](../gallery/healthcare.md)

---

## 5. Retail, Dynamic Pricing & Marketing Mix Modeling

- **Inflation & Spending Trajectories (`Krama`):** 16-quarter calibrated CPI (`100.0%` band coverage, `0.76%` MAPE) and exogenous household consumption spending (`100.0%` coverage, `0.28%` MAPE).
- **Elasticity & Formulation Lift (`Sankhya`):** `HC3` product formulation attribution (`R²=0.567`, `0.57 ms`) and income-to-spending quantile elasticities (`median MPC = 0.32`, `7.8 ms`).
- **Margin & Ad-Spend Optimization (`Parama · PriceCurve, MediaCone`):** 6-SKU constrained markdown & price ladder (**`+7.02%` gross margin lift**, `100.0%` sell-through in `0.20 ms`) and diminishing-return 5-channel marketing budget allocation (`+3.0%` conversion lift, duality gap `< 1e-12` in `0.41 ms`).
- **See live charts & Python API code →** [05 · Retail, Pricing & MMM Gallery](../gallery/retail-pricing.md)

---

## 6. Industrial Manufacturing, Telecom, Aviation & Macroeconomics

- **Long-Horizon Cycles & Macro (`Krama`):** 22-year nonlinear solar cycle forecast (`95 ms`, relevant to SatCom/space radiation budgets) and 4-year exogenous Federal Reserve Real GDP forecast (`0.23%` MAPE, `100.0%` coverage).
- **Structural Policy Econometrics (`Sankhya`):** 50-year US Okun's Law tail-risk quantiles (`n=202`, `11.4 ms`, all slopes `p < 1e-6`) and 2-regime US Phillips Curve flattening (`0.90 ms`).
- **Factory Yield, Shop-Floor & Resilient Networks (`Parama · PackCube, JobForge, RefinOpt, PodPack, TransitSync, AeroLink, OrbitSat, WaveSlice`):** 1,713-order 1D roll cutting blueprint (`496` rolls = integer lower bound, `98.41%` material yield, `0.00%` gap in `0.76 ms`), 4-machine flexible job-shop schedule with maintenance blackouts (`0.00%` gap in `9.4 ms`), open-pit mining closure (`0.08 ms`, `0.00%` gap), and N-1 resilient aviation, satellite, and 5G network flow.
- **See live charts & Python API code →** [06 · Industrial & Macro Gallery](../gallery/industrial-macro.md)

---

## Ready to Test on Your Own Data?

Get a free API key at **[conicfolio.com](https://conicfolio.com/#signup)** or reach our engineering team directly at **[contact@conicfolio.com](mailto:contact@conicfolio.com)**.
