import asyncio

from mcp import Client

from server import mcp


async def main() -> None:
    async with Client(mcp) as client:
        print("Extensions:", list(client.server_capabilities.extensions))

        tool = (await client.list_tools()).tools[0]
        page = tool.meta["ui"]["resourceUri"]
        print(f"{tool.name} comes with a page: {page}")

        resource = (await client.read_resource(page)).contents[0]
        print("Type:", resource.mime_type)

        result = await client.call_tool("track_order", {"order_number": "1042"})
        print("Data:", result.structured_content)
        print("Text:", " ".join(result.content[0].text.split()))


asyncio.run(main())
