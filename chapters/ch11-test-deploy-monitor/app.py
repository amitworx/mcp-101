"""What the web server runs: uvicorn app:app"""

import logging
import os

from mcp.server.transport_security import TransportSecuritySettings

from server import mcp

LINE = "%(asctime)s %(levelname)s %(name)s %(message)s"
logging.basicConfig(level=logging.INFO, format=LINE, force=True)  # one plain line per event

HOST = os.environ.get("SHOP_HOST", "localhost")

app = mcp.streamable_http_app(
    json_response=True,
    transport_security=TransportSecuritySettings(allowed_hosts=[HOST, f"{HOST}:*"]),
)
