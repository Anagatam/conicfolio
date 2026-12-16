# Model Context Protocol (`/mcp`) for AI Agents

Give AI coding assistants and autonomous operations agents **provably optimal mathematical reasoning** instead of hallucinated approximations.

`conicfolio` exposes a native Model Context Protocol server at `https://api.conicfolio.com/mcp`.

---

## Connecting an MCP Client

Add `conicfolio` to your MCP client configuration (Claude Desktop, Cursor, or custom agent runtimes):

```json
{
  "mcpServers": {
    "conicfolio": {
      "url": "https://api.conicfolio.com/mcp",
      "headers": {
        "X-API-Key": "cf_live_your_api_key"
      }
    }
  }
}
```

---

## Exposed Agent Tools

| Tool Name | Purpose |
|---|---|
| `solve_portfolio` | Optimize multi-asset allocations with `Certify-KKT` proof |
| `solve_grid_dispatch` | Solve conic economic dispatch and BESS arbitrage |
| `solve_routing` | Compute capacitated last-mile or EV fleet routes |
| `solve_schedule` | Generate conflict-free workforce, OR, FJSP, or transit schedules |
| `diagnose_infeasibility` | Invoke `Heal-IIS` to isolate conflicting constraints and repair bounds |

---

## AI-Discovery Index (`/llms.txt`)

AI crawlers and coding agents can read the compact machine-readable specification directly at:

- `https://conicfolio.com/llms.txt`
- `https://docs.conicfolio.com`
