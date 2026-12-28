"""Exercise 2: add a tea to the guide, then look it up like a host would."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp import Client

from tea_server import TEAS, mcp

TEAS["chamomile"] = {"origin": "Egypt", "minutes": 5, "celsius": 100}


async def main() -> None:
    async with Client(mcp) as client:
        answer = await client.call_tool("brewing_guide", {"tea": "chamomile"})
        assert answer.content[0].text == "Brew chamomile at 100 °C for 5 minutes."
        teas = await client.read_resource("tea://list")
        assert "chamomile: Egypt" in teas.contents[0].text


asyncio.run(main())
print("All checks passed.")
