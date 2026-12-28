from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from shop import find_status

mcp = MCPServer("Chai & Co.", version="1.0.0")


@mcp.tool()
def order_status(order_number: str) -> str:
    """Look up the delivery status of one Chai & Co. order."""
    status = find_status(order_number)
    if status is None:
        raise ToolError(f"No order found with number {order_number}. Check it with the customer.")
    return f"Order {order_number}: {status}."


if __name__ == "__main__":
    mcp.run()
