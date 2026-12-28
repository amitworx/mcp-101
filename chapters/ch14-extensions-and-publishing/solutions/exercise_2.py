"""Exercise 2: catch the mistakes in a server.json before the registry does."""

import json
from pathlib import Path

GUIDE = Path(__file__).resolve().parent.parent / "chai-tea-guide"


def problems(server: dict, readme: str) -> list[str]:
    found = []
    if len(server["description"]) > 100:
        found.append("description is longer than 100 characters")
    if f"mcp-name: {server['name']}\n" not in readme and f"mcp-name: {server['name']} " not in readme:
        found.append("the README doesn't have a matching mcp-name line")
    for package in server["packages"]:
        if package["version"] != server["version"]:
            found.append(f"{package['identifier']} has a different version")
    return found


good = json.loads((GUIDE / "server.json").read_text(encoding="utf-8"))
readme = (GUIDE / "README.md").read_text(encoding="utf-8")
assert problems(good, readme) == []

bad = {**good, "name": "io.github.someone/other", "version": "0.2.0", "description": "tea " * 30}
assert problems(bad, readme) == [
    "description is longer than 100 characters",
    "the README doesn't have a matching mcp-name line",
    "chai-tea-guide has a different version",
]
print("All checks passed.")
