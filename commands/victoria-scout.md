---
name: victoria-scout
description: Find buyers or suppliers in a target country with Victoria Wey (starts the scouting flow via ask_victoria)
---

# /victoria-scout

Ask Victoria Wey to find buyers (importers) or suppliers (exporters) for a product in a target country.

Steps:
1. Ask the user for: product, target country, direction (buyers or suppliers), constraints.
2. Call the MCP tool `ask_victoria` with a concise message containing those details.
3. Present the answer and the next steps the tool proposes (requirements confirmation, payment, report). Use `get_pricing` for prices; never invent them.
4. If the tool returns a `search_id`, keep it and use it for status checks.
