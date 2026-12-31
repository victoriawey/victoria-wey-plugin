# Changelog

All notable changes to the Victoria Wey Agent Plugin repository.

## [1.0.0] - 2026-12-28

### Added

- Agent Plugins 1.0 package: `plugin.json`, `mcp.json`, `.mcp.json`, `skills/` (`market-selection`, `market-analysis`, `buyer-supplier-scouting`).
- Remote MCP server config for `https://mcp.victoriawey.com/mcp` (Streamable HTTP, `Authorization: Bearer <UUID>`), tools `ask_victoria` and `get_pricing`.
- Claude Code plugin and own marketplace: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, slash commands `/victoria-scout`, `/victoria-pricing`.
- GitHub Copilot / VS Code marketplace manifest: `.github/plugin/marketplace.json`.
- Gemini CLI extension manifest: `gemini-extension.json` (`name: victoria-wey-plugin`, settings `VICTORIAWEY_UUID`).
- DeepSeek Harness (DSH) bundle: `package.json` (`dsh.bundle.patch`), `cordis.patch.yml`, `index.js`, `skills/victoria-wey/SKILL.md`.
- Agent-oriented installation guide: `llms-install.md` (for Cline and other MCP clients).
- Icons: `assets/icon.png`, `assets/icon_400.png`.
- MIT license.

### Published

- Official MCP Registry: `com.victoriawey/victoria@1.0.0` (status `active`, 2026-12-31).
- npm: `victoriawey-dsh-plugin@1.0.0`.
