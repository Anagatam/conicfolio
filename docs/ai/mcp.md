# Model Context Protocol (`/mcp`) & AI Agent Integration

Give AI coding assistants and autonomous operations agents **provably optimal mathematical reasoning** instead of hallucinated arithmetic.

`conicfolio` operates a native **Streamable HTTP Model Context Protocol** server at `https://api.conicfolio.com/mcp`, registered in the **Official MCP Registry** as **`io.github.Anagatam/conicfolio`**, exposing **`76` deduplicated tools** across all 18 canonical Parama industry verticals — each returning an independent KKT / optimality proof sealed with a deterministic `SHA-256` receipt.

---

## Quick Connect (`Streamable HTTP`)

Add `conicfolio` to **Claude Desktop, Cursor, Windsurf, or Antigravity**:

```json
{
  "mcpServers": {
    "conicfolio": {
      "url": "https://api.conicfolio.com/mcp",
      "headers": {
        "X-API-Key": "YOUR_CONICFOLIO_API_KEY"
      }
    }
  }
}
```

### VS Code (`.vscode/mcp.json`)

```json
{
  "servers": {
    "conicfolio": {
      "type": "http",
      "url": "https://api.conicfolio.com/mcp",
      "headers": {
        "X-API-Key": "${input:conicfolio_api_key}"
      }
    }
  },
  "inputs": [
    {
      "id": "conicfolio_api_key",
      "type": "promptString",
      "description": "conicfolio API key",
      "password": true
    }
  ]
}
```

### Python SDK Tool Schemas (OpenAI / Anthropic / Gemini / MCP)

Pull provider-native JSON tool definitions directly inside your agent runtime:

```python
import os
from conicfolio import ConicfolioClient

client = ConicfolioClient(api_key=os.environ["CONICFOLIO_API_KEY"])
tools = client.agents.get_tool_schemas(provider="openai")  # or "anthropic" | "gemini" | "mcp"
```

---

## Live MCP Tool Catalog (`76` Deduplicated Tools)

Query the authoritative live list anytime via `GET https://api.conicfolio.com/mcp/tools`.

| Category | Representative Live Tool Names |
| :--- | :--- |
| **Core Solver, Proof & Repair** | `conicfolio_solve_ir`, `conicfolio_diagnose_iis`, `conicfolio_compare_solvers`, `conicfolio_prompt_to_coreir`, `conicfolio_verify_agent_proposal` |
| **OrbitSat · Space & SatCom (10)** | `conicfolio_orbitsat_powered_descent`, `conicfolio_orbitsat_oisl_routing`, `conicfolio_orbitsat_rf_satcom_beam`, `conicfolio_orbitsat_constellation_tasking`, `conicfolio_orbitsat_conjunction_avoidance`, `conicfolio_orbitsat_rendezvous_rpo`, `conicfolio_orbitsat_station_keeping`, `conicfolio_orbitsat_launch_rideshare`, `conicfolio_orbitsat_walker_constellation`, `conicfolio_orbitsat_orbital_transfer` |
| **AeroLink · Aviation & Defense (8)** | `conicfolio_aerolink_tanker_refueling`, `conicfolio_aerolink_fleet_readiness`, `conicfolio_aerolink_airlift_mission`, `conicfolio_aerolink_tail_mro_recovery`, `conicfolio_aerolink_atfm_ground_delay`, `conicfolio_aerolink_contrail_trajectory`, `conicfolio_aerolink_crew_pairing`, `conicfolio_aerolink_utm_evtol_corridor` |
| **Energy, Refining, Telecom & Cloud** | `conicfolio_grid_acopf`, `conicfolio_process_blending`, `conicfolio_networks_allocate`, `conicfolio_compute_gpu_packing` |
| **Supply Chain, Cold-Chain, Fleet & Packing** | `conicfolio_supply_chain_meio`, `conicfolio_food_coldchain`, `conicfolio_food_recipe_blend`, `conicfolio_food_india_darkstore`, `conicfolio_routing_vrptw`, `conicfolio_routing_ev_fleet`, `conicfolio_packing_3d` |
| **Manufacturing, Workforce & Marketing** | `conicfolio_manufacturing_fjsp`, `conicfolio_scheduling_workforce`, `conicfolio_pricing_mmm` |
| **FolioQuant · Institutional Finance** | `conicfolio_portfolio_diagnostics`, `conicfolio_corporate_valuation`, `conicfolio_valuation_full_model_excel`, `conicfolio_valuation_to_portfolio`, `conicfolio_credit_optimize_book`, `conicfolio_options_price`, `conicfolio_options_compare_models`, `conicfolio_options_vol_surface`, `conicfolio_options_dashboard`, `conicfolio_options_strategy`, `conicfolio_options_chain_analytics`, `conicfolio_options_optimize_strategy`, `conicfolio_options_hedge_adjust`, `conicfolio_agent_intelligence`, `conicfolio_kalman_alpha_fuse`, `conicfolio_enterprise_risk_os`, `conicfolio_autonomous_decision_os`, `conicfolio_folioquant_goal_plan` |
| **Institutional OS & Mandate Routers** | `conicfolio_hedge_pod_os`, `conicfolio_pe_credit_waterfall`, `conicfolio_vc_preference_os`, `conicfolio_amc_redemption_os`, `conicfolio_wealth_entity_huf_trust`, `conicfolio_institutional_mandate_router`, `conicfolio_inst_asset_manager_os`, `conicfolio_inst_asset_servicer_os`, `conicfolio_inst_bank_broker_os`, `conicfolio_inst_corporate_treasury_os`, `conicfolio_inst_insurer_alm_os`, `conicfolio_inst_pension_ldi_os`, `conicfolio_inst_private_markets_os`, `conicfolio_inst_wealth_manager_os` |

> **Note:** For **Krama** calibrated forecasting (`POST /v1/krama/forecast`, `/backtest`, `/reconcile`, `/monitor`), call the stateless HTTPS REST endpoints directly (see [Krama API](../api/krama.md)).

---

## Machine-Readable Discovery Endpoints

| Resource | URL |
| :--- | :--- |
| **Official MCP Registry** | [`io.github.Anagatam/conicfolio`](https://registry.modelcontextprotocol.io/v0.1/servers?search=conicfolio) |
| **Live MCP Tool List (`76` tools)** | [`https://api.conicfolio.com/mcp/tools`](https://api.conicfolio.com/mcp/tools) |
| **Agent Tool Schemas** | [`https://api.conicfolio.com/v1/agents/tools`](https://api.conicfolio.com/v1/agents/tools) |
| **OpenAPI 3.1 (`315` paths, `308` strict schemas)** | [`https://api.conicfolio.com/openapi.json`](https://api.conicfolio.com/openapi.json) |
| **LLM Context Manifests** | [`conicfolio.com/llms.txt`](https://conicfolio.com/llms.txt) · [`conicfolio.com/llms-full.txt`](https://conicfolio.com/llms-full.txt) |
| **Google A2A & MCP Well-Known Cards** | [`/.well-known/agent.json`](https://conicfolio.com/.well-known/agent.json) · [`/.well-known/mcp.json`](https://conicfolio.com/.well-known/mcp.json) |
