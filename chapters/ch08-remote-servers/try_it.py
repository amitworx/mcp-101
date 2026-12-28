import asyncio

from mcp import Client

URL = "http://127.0.0.1:8000/mcp"


async def call(client: Client, tool: str, **arguments) -> str:
    result = await client.call_tool(tool, arguments)
    return result.content[0].text


async def main() -> None:
    async with Client(URL) as client:
        basket = await call(client, "create_basket")
        print("Got a basket id with", len(basket), "characters")
        print(await call(client, "add_to_basket", basket_id=basket, tea="masala chai", packs=2))

    print("--- a new connection ---")
    async with Client(URL) as client:
        print(await call(client, "add_to_basket", basket_id=basket, tea="sencha", packs=1))
        print(await call(client, "view_basket", basket_id=basket))
        print(await call(client, "view_basket", basket_id="made-up"))

        listing = await client.list_tools()
        print("Tool list may be reused for", listing.ttl_ms // 1000, "seconds,", listing.cache_scope)


asyncio.run(main())
