import asyncio

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

from pretend_issuer import token_for

URL = "http://127.0.0.1:8000/mcp"


async def ask(who: str, scope: str, tool: str, number: str) -> None:
    headers = {"Authorization": f"Bearer {token_for(who, scope, audience=URL)}"}
    async with httpx2.AsyncClient(headers=headers) as http:
        async with Client(streamable_http_client(URL, http_client=http)) as client:
            result = await client.call_tool(tool, {"order_number": number})
            print(f"{who}, {tool} {number}: {result.content[0].text}")


async def main() -> None:
    async with httpx2.AsyncClient() as http:
        reply = await http.post(URL, json={})
        print("No token:", reply.status_code)
        print(reply.headers["WWW-Authenticate"])

    await ask("asha", "orders:read", "order_status", "1042")
    await ask("ravi", "orders:read", "order_status", "1042")
    await ask("asha", "orders:read", "cancel_order", "1042")


asyncio.run(main())
