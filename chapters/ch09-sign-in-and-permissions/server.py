from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver.exceptions import ToolError

from pretend_issuer import ISSUER, private_key
from verifier import JwtVerifier

URL = "http://127.0.0.1:8000/mcp"

ORDERS = {
    "1042": {"customer": "asha", "status": "packed, leaves tomorrow"},
    "1043": {"customer": "ravi", "status": "delivered on Monday"},
}

public_key = private_key().public_key()

mcp = MCPServer(
    "Chai & Co.",
    version="3.0.0",
    token_verifier=JwtVerifier(lambda token: public_key, issuer=ISSUER, audience=URL),
    auth=AuthSettings(
        issuer_url=ISSUER,
        resource_server_url=URL,
        required_scopes=["orders:read"],
        scopes_supported=["orders:read", "orders:cancel"],
        validate_token_resource=True,
    ),
)


def my_order(order_number: str) -> dict[str, str]:
    """Find an order, but only if it belongs to the person who is signed in."""
    token = get_access_token()
    order = ORDERS.get(order_number)
    if token is None or order is None or order["customer"] != token.subject:
        raise ToolError(f"You have no order with number {order_number}.")
    return order


@mcp.tool()
def order_status(order_number: str) -> str:
    """Look up the status of one of the signed-in customer's own orders."""
    return f"Order {order_number}: {my_order(order_number)['status']}."


@mcp.tool()
def cancel_order(order_number: str) -> str:
    """Cancel one of the signed-in customer's own orders."""
    token = get_access_token()
    if token is None or "orders:cancel" not in token.scopes:
        raise ToolError("This app wasn't given permission to cancel orders.")
    order = my_order(order_number)
    if not order["status"].startswith("packed"):
        raise ToolError(f"Order {order_number} has already left, so it can't be cancelled.")
    order["status"] = "cancelled"
    return f"Order {order_number} is cancelled."


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000, json_response=True)
