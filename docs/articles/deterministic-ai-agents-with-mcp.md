# Stopping LLM Math Hallucinations: Connecting AI Agents to Deterministic Optimizers via `/mcp`

Large language models excel at reading messy emails, understanding business trade-offs, and extracting constraints from unstructured documents—but asking an LLM to solve simultaneous inequalities, assign 200 delivery stops, or allocate capital across correlated risk factors invites silent arithmetic hallucinations.

The reliable architecture is **clean separation of responsibilities**:
- **LLM Agent:** Interprets user intent, structures problem inputs, and explains results in plain language.
- **`conicfolio` `/mcp` Server (`https://api.conicfolio.com/mcp`):** Executes exact compiled mathematical solvers (`LP`, `QP`, `SOCP`, `Exact-MIQP`, `CP-SAT`, `VRP`) with unscaled `Certify-KKT` verification and `Heal-IIS` conflict explanations.

---

## How `/mcp` Works in Practice

1. **Authenticate via `X-API-Key`:** Point Claude, Cursor, LangGraph, or any Streamable HTTP MCP client at `https://api.conicfolio.com/mcp`.
2. **Typed Domain Tool Calls:** The agent passes structured constraints (demands, shift coverage, battery limits, delivery windows, factor covariances, or cardinality caps) instead of trying to calculate weights or schedules itself.
3. **Guaranteed Feasibility or Actionable Repair:**
   - When feasible, `conicfolio` returns the exact solution alongside an unscaled `Certify-KKT` residual (`<= 1e-8`) and SHA-256 receipt.
   - When infeasible, `Heal-IIS` reports which specific constraints conflict so the agent can explain exact trade-offs back to the user (`"Delivery window at Stop 14 and max shift 8h cannot both hold unless shift cap increases by 20 minutes"`).

---

## Built-In Safety Rails for Autonomous Workflows

- **Zero-Retention RAM Execution:** Problem matrices are never stored permanently or used for model training.
- **No Unbounded Compute:** Tier quotas, per-minute burst guards, strict payload finiteness checks (`NaN`/`Inf` rejection), and deterministic timeouts protect shared infrastructure even under autonomous agent loops.
- **Same Key Across SDK & Agents:** One `conicfolio` API key powers REST JSON, binary CSC, `pip install conicfolio`, and `/mcp` across all 18 verticals and `folioquant`.

Read the full integration guide in [Model Context Protocol (`/mcp`)](../ai/mcp.md).
