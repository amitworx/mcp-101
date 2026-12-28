"""Exercise 2: ask the person before running any tool that isn't on the safe list."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp import Client

from scripted_model import ScriptedModel, ToolCall
from server import mcp

SAFE = {"order_status"}


async def answer(question: str, model, client: Client, approve) -> str:
    messages = [{"role": "user", "text": question}]
    for _ in range(5):
        reply = model.reply(messages, [])
        if isinstance(reply, str):
            return reply
        messages.append({"role": "assistant", "call": reply})
        if reply.name in SAFE or approve(reply):
            result = await client.call_tool(reply.name, reply.arguments)
            text, failed = result.content[0].text, result.is_error
        else:
            text, failed = "The person said no to this.", True
        messages.append({"role": "tool", "text": text, "is_error": failed})
    return "I couldn't finish within the turn limit."


async def main() -> None:
    asked = []

    def say_no(call: ToolCall) -> bool:
        asked.append(call.name)
        return False

    script = [
        ToolCall("order_status", {"order_number": "1042"}),
        ToolCall("check_stock", {"tea": "sencha"}),
        "Done.",
    ]
    async with Client(mcp) as client:
        assert await answer("Check both.", ScriptedModel(script), client, say_no) == "Done."
    assert asked == ["check_stock"], "only the tool that isn't on the safe list needs a yes"


asyncio.run(main())
print("All checks passed.")
