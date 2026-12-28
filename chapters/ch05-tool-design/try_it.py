import asyncio
import json

from mcp import Client

from server import mcp


async def main() -> None:
    async with Client(mcp) as client:
        found = await client.call_tool("search_teas", {"caffeine": "none"})
        print(json.dumps(found.structured_content, indent=2))

        for arguments in [{"sku": "TUL-100"}, {"sku": "XYZ-999"}]:
            result = await client.call_tool("check_stock", arguments)
            print(result.is_error, "|", result.content[0].text)

        too_many = await client.call_tool("search_teas", {"limit": 500})
        print(too_many.is_error, "|", *too_many.content[0].text.splitlines()[1:3])


asyncio.run(main())
