"""Talk to the shop's MCP server. Set SHOP_URL, SHOP_USER and SHOP_PASSWORD first."""

import asyncio
import os
import sys

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import ElicitResult

URL = os.environ.get("SHOP_URL", "http://localhost:8888/wp-json/chai/mcp")
LOGIN = (os.environ["SHOP_USER"], os.environ["SHOP_PASSWORD"])


async def ask_me(context, params) -> ElicitResult:
    answer = input(f"{params.message} [y/n] ")
    return ElicitResult(action="accept", content={"cancel": answer == "y"})


async def main(order_id: int) -> None:
    async with httpx2.AsyncClient(auth=LOGIN, timeout=30) as http:
        transport = streamable_http_client(URL, http_client=http)
        async with Client(transport, elicitation_callback=ask_me) as client:
            print("Tools:", [tool.name for tool in (await client.list_tools()).tools])
            for tool, arguments in [
                ("chai-assistant-order-status", {"order_id": order_id}),
                ("chai-assistant-low-stock", {"packs": 5}),
                ("cancel-order", {"order_id": order_id}),
                ("chai-assistant-order-status", {"order_id": order_id}),
            ]:
                result = await client.call_tool(tool, arguments)
                print(f"{tool}: {result.content[0].text}")


asyncio.run(main(int(sys.argv[1])))
