"""Exercise 3: ask the person which day to deliver, and respect a no."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from typing import Annotated, Literal

from mcp import Client
from mcp.server import MCPServer
from mcp.server.mcpserver import AcceptedElicitation, Elicit, ElicitationResult, Resolve
from mcp.types import ElicitResult
from pydantic import BaseModel, Field

mcp = MCPServer("Chai & Co.")


class Day(BaseModel):
    day: Literal["Monday", "Wednesday", "Friday"] = Field(description="When should we deliver?")


def ask_for_day(order_number: str) -> Elicit[Day]:
    return Elicit(f"Which day should order {order_number} arrive?", Day)


@mcp.tool()
def choose_delivery_day(
    order_number: str, answer: Annotated[ElicitationResult[Day], Resolve(ask_for_day)]
) -> str:
    """Set the delivery day of an order. The person picks the day."""
    match answer:
        case AcceptedElicitation(data=choice):
            return f"Order {order_number} will arrive on {choice.day}."
        case _:
            return f"Order {order_number} keeps its delivery day."


async def ask(reply: ElicitResult) -> str:
    async def answer(context, params) -> ElicitResult:
        return reply

    async with Client(mcp, elicitation_callback=answer) as client:
        result = await client.call_tool("choose_delivery_day", {"order_number": "1042"})
        return result.content[0].text


friday = ElicitResult(action="accept", content={"day": "Friday"})
assert asyncio.run(ask(friday)) == "Order 1042 will arrive on Friday."
assert asyncio.run(ask(ElicitResult(action="decline"))) == "Order 1042 keeps its delivery day."
print("All checks passed.")
