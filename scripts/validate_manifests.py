#!/usr/bin/env python3
"""Validate the Victoria Wey Agent Plugin manifests and required files."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

JSON_FILES = [
    "plugin.json",
    "mcp.json",
    ".mcp.json",
    "gemini-extension.json",
    "package.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".github/plugin/marketplace.json",
]

REQUIRED_FILES = [
    "llms-install.md",
    "LICENSE",
    "README.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "cordis.patch.yml",
    "index.js",
    "skills/victoria-wey/SKILL.md",
    "docs/CLIENT_CONFIGS.md",
]


def main():
    errors = []
    for rel in JSON_FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            errors.append(f"missing {rel}")
            continue
        try:
            with open(path, encoding="utf-8") as f:
                json.load(f)
            print(f"ok {rel}")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"invalid JSON {rel}: {exc}")
    for rel in REQUIRED_FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            errors.append(f"missing {rel}")
    with open(os.path.join(ROOT, "package.json"), encoding="utf-8") as f:
        pkg = json.load(f)
    if "dsh" not in pkg or "bundle" not in pkg.get("dsh", {}):
        errors.append("package.json has no dsh.bundle manifest")
    if errors:
        for e in errors:
            print("ERROR:", e)
        return 1
    print("all manifests valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
