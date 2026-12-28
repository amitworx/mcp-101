from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver import AcceptedElicitation, Elicit, ElicitationResult, Resolve
from mcp.server.mcpserver.exceptions import ResourceNotFoundError, ToolError
from pydantic import BaseModel, Field

from shop import ORDERS, POLICIES

mcp = MCPServer("Chai & Co.", version="1.2.0")


@mcp.resource("shop://policies")
def policy_names() -> str:
    """The names of every shop policy."""
    return "\n".join(POLICIES)


@mcp.resource("shop://policies/{name}", mime_type="text/plain")
def policy(name: str) -> str:
    """The full text of one shop policy."""
    if name not in POLICIES:
        raise ResourceNotFoundError(f"There is no policy called '{name}'.")
    return POLICIES[name]


@mcp.prompt(title="Reply about a late order")
def late_order_reply(
    order_number: Annotated[str, Field(description="The order the customer asked about.")],
    tone: Annotated[str, Field(description="For example: warm, brief, formal.")] = "warm",
) -> str:
    """Draft a reply to a customer whose order is late."""
    return (
        f"Look up order {order_number}. Then write a {tone} reply to the customer. "
        "Say what the status is, apologise once, and don't promise a delivery date."
    )


class Confirm(BaseModel):
    cancel: bool = Field(description="Cancel this order?")


def ask_first(order_number: str) -> Elicit[Confirm]:
    order = ORDERS.get(order_number)
    if order is None:
        raise ToolError(f"No order found with number {order_number}.")
    if order["status"] != "packed":
        raise ToolError(f"Order {order_number} is {order['status']}, so it can't be cancelled.")
    question = f"Cancel order {order_number} for {order['customer']} (₹{order['total_inr']})?"
    return Elicit(question, Confirm)


@mcp.tool()
def cancel_order(
    order_number: str,
    answer: Annotated[ElicitationResult[Confirm], Resolve(ask_first)],
) -> str:
    """Cancel an order that hasn't left yet. The person is asked to confirm first."""
    match answer:
        case AcceptedElicitation(data=Confirm(cancel=True)):
            ORDERS[order_number]["status"] = "cancelled"
            return f"Order {order_number} is cancelled."
        case _:
            return f"Order {order_number} was not cancelled."


if __name__ == "__main__":
    mcp.run()
