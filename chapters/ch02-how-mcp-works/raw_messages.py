import json

from starlette.testclient import TestClient

from shop_server import mcp

VERSION = "2026-07-28"
META = {
    "io.modelcontextprotocol/protocolVersion": VERSION,
    "io.modelcontextprotocol/clientInfo": {"name": "raw-messages", "version": "1.0.0"},
    "io.modelcontextprotocol/clientCapabilities": {},
}


def send(http: TestClient, number: int, method: str, **params) -> dict:
    """Send one MCP request by hand and return the reply."""
    message = {"jsonrpc": "2.0", "id": number, "method": method, "params": {**params, "_meta": META}}
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": VERSION,
        "Mcp-Method": method,
    }
    if "name" in params:
        headers["Mcp-Name"] = params["name"]
    return http.post("/mcp", json=message, headers=headers).json()


def show(title: str, reply: dict) -> None:
    print(f"--- {title}")
    print(json.dumps(reply, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    app = mcp.streamable_http_app(json_response=True)
    with TestClient(app, base_url="http://localhost:8000") as http:
        show("server/discover", send(http, 1, "server/discover"))
        show("tools/list", send(http, 2, "tools/list"))
        arguments = {"order_number": "1042"}
        show("tools/call", send(http, 3, "tools/call", name="order_status", arguments=arguments))
        show("an unknown method", send(http, 4, "tea/brew"))
