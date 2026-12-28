"""Exercise 2: take something back out of a basket."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import tempfile
from contextlib import closing

from mcp import Client

import baskets
from server import BasketId, Tea, check, mcp


@mcp.tool()
def remove_from_basket(basket_id: BasketId, tea: Tea) -> str:
    """Take every pack of one tea out of a basket."""
    check(basket_id)
    with closing(baskets.connect()) as db:
        db.execute("DELETE FROM lines WHERE basket_id = ? AND tea = ?", (basket_id, tea))
    return f"There's no {tea} in the basket now."


async def main() -> None:
    async with Client(mcp) as client:
        basket = (await client.call_tool("create_basket", {})).content[0].text
        for tea in ["sencha", "chamomile"]:
            await client.call_tool("add_to_basket", {"basket_id": basket, "tea": tea, "packs": 1})
        await client.call_tool("remove_from_basket", {"basket_id": basket, "tea": "sencha"})
        # Removing it twice is harmless, so a retry after a lost reply is safe.
        await client.call_tool("remove_from_basket", {"basket_id": basket, "tea": "sencha"})
        view = await client.call_tool("view_basket", {"basket_id": basket})
        assert view.content[0].text == "In the basket: 1 x chamomile. Total: ₹280."


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
    baskets.DATABASE = str(Path(folder) / "baskets.db")
    asyncio.run(main())
print("All checks passed.")
