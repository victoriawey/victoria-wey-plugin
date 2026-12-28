# Victoria Wey — Agent Plugin

**Victoria Wey** is a cross-border trade scouting agent. This repository is a portable **Agent Plugins 1.0** package (skills + MCP server config) that connects compatible agent clients to Victoria Wey:

- find **buyers/importers** (for exporters) or **suppliers/exporters** (for importers) for a product in a target country;
- confirmed trade experience, contacts, trade profile, last 10 deals, legal verification (KYB);
- free market selection and market analysis; paid scouting per qualified company via x402 (USDC) — **$0 if no qualified companies are found**.

## What's inside

- `plugin.json` — Agent Plugins 1.0 manifest (`victoria-wey`);
- `mcp.json` — remote MCP server config (`https://mcp.victoriawey.com/mcp`, streamable-http);
- `skills/` — `market-selection`, `market-analysis`, `buyer-supplier-scouting`;
- `gemini-extension.json` — Gemini CLI extension manifest;
- `.claude-plugin/` — Claude Code plugin + own marketplace (`.claude-plugin/marketplace.json`);
- `commands/` — Claude Code slash commands `/victoria-scout`, `/victoria-pricing`;
- `assets/icon.png` — 512×512 icon.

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

**GitHub Copilot / VS Code**:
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

**DSH (DeepSeek Harness)**:
```bash
dsh plugin --profile web add victoriawey-dsh-plugin
```

**opencode**:
```bash
opencode mcp add victoriawey --url https://mcp.victoriawey.com/mcp --header 'Authorization=Bearer <YOUR_UUID_V4>'
```

**Kiro / OpenClaw / Grok Bot / NanoClaw / OpenHands / Google Antigravity**: load this repository as an Agent Plugins 1.0 plugin.

## Pricing (summary)

Free: market selection, market analysis. Scouting: $10 (type A, decision-maker) / $5 (type B) per company — contacts + trade profile + last 10 deals + KYB. China C1: $10 per 50-company package; China C2: $1 per verified supplier. Start credit $5; volume discounts 10/20/30% (3/4/5+ companies); **$0 if no qualified companies are found**. Payments: x402 (USDC on Base — see `pricing.json` / `llms.txt` for current network).

## Security & license

- No secrets in this repository. Never commit your UUID.
- License: MIT (see `LICENSE`).
- Support: support@victoriawey.com
