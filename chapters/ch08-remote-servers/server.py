from typing import Annotated, Literal

from mcp.server import CacheHint, MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

import baskets

Tea = Literal["masala chai", "sencha", "chamomile"]
BasketId = Annotated[str, Field(description="The id that create_basket returned.")]

mcp = MCPServer(
    "Chai & Co.",
    version="2.0.0",
    cache_hints={
        "tools/list": CacheHint(ttl_ms=300_000, scope="public"),
        "resources/read": CacheHint(ttl_ms=60_000, scope="public"),
    },
)


@mcp.resource("shop://prices")
def prices() -> dict[str, int]:
    """The price of one pack of each tea, in rupees."""
    return baskets.PRICES


@mcp.tool()
def create_basket() -> str:
    """Start an empty basket. Returns its id, which the other basket tools need."""
    return baskets.create()


@mcp.tool()
def add_to_basket(
    basket_id: BasketId, tea: Tea, packs: Annotated[int, Field(ge=1, le=20)]
) -> str:
    """Add packs of one tea to a basket."""
    check(basket_id)
    baskets.add(basket_id, tea, packs)
    return f"Added {packs} x {tea}."


@mcp.tool()
def view_basket(basket_id: BasketId) -> str:
    """List what's in a basket, with the total."""
    check(basket_id)
    lines = baskets.lines(basket_id)
    total = sum(baskets.PRICES[tea] * packs for tea, packs in lines)
    items = ", ".join(f"{packs} x {tea}" for tea, packs in lines) or "nothing yet"
    return f"In the basket: {items}. Total: ₹{total}."


def check(basket_id: str) -> None:
    if not baskets.exists(basket_id):
        raise ToolError("No basket has that id. Call create_basket to start a new one.")


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000, json_response=True)
