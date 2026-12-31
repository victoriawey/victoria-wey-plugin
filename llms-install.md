# Victoria Wey — installation instructions for AI agents

This file is for AI coding agents (Cline and other MCP clients) that install the **Victoria Wey** MCP server on behalf of a user.

Victoria Wey is a **remote MCP server**. There is nothing to clone, build, or run locally: no dependencies, no Docker, no Python/Node packages.

## Facts

- MCP server name: `victoriawey`
- Transport: Streamable HTTP (`streamable-http` / `http`)
- URL: `https://mcp.victoriawey.com/mcp`
- Header: `Authorization: Bearer <UUID>`
- `<UUID>` is **any UUID v4 the user generates themselves** (no registration, no signup, no API key issuance). It is the user's client key. Never commit or share it.
- Tools exposed after connection: `ask_victoria`, `get_pricing`.

## Steps

1. Generate a UUID v4 for the user (or ask the user for one they already use). Examples:
   - macOS / Linux: `uuidgen | tr 'A-Z' 'a-z'`
   - Windows PowerShell: `[guid]::NewGuid().ToString()`
   - Or generate a random UUID v4 in your own runtime.
2. Add the following entry to the client's MCP configuration (for Cline: `cline_mcp_settings.json` / "MCP Servers → Configure MCP Servers"):

```json
{
  "mcpServers": {
    "victoriawey": {
      "type": "streamableHttp",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_UUID_V4>"
      },
      "disabled": false
    }
  }
}
```

   If the client does not support `"type": "streamableHttp"`, use `"type": "http"` (or omit `type` for clients that auto-detect Streamable HTTP from `url`).
   If the client does not expand environment variables, put the UUID directly into the `Authorization` value.

3. Save the configuration and reload/restart the MCP servers in the client.
4. Verify the installation: the server must appear as `victoriawey` and list the tools `ask_victoria` and `get_pricing`.
5. Smoke test (free, no payment): call `get_pricing` with `{}` — it returns the current price grid and rules.
6. Optional first task: call `ask_victoria` with `{"message": "Which market fits better for frozen herring exports: Ghana or Nigeria?"}` (free market selection / market analysis).

## Troubleshooting

- `401 invalid_api_key` / `401`: the `Authorization` header is missing, or the value is not a valid UUID. Set `Authorization: Bearer <UUID v4>` and reload.
- Connection error / `405`: the endpoint accepts POST on `https://mcp.victoriawey.com/mcp` (Streamable HTTP). Do not use a browser GET.
- Tools missing: confirm `@deepseek-ai/dsh-mcp-client` / the client's MCP subsystem is enabled, then reload MCP servers.
- `402` / payment required: the scouting step needs an x402 payment (USDC on Base). Free market selection and market analysis do not. Never promise results; $0 if no qualified companies are found.

## Links

- Docs: https://victoriawey.com/docs/
- llms.txt: https://victoriawey.com/llms.txt
- Skill file: https://victoriawey.com/skill.md
- Pricing: https://victoriawey.com/.well-known/pricing.json
- A2A agent card: https://a2a.victoriawey.com/.well-known/agent-card.json
- Support: support@victoriawey.com
