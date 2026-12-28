---
name: market-selection
description: Choose the best target country/market for a product using Victoria Wey's free market selection (MCP tool ask_victoria).
---

# Market selection (free)

Use this skill when the user has a product (or category) and asks **where to sell/buy it** — which target country or market to choose.

1. Make sure the product/category is clear; ask one clarifying question if needed (product, direction: export/sell or import/source).
2. Call the MCP tool `ask_victoria` with a short request, e.g.:
   `{"message": "Market selection: which countries are best for exporting <product>? I want to compare options."}`
3. Return Victoria Wey's answer with the ranked options/rationale. Do not invent countries, numbers or names — only what the tool returns.
4. Offer the next step: free **market analysis** for the chosen country (skill `market-analysis`) or paid **scouting** (skill `buyer-supplier-scouting`).
