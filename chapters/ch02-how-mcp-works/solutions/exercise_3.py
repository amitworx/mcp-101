"""Exercise 3: ask about order 9999 by hand, and read the reply."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from starlette.testclient import TestClient

from raw_messages import send
from shop_server import mcp

app = mcp.streamable_http_app(json_response=True)
with TestClient(app, base_url="http://localhost:8000") as http:
    reply = send(http, 7, "tools/call", name="order_status", arguments={"order_number": "9999"})

assert reply["id"] == 7, "the reply carries the number of the request"
assert "error" not in reply, "MCP worked. The shop just has no such order"
assert reply["result"]["content"][0]["text"] == "No order found with number 9999."
print("All checks passed.")
