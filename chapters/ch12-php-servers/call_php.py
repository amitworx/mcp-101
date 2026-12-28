import asyncio

from mcp import Client, StdioServerParameters

SHOP = StdioServerParameters(command="php", args=["server.php"])


async def main() -> None:
    async with Client(SHOP) as client:
        print("Connected to", client.server_info.name, "using MCP", client.protocol_version)
        for tool in (await client.list_tools()).tools:
            print(f"- {tool.name}: {tool.description}")
        for number in ["1042", "9999"]:
            result = await client.call_tool("order_status", {"order_number": number})
            print(result.is_error, "|", result.content[0].text)
        policy = await client.read_resource("shop://policies/returns")
        print("Policy:", policy.contents[0].text)


asyncio.run(main())
