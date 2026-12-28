"""Check the PHP server and the PHP solution with a Python client."""

import asyncio
import shutil
from pathlib import Path

import pytest
from mcp import Client, StdioServerParameters

if shutil.which("php") is None or not Path("vendor").exists():
    pytest.skip("run `composer install` in this folder first", allow_module_level=True)


def ask(script: str, tool: str, arguments: dict):
    async def run():
        async with Client(StdioServerParameters(command="php", args=[script])) as client:
            schema = (await client.list_tools()).tools[0].input_schema
            return schema, await client.call_tool(tool, arguments)

    return asyncio.run(run())


def test_order_status() -> None:
    _schema, result = ask("server.php", "order_status", {"order_number": "#1042"})
    assert result.content[0].text == "Order 1042: packed, leaves tomorrow."


def test_missing_order_is_a_readable_error() -> None:
    _schema, result = ask("server.php", "order_status", {"order_number": "9999"})
    assert result.is_error
    assert "No order found with number 9999" in result.content[0].text


def test_solution_offers_only_real_teas() -> None:
    schema, result = ask("solutions/exercise_2.php", "brewing_guide", {"tea": "sencha"})
    assert schema["properties"]["tea"]["enum"] == ["masala chai", "sencha"]
    assert "75 °C" in result.content[0].text
