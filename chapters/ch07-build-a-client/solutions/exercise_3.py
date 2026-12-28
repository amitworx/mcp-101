"""Exercise 3: use two servers at once, without mixing up their tools."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp import Client
from mcp.server import MCPServer

from server import mcp as shop

courier = MCPServer("Courier")


@courier.tool()
def order_status(parcel: str) -> str:
    """Say where a parcel is."""
    return f"Parcel {parcel} is in Jaipur."


async def main() -> None:
    async with Client(shop) as shop_client, Client(courier) as courier_client:
        owners = {}
        for prefix, client in {"shop": shop_client, "courier": courier_client}.items():
            for tool in (await client.list_tools()).tools:
                owners[f"{prefix}__{tool.name}"] = (client, tool.name)

        assert sorted(owners) == ["courier__order_status", "shop__check_stock", "shop__order_status"]

        client, name = owners["courier__order_status"]
        result = await client.call_tool(name, {"parcel": "77"})
        assert result.content[0].text == "Parcel 77 is in Jaipur."


asyncio.run(main())
print("All checks passed.")
