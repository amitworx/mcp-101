"""Exercise 2: search_teas with a highest price."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from typing import Annotated

from mcp import Client
from mcp.server import MCPServer
from pydantic import Field

from catalog import TEAS

mcp = MCPServer("Chai & Co.")


@mcp.tool()
def search_teas(
    text: Annotated[str, Field(description="Part of a tea's name. Leave empty to match every tea.")] = "",
    max_price_inr: Annotated[int | None, Field(gt=0, description="Highest price for one pack, in rupees.")] = None,
) -> list[str]:
    """Search Chai & Co.'s teas by name and price."""
    return [
        tea["name"] for tea in TEAS
        if text.lower() in tea["name"].lower()
        and (max_price_inr is None or tea["price_inr"] <= max_price_inr)
    ]


async def main() -> None:
    async with Client(mcp) as client:
        cheap = await client.call_tool("search_teas", {"max_price_inr": 300})
        assert cheap.structured_content == {"result": ["Tulsi Calm", "Nilgiri Green"]}
        everything = await client.call_tool("search_teas", {})
        assert len(everything.structured_content["result"]) == 4
        silly = await client.call_tool("search_teas", {"max_price_inr": -5})
        assert silly.is_error


asyncio.run(main())
print("All checks passed.")
