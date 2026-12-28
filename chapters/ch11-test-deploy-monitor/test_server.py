import asyncio

import pytest
from mcp import Client
from starlette.testclient import TestClient

import server
from app import app
from limits import RateLimit


def call(tool: str, **arguments):
    async def run():
        async with Client(server.mcp) as client:
            return await client.call_tool(tool, arguments)

    return asyncio.run(run())


@pytest.mark.parametrize("number", ["1042", "#1042"])
def test_finds_an_order(number: str) -> None:
    result = call("order_status", order_number=number)
    assert not result.is_error
    assert "leaves tomorrow" in result.content[0].text


def test_explains_a_missing_order() -> None:
    result = call("order_status", order_number="9999")
    assert result.is_error
    assert "No order found with number 9999." in result.content[0].text


def test_the_tool_list_is_what_we_promised() -> None:
    async def run():
        async with Client(server.mcp) as client:
            return (await client.list_tools()).tools

    tools = asyncio.run(run())
    assert [tool.name for tool in tools] == ["order_status"]
    assert tools[0].input_schema["required"] == ["order_number"]


def test_limit_opens_again_after_a_minute() -> None:
    now = [0.0]
    limit = RateLimit(per_minute=2, clock=lambda: now[0])
    assert [limit.allow("asha") for _ in range(3)] == [True, True, False]
    assert limit.allow("ravi")
    now[0] = 60.0
    assert limit.allow("asha")


def test_too_many_calls_get_a_clear_message(monkeypatch) -> None:
    monkeypatch.setattr(server, "limit", RateLimit(per_minute=0))
    result = call("order_status", order_number="1042")
    assert result.is_error
    assert "Too many lookups" in result.content[0].text


def test_the_log_shows_failed_tools(caplog) -> None:
    with caplog.at_level("INFO", logger="chai"):
        call("order_status", order_number="1042")
        call("order_status", order_number="9999")
    lines = [record.getMessage() for record in caplog.records if "tools/call" in record.getMessage()]
    assert "outcome=ok" in lines[0]
    assert "outcome=tool_error" in lines[1]
    assert "9999" not in "".join(lines)


def test_health() -> None:
    with TestClient(app, base_url="http://localhost") as http:
        assert http.get("/health").json() == {"status": "ok"}
