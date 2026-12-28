"""Test both loops without paying for a model."""

import asyncio
from types import SimpleNamespace as Fake

from mcp import Client

import agent
import ask_claude
from scripted_model import ScriptedModel, ToolCall
from server import mcp


def test_the_loop_stops_at_the_limit() -> None:
    async def run() -> str:
        stuck = ScriptedModel([ToolCall("order_status", {"order_number": "1042"})] * 99)
        async with Client(mcp) as client:
            return await agent.answer("Where is it?", stuck, client)

    assert asyncio.run(run()) == "I couldn't finish within the turn limit."


class FakeClaude:
    """Returns prepared replies, and keeps the requests so we can look at them."""

    def __init__(self, replies: list[Fake]) -> None:
        self.replies = replies
        self.requests: list[dict] = []
        self.messages = self

    async def create(self, **request) -> Fake:
        self.requests.append({**request, "messages": list(request["messages"])})
        return self.replies.pop(0)


def test_claude_loop_returns_tool_results() -> None:
    call = Fake(type="tool_use", id="t1", name="order_status", input={"order_number": "9999"})
    done = Fake(type="text", text="I can't find that order.")
    llm = FakeClaude([
        Fake(stop_reason="tool_use", content=[call]),
        Fake(stop_reason="end_turn", content=[done]),
    ])

    async def run() -> str:
        async with Client(mcp) as client:
            return await ask_claude.answer("Where is 9999?", llm, client)

    assert asyncio.run(run()) == "I can't find that order."
    assert [t["name"] for t in llm.requests[0]["tools"]] == ["order_status", "check_stock"]
    result = llm.requests[1]["messages"][-1]["content"][0]
    assert result["tool_use_id"] == "t1"
    assert result["is_error"] is True
    assert "No order found with number 9999." in result["content"]
