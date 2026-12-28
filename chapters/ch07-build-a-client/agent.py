import asyncio

from mcp import Client

from first_client import SHOP
from scripted_model import ScriptedModel, ToolCall

MAX_TURNS = 5


async def answer(question: str, model, client: Client) -> str:
    listing = await client.list_tools()
    tools = [
        {"name": t.name, "description": t.description, "input_schema": t.input_schema}
        for t in listing.tools
    ]
    messages = [{"role": "user", "text": question}]

    for _ in range(MAX_TURNS):
        reply = model.reply(messages, tools)
        if isinstance(reply, str):
            return reply
        print(f"  model asks for {reply.name}({reply.arguments})")
        result = await client.call_tool(reply.name, reply.arguments)
        text = "\n".join(block.text for block in result.content if block.type == "text")
        print(f"  server answers: {text}")
        messages.append({"role": "assistant", "call": reply})
        messages.append({"role": "tool", "text": text, "is_error": result.is_error})
    return "I couldn't finish within the turn limit."


async def main() -> None:
    model = ScriptedModel([
        ToolCall("order_status", {"order_number": "1042"}),
        ToolCall("check_stock", {"tea": "masala chai"}),
        "Order 1042 leaves tomorrow, and yes, we have 40 more packs of masala chai.",
    ])
    question = "Where is order 1042, and could I order more of the same tea?"
    print("Customer:", question)
    async with Client(SHOP) as client:
        print("Assistant:", await answer(question, model, client))


if __name__ == "__main__":
    asyncio.run(main())
