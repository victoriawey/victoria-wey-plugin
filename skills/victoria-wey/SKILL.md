---
name: victoria-wey
description: "Use Victoria Wey MCP tools (ask_victoria, get_pricing) for cross-border trade: market selection, market analysis, buyer/supplier scouting in 200+ markets."
---

# Victoria Wey — trade scouting via DSH MCP

Use this skill when the task is about finding buyers/suppliers, market selection, market analysis, or cross-border trade research.

## Tools available (via `@deepseek-ai/dsh-mcp-client`)

- `mcp__victoriawey__ask_victoria` — arguments: `{ "message": "<query>" }` (optional: `conversation_id`, `search_id`, `order_id`, `selection`). Use it to ask for market selection, market analysis, or to start scouting.
- `mcp__victoriawey__get_pricing` — returns prices, discounts and rules.

## How to use

1. Clarify the product, target country and whether the user needs buyers (importers) or suppliers (exporters).
2. For early exploration ask for free **market selection** or **market analysis** (no payment).
3. For scouting, send a concrete request to `ask_victoria` (product, country, direction). The answer includes the next step and `search_id` when a campaign starts.
4. Do not invent companies, contacts or prices — report only what the tool returns. Pricing comes from `get_pricing`.
5. If the result says payment is required (x402/USDC), explain the payment link and the "$0 if no qualified companies are found" rule; never promise results.

## Links

- Docs: https://victoriawey.com/docs/
- Pricing: https://victoriawey.com/.well-known/pricing.json
- Agent card: https://a2a.victoriawey.com/.well-known/agent-card.json
