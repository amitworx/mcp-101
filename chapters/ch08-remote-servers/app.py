"""The same server, ready for a real hostname. Run it with uvicorn."""

import os

from mcp.server.transport_security import TransportSecuritySettings

from server import mcp

HOST = os.environ.get("SHOP_HOST", "mcp.chai.example")

app = mcp.streamable_http_app(
    json_response=True,
    transport_security=TransportSecuritySettings(allowed_hosts=[HOST, f"{HOST}:*"]),
)
