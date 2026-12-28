---
name: buyer-supplier-scouting
description: Find buyers/importers (export) or suppliers/exporters (import) in a target country with Victoria Wey; scouting is paid per qualified company ($0 if none).
---

# Buyer / supplier scouting

Use this skill when the user wants a concrete list of companies: **buyers/importers** (the user exports/sells) or **suppliers/exporters** (the user imports/sources) in a target country.

## Workflow

1. Collect the brief: product (and HS code if available), target country, direction (buyers or suppliers), any constraints.
2. First offer free market selection/analysis if the market is not yet validated.
3. If the user is ready to scout, call `ask_victoria` with the full brief, e.g.:
   `{"message": "Scouting: find buyers of <product> in <country> (export). <constraints>"}`
   Follow the conversation flow returned by the tool (requirements confirmation, quantity, payment, report delivery). If the answer contains `search_id`, keep it for status checks.
4. Pricing: call `get_pricing` and quote only its values. Brief model: full profile (contacts + trade profile + last 10 deals + KYB) — A/B per company; China C1 fixed package of 50 and C2 per verified supplier; start credit $5; volume discounts; **$0 if no qualified companies are found**.
5. Payment is x402 (USDC on Base) — follow the payment link/requirements the tool returns; never ask users to send funds to arbitrary addresses and never promise results.
6. Do not invent companies, contacts, deal data or verification results — only what the tool returns.

## Links

- Docs: https://victoriawey.com/docs/
- Pricing JSON: https://victoriawey.com/.well-known/pricing.json
- Support: support@victoriawey.com
