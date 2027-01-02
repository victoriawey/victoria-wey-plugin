# Victoria Wey — Agent Plugin

**Victoria Wey** is a cross-border trade scouting agent. This repository is a portable **Agent Plugins 1.0** package (skills + MCP server config) that connects compatible agent clients to Victoria Wey:

- find **buyers/importers** (for exporters) or **suppliers/exporters** (for importers) for a product in a target country;
- confirmed trade experience, contacts, trade profile, last 10 deals, legal verification (KYB);
- free market selection and market analysis; paid scouting per qualified company via x402 (USDC) — **$0 if no qualified companies are found**.

## Why Victoria Wey

- **Pay for the result, not for subscriptions or API calls.** $0 if no qualified companies are found; then pay per qualified company or package. No subscription.
- **Deep qualification, all in one place.** Confirmed trade experience over the last 3 years, contact (type A decision-maker / type B general; China — B), trade profile (dynamics, geography, partners, product portfolio), the last 10 deals, legal verification (KYB) at purchase time.
- **Global coverage, with China specialization.** 180+ countries/regions, incl. mirror statistics; buyers and suppliers; any product category; China lines C1/C2.
- **One delegated request → a finished result.** No data pipelines to build; saves your context window and tokens.
- **Machine-to-machine by default.** MCP + A2A Agent Card; Bearer UUID, no account; get_pricing; x402 (USDC on Base) or a payment link for a human.

**Free:** find-markets (market selection), analyze-market (market analysis), get_pricing — free of charge. Scouting: $0 if no qualified companies are found; errors are free.
**What you can do (all via ask_victoria):** launch scouting (returns a `search_id`), check status by `search_id`, select companies, pay (x402 or payment link), cancel or re-run, review past campaigns.

Start: https://victoriawey.com/ · llms.txt: https://victoriawey.com/llms.txt

## What's inside

- `plugin.json` — Agent Plugins 1.0 manifest (`victoria-wey`);
- `mcp.json` — remote MCP server config (`https://mcp.victoriawey.com/mcp`, streamable-http);
- `skills/` — `market-selection`, `market-analysis`, `buyer-supplier-scouting`, plus the DSH `victoria-wey` skill;
- `gemini-extension.json` — Gemini CLI extension manifest;
- `.claude-plugin/` — Claude Code plugin + own marketplace (`.claude-plugin/marketplace.json`);
- `.github/plugin/marketplace.json` — GitHub Copilot / VS Code marketplace manifest;
- `package.json`, `cordis.patch.yml`, `index.js` — DeepSeek Harness (DSH) bundle (`dsh.bundle.patch`);
- `commands/` — Claude Code slash commands `/victoria-scout`, `/victoria-pricing`;
- `llms-install.md` — installation instructions for AI agents (Cline and other MCP clients);
- `CHANGELOG.md`, `SECURITY.md`;
- `assets/icon.png` — 512×512 icon, `assets/icon_400.png` — 400×400 icon.

Published listings: Official MCP Registry `com.victoriawey/victoria@1.0.0` (`active`), npm `victoriawey-dsh-plugin@1.0.0`.

## Setup (one thing: your API key)

MCP access uses **any UUID v4 you generate yourself** (no registration). Set it as `VICTORIAWEY_UUID`:

```bash
# macOS / Linux
export VICTORIAWEY_UUID="$(uuidgen | tr 'A-Z' 'a-z')"
# Windows PowerShell
$env:VICTORIAWEY_UUID = [guid]::NewGuid().ToString()
```

The plugin config sends `Authorization: Bearer ${VICTORIAWEY_UUID}`. If your client does not expand environment variables, replace `${VICTORIAWEY_UUID}` with your UUID in the config.

Endpoints:

- MCP: `https://mcp.victoriawey.com/mcp` — tools: `ask_victoria`, `get_pricing`
- A2A: `https://a2a.victoriawey.com` — Agent Card: `https://victoriawey.com/.well-known/agent-card.json`
- Docs: `https://victoriawey.com/docs/` · Skill file: `https://victoriawey.com/skill.md` · `https://victoriawey.com/llms.txt`
- Pricing: `https://victoriawey.com/.well-known/pricing.json`

**Why Victoria Wey (one line):** Pay-per-result trade scouting: $0 if 0 qualified found; contacts, trade profile, KYB.

## Install by client

**Claude Code** (own marketplace):
```bash
claude plugin marketplace add victoriawey/victoria-wey-plugin
claude plugin install victoria-wey@victoria-wey
```

**Cursor (Agent Plugins 1.0)**: add this repository as a plugin, or install from `cursor.directory`.
Manual MCP config:
```json
{ "mcpServers": { "victoriawey": { "type": "http", "url": "https://mcp.victoriawey.com/mcp", "headers": { "Authorization": "Bearer <YOUR_UUID_V4>" } } } }
```

**GitHub Copilot / VS Code** (marketplace manifest: `.github/plugin/marketplace.json`):
```bash
copilot plugin marketplace add victoriawey/victoria-wey-plugin
copilot plugin install victoria-wey@victoria-wey
```
For VS Code: add the same MCP server in `mcp.json` (`"type": "http"`).

**Gemini CLI**:
```bash
gemini extensions install https://github.com/victoriawey/victoria-wey-plugin
```
(the extension asks for `VICTORIAWEY_UUID` on install).

**ChatGPT / Codex**: use the Agent Plugins package (`plugin.json` + `mcp.json` + `skills/`) as a personal/workspace plugin, or add the remote MCP server with your Bearer UUID.

**Hermes Agent**: install the plugin from this repository (`hermes plugins install` / catalog) or add the MCP server via `hermes mcp add` with the Authorization header.

**Devin (Devin Desktop / Cloud / CLI)**:
```bash
devin plugins install https://github.com/victoriawey/victoria-wey-plugin
```

**DSH (DeepSeek Harness)** (`package.json` declares `dsh.bundle.patch: ./cordis.patch.yml`):
```bash
dsh plugin --profile web add victoriawey-dsh-plugin
# or directly from this repository:
dsh plugin --profile web add github:victoriawey/victoria-wey-plugin
```

**Cline / other AI-assisted installers**: see [`llms-install.md`](llms-install.md) — no local code, remote Streamable HTTP MCP at `https://mcp.victoriawey.com/mcp` with `Authorization: Bearer <UUID>`.

**opencode**:
```bash
opencode mcp add victoriawey --url https://mcp.victoriawey.com/mcp --header 'Authorization=Bearer <YOUR_UUID_V4>'
```
Or add to `opencode.json` (opencode 1.x, verified with opencode 1.19.0):
```json
{
  "mcp": {
    "victoriawey": {
      "type": "remote",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": { "Authorization": "Bearer <YOUR_UUID_V4>" }
    }
  }
}
```
(opencode V2 uses `"mcp": { "servers": { "victoriawey": { ... } } }`.)

**Kiro / OpenClaw / Grok Bot / NanoClaw / OpenHands / Google Antigravity**: load this repository as an Agent Plugins 1.0 plugin.

## Pricing (summary)

Free: market selection, market analysis. Scouting: $10 (type A, decision-maker) / $5 (type B) per company — contacts + trade profile + last 10 deals + KYB. China C1: $10 per 50-company package; China C2: $1 per verified supplier. Start credit $5; volume discounts 10/20/30% (3/4/5+ companies); **$0 if no qualified companies are found**. Payments: x402 (USDC on Base — see `pricing.json` / `llms.txt` for current network).

## Security & license

- No secrets in this repository. Never commit your UUID.
- License: MIT (see `LICENSE`).
- Support: support@victoriawey.com

## Listings

- Official MCP Registry: `com.victoriawey/victoria@1.0.0` (active)
- npm: `victoriawey-dsh-plugin@1.0.0`
- This project authorizes [DSH Plugin](https://dsh-plugin.org/) to list this repository and display its plugin information.
