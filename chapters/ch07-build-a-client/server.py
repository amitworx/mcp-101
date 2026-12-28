from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

ORDERS = {
    "1042": {"status": "packed, leaves tomorrow", "tea": "masala chai"},
    "1043": {"status": "delivered on Monday", "tea": "sencha"},
}
STOCK = {"masala chai": 40, "sencha": 0}

mcp = MCPServer("Chai & Co.", version="1.0.0")


@mcp.tool()
def order_status(order_number: str) -> str:
    """Look up the status of one order, and which tea is in it."""
    order = ORDERS.get(order_number)
    if order is None:
        raise ToolError(f"No order found with number {order_number}.")
    return f"Order {order_number}: {order['status']}. Tea: {order['tea']}."


@mcp.tool()
def check_stock(tea: str) -> str:
    """Say how many packs of one tea are left."""
    if tea not in STOCK:
        raise ToolError(f"No tea called '{tea}'. Teas: {', '.join(STOCK)}.")
    return f"{tea}: {STOCK[tea]} packs left."


if __name__ == "__main__":
    mcp.run()
