"""Tools that work, and that a model will struggle with. Compare with server.py."""

from mcp.server import MCPServer

ORDERS = {"1042": {"status": "packed"}}

mcp = MCPServer("Chai & Co. (before)")


@mcp.tool()
def get(t: str, q: str, n: int) -> str:
    """Gets data."""
    if t == "order":
        return str(ORDERS.get(q))
    return "error"
