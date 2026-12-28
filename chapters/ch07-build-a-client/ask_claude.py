import asyncio
import sys

from mcp import Client

from first_client import SHOP

MODEL = "claude-opus-5-6"
MAX_TURNS = 5


async def answer(question: str, llm, client: Client) -> str:
    listing = await client.list_tools()
    tools = [
        {"name": t.name, "description": t.description or "", "input_schema": t.input_schema}
        for t in listing.tools
    ]
    messages = [{"role": "user", "content": question}]

    for _ in range(MAX_TURNS):
        reply = await llm.messages.create(
            model=MODEL, max_tokens=16000, tools=tools, messages=messages
        )
        if reply.stop_reason == "end_turn":
            return "".join(b.text for b in reply.content if b.type == "text")
        if reply.stop_reason != "tool_use":
            return f"The model stopped early: {reply.stop_reason}"

        messages.append({"role": "assistant", "content": reply.content})
        results = [await run_tool(b, client) for b in reply.content if b.type == "tool_use"]
        messages.append({"role": "user", "content": results})
    return "I couldn't finish within the turn limit."


async def run_tool(block, client: Client) -> dict:
    result = await client.call_tool(block.name, block.input)
    text = "\n".join(b.text for b in result.content if b.type == "text")
    return {
        "type": "tool_result",
        "tool_use_id": block.id,
        "content": text,
        "is_error": result.is_error,
    }


async def main(question: str) -> None:
    from anthropic import AsyncAnthropic

    async with Client(SHOP) as client:
        print(await answer(question, AsyncAnthropic(), client))


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "Where is order 1042?"))
