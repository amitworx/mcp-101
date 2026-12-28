import asyncio
import json

from mcp import Client

import before
import server


async def input_schema(mcp, name: str) -> str:
    async with Client(mcp) as client:
        tools = {tool.name: tool for tool in (await client.list_tools()).tools}
        return json.dumps(tools[name].input_schema, indent=2)


print("before:", asyncio.run(input_schema(before.mcp, "get")))
print("after:", asyncio.run(input_schema(server.mcp, "search_teas")))
