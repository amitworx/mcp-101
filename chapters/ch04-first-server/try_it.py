import asyncio

from mcp import Client

from server import mcp


async def main() -> None:
    async with Client(mcp) as client:
        tools = await client.list_tools()
        print("Tools:", [tool.name for tool in tools.tools])

        for number in ["1042", "9999"]:
            result = await client.call_tool("order_status", {"order_number": number})
            print(result.is_error, "|", result.content[0].text)


asyncio.run(main())
