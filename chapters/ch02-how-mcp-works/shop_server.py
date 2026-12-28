from mcp.server import MCPServer

ORDERS = {"1042": "packed, leaves tomorrow"}

mcp = MCPServer("Chai & Co.", version="1.0.0")


@mcp.tool()
def order_status(order_number: str) -> str:
    """Look up the status of one Chai & Co. order."""
    if order_number not in ORDERS:
        return f"No order found with number {order_number}."
    return f"Order {order_number}: {ORDERS[order_number]}."
