# Client configuration examples

All clients connect to the same remote MCP server:

- URL: `https://mcp.victoriawey.com/mcp`
- Transport: Streamable HTTP
- Header: `Authorization: Bearer <YOUR_UUID_V4>` (any UUID v4 you generate yourself; no registration)
- Tools: `ask_victoria`, `get_pricing`

## Generic MCP config

```json
{
  "mcpServers": {
    "victoriawey": {
      "type": "http",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_UUID_V4>"
      }
    }
  }
}
```

## Cline (`cline_mcp_settings.json`)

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

## VS Code / GitHub Copilot (`mcp.json`)

```json
{
  "servers": {
    "victoriawey": {
      "type": "http",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_UUID_V4>"
      }
    }
  }
}
```

## Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "victoriawey": {
      "type": "http",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_UUID_V4>"
      }
    }
  }
}
```

## opencode

CLI (verified with opencode 1.19.0: `opencode mcp add …` → `opencode mcp list` shows `✓ victoriawey connected`):

```bash
opencode mcp add victoriawey --url https://mcp.victoriawey.com/mcp --header 'Authorization=Bearer <YOUR_UUID_V4>'
```

`opencode.json` for opencode 1.x:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "victoriawey": {
      "type": "remote",
      "url": "https://mcp.victoriawey.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_UUID_V4>"
      }
    }
  }
}
```

opencode V2 uses the same server object nested under `mcp.servers`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "victoriawey": {
        "type": "remote",
        "url": "https://mcp.victoriawey.com/mcp",
        "headers": {
          "Authorization": "Bearer <YOUR_UUID_V4>"
        }
      }
    }
  }
}
```

## Claude Code

```bash
claude mcp add --transport http victoriawey https://mcp.victoriawey.com/mcp \
  --header "Authorization: Bearer <YOUR_UUID_V4>"
```

Or install the plugin from this repository's marketplace:

```bash
claude plugin marketplace add victoriawey/victoria-wey-plugin
claude plugin install victoria-wey@victoria-wey
```

## Gemini CLI

```bash
gemini extensions install https://github.com/victoriawey/victoria-wey-plugin
```

The extension asks for `VICTORIAWEY_UUID` on install (`gemini-extension.json`).

## DSH (DeepSeek Harness)

```bash
dsh plugin --profile web add victoriawey-dsh-plugin
# or directly from this repository:
dsh plugin --profile web add github:victoriawey/victoria-wey-plugin
```

Set `VICTORIAWEY_UUID` in the environment before starting DSH.

## First check

After connecting, call `get_pricing` with `{}` — it is free and returns the current price grid.
