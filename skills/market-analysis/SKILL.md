---
name: market-analysis
description: "Analyze a product–country market with Victoria Wey's free market analysis (MCP tool ask_victoria): trade statistics, partners, seasonality."
---

# Market analysis (free)

Use this skill when the user wants to understand a specific **product–country market** before scouting.

1. Clarify: product/category, country, and whether the user is exporting/selling or importing/sourcing.
2. Call `ask_victoria`, e.g.:
   `{"message": "Market analysis: <product> in <country>. Show import/export dynamics, main partners, seasonality and opportunities."}`
3. Present the tool's answer as a concise summary (key numbers, trends, barriers, opportunities). Label assumptions; never fill gaps with invented data.
4. Suggest the next step: if the market looks relevant — paid scouting of buyers or suppliers (skill `buyer-supplier-scouting`).
