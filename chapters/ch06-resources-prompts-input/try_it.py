import asyncio

from mcp import Client
from mcp.types import ElicitResult

from server import mcp


async def say_yes(context, params) -> ElicitResult:
    """Stand in for the person. A real app shows a form here."""
    print("The server asks:", params.message)
    return ElicitResult(action="accept", content={"cancel": True})


async def main() -> None:
    async with Client(mcp, elicitation_callback=say_yes) as client:
        templates = await client.list_resource_templates()
        print("Template:", templates.resource_templates[0].uri_template)

        returns = await client.read_resource("shop://policies/returns")
        print("Policy:", returns.contents[0].text)

        prompt = await client.get_prompt("late_order_reply", {"order_number": "1042"})
        print("Prompt:", prompt.messages[0].content.text)

        for number in ["1043", "1042"]:
            result = await client.call_tool("cancel_order", {"order_number": number})
            print("Tool:", result.content[0].text)


asyncio.run(main())
