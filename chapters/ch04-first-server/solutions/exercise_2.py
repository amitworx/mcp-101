"""Exercise 2: a second tool that says how long delivery takes to a city."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp import Client
from mcp.server.mcpserver.exceptions import ToolError

from server import mcp

DAYS = {"jaipur": 1, "delhi": 2, "chennai": 4}


@mcp.tool()
def delivery_days(city: str) -> str:
    """Say how many days a delivery takes to one city."""
    days = DAYS.get(city.strip().lower())
    if days is None:
        raise ToolError(f"We don't deliver to {city} yet. Cities: {', '.join(DAYS)}.")
    return f"Delivery to {city} takes about {days} day{'s' if days > 1 else ''}."


async def main() -> None:
    async with Client(mcp) as client:
        names = [tool.name for tool in (await client.list_tools()).tools]
        assert names == ["order_status", "delivery_days"]
        good = await client.call_tool("delivery_days", {"city": "Jaipur"})
        assert good.content[0].text == "Delivery to Jaipur takes about 1 day."
        bad = await client.call_tool("delivery_days", {"city": "Paris"})
        assert bad.is_error
        assert "jaipur, delhi, chennai" in bad.content[0].text


asyncio.run(main())
print("All checks passed.")
