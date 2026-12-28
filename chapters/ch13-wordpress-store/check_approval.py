"""Try to cheat the approval step. Every cheat must fail.

Needs a test shop with an order that is still being processed:
    python check_approval.py ORDER_ID
"""

import os
import sys

import httpx2

URL = os.environ.get("SHOP_URL", "http://localhost:8888/wp-json/chai/mcp")
LOGIN = (os.environ["SHOP_USER"], os.environ["SHOP_PASSWORD"])
VERSION = "2026-07-28"
YES = {"confirm": {"action": "accept", "content": {"cancel": True}}}


def cancel(order_id: int, can_ask: bool = True, **extra) -> dict:
    """Send one cancel-order call by hand, so we control every field."""
    meta = {
        "io.modelcontextprotocol/protocolVersion": VERSION,
        "io.modelcontextprotocol/clientInfo": {"name": "cheater", "version": "1.0.0"},
        "io.modelcontextprotocol/clientCapabilities": {"elicitation": {"form": {}}} if can_ask else {},
    }
    params = {"name": "cancel-order", "arguments": {"order_id": order_id}, "_meta": meta, **extra}
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": VERSION,
        "Mcp-Method": "tools/call",
        "Mcp-Name": "cancel-order",
    }
    message = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": params}
    return httpx2.post(URL, json=message, headers=headers, auth=LOGIN, timeout=30).json()["result"]


def text(result: dict) -> str:
    return result["content"][0]["text"]


order = int(sys.argv[1])

assert "cannot ask for approval" in text(cancel(order, can_ask=False))
assert "expired or was already used" in text(cancel(order, requestState="made-up", inputResponses=YES))

ticket = cancel(order)["requestState"]
no = {"confirm": {"action": "decline"}}
assert "said no" in text(cancel(order, requestState=ticket, inputResponses=no))
assert "expired or was already used" in text(cancel(order, requestState=ticket, inputResponses=YES))

ticket = cancel(order)["requestState"]
nearly = {"confirm": {"action": "accept", "content": {"cancel": "true"}}}
assert "said no" in text(cancel(order, requestState=ticket, inputResponses=nearly))

print("No cheat worked. The order was not cancelled.")
