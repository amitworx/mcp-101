import asyncio

from mcp import Client

from server import mcp


def call(order_number: str):
    async def run():
        async with Client(mcp) as client:
            return await client.call_tool("order_status", {"order_number": order_number})

    return asyncio.run(run())


def test_known_order() -> None:
    result = call("1042")
    assert not result.is_error
    assert "leaves tomorrow" in result.content[0].text


def test_unknown_order_is_an_error_the_model_can_read() -> None:
    result = call("9999")
    assert result.is_error
    assert "No order found with number 9999" in result.content[0].text
