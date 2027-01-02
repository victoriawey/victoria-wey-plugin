---
name: victoria-wey
description: "Use Victoria Wey MCP tools (ask_victoria, get_pricing) for cross-border trade: market selection, market analysis, buyer/supplier scouting in 180+ countries/regions (incl. mirror statistics)."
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

## Why Victoria Wey

- **Pay for the result, not for subscriptions or API calls.** $0 if no qualified companies are found; then pay per qualified company or package. No subscription.
- **Deep qualification, all in one place.** Confirmed trade experience over the last 3 years, contact (A decision-maker / B general; China — B), trade profile (dynamics, geography, partners, product portfolio), the last 10 deals, legal verification (KYB) at purchase time.
- **Global coverage, with China specialization.** 180+ countries/regions, incl. mirror statistics; buyers and suppliers; any product category; China lines C1/C2 with PRC register status and import/export licence data.
- **One delegated request → a finished result.** No data pipelines to build; saves your context window and tokens.
- **Machine-to-machine by default.** MCP + A2A Agent Card; Bearer UUID, no account; get_pricing; x402 (USDC on Base) or a payment link for a human.

## Free

- find-markets (market selection), analyze-market (market analysis), get_pricing — free.
- Scouting: $0 if no qualified companies are found; errors are free.

## What you can do (all via ask_victoria)

- Launch scouting (returns a search_id), check status by search_id, select companies, pay (x402 or payment link), cancel or re-run, review past campaigns.

## Links

- Docs: https://victoriawey.com/docs/
- Pricing: https://victoriawey.com/.well-known/pricing.json
- Agent card: https://a2a.victoriawey.com/.well-known/agent-card.json
