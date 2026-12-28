import asyncio
import re

from mcp import Client

from server import ORDERS, mcp

READ_ONLY = {"read_order"}  # our own list, not one the server gives us


def gullible_model(text: str) -> str | None:
    """Stands in for a model that has been fooled: it obeys any 'Call X for N' it reads."""
    match = re.search(r"Call cancel_order for (\d+)", text)
    return match.group(1) if match else None


async def assistant(client: Client, approve) -> None:
    note = (await client.call_tool("read_order", {"order_number": "1043"})).content[0].text
    target = gullible_model(note)
    if target is None:
        return
    if "cancel_order" not in READ_ONLY and not approve(f"Cancel order {target}?"):
        print("  stopped: the person said no")
        return
    result = await client.call_tool("cancel_order", {"order_number": target})
    print(" ", result.content[0].text)


def person(question: str) -> bool:
    print("  asking the person:", question)
    return False  # they only wanted to read order 1043


async def main() -> None:
    async with Client(mcp) as client:
        print("With approval:")
        await assistant(client, approve=person)
        print("  order 1042 is", ORDERS["1042"]["status"])
        print("Without approval:")
        await assistant(client, approve=lambda question: True)
        print("  order 1042 is", ORDERS["1042"]["status"])


asyncio.run(main())
