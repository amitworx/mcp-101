"""Check the host allowlist, and that two copies of the server share baskets."""

import asyncio

import pytest
from mcp import Client
from starlette.testclient import TestClient

import baskets
from app import app
from server import mcp


@pytest.fixture(autouse=True)
def own_database(tmp_path, monkeypatch):
    monkeypatch.setattr(baskets, "DATABASE", str(tmp_path / "baskets.db"))


def test_only_the_shop_hostname_is_answered() -> None:
    meta = {
        "io.modelcontextprotocol/protocolVersion": "2026-07-28",
        "io.modelcontextprotocol/clientInfo": {"name": "test", "version": "1"},
        "io.modelcontextprotocol/clientCapabilities": {},
    }
    message = {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": meta}}
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28",
        "Mcp-Method": "tools/list",
    }
    with TestClient(app) as http:
        ours = http.post("/mcp", json=message, headers={**headers, "Host": "mcp.chai.example"})
        other = http.post("/mcp", json=message, headers={**headers, "Host": "evil.example"})
    assert ours.status_code == 200
    assert other.status_code == 421


def test_a_basket_survives_between_connections() -> None:
    async def run() -> str:
        async with Client(mcp) as first:
            basket = (await first.call_tool("create_basket", {})).content[0].text
            await first.call_tool("add_to_basket", {"basket_id": basket, "tea": "sencha", "packs": 3})
        async with Client(mcp) as second:
            return (await second.call_tool("view_basket", {"basket_id": basket})).content[0].text

    assert asyncio.run(run()) == "In the basket: 3 x sencha. Total: ₹960."
