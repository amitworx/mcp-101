import asyncio
import sys

from mcp import Client, StdioServerParameters

SHOP = StdioServerParameters(command=sys.executable, args=["server.py"])


async def main() -> None:
    async with Client(SHOP) as client:
        print("Connected to", client.server_info.name, "using MCP", client.protocol_version)

        listing = await client.list_tools()
        for tool in listing.tools:
            print(f"- {tool.name}: {tool.description}")

        for number in ["1042", "9999"]:
            result = await client.call_tool("order_status", {"order_number": number})
            label = "Problem" if result.is_error else "Answer"
            print(f"{label}: {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())
