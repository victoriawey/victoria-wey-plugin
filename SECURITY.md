# Security Policy

## Reporting a vulnerability

Report security issues privately by email to **support@victoriawey.com**. Please do not open a public issue for vulnerabilities.

## Scope

This repository contains plugin manifests and configuration only (no server code). The Victoria Wey MCP endpoint is `https://mcp.victoriawey.com/mcp` and the A2A endpoint is `https://a2a.victoriawey.com`.

## Secrets

- This repository contains no secrets.
- Never commit your `VICTORIAWEY_UUID` or any API key.
- MCP authentication uses `Authorization: Bearer <UUID v4>`; each user generates their own UUID.
