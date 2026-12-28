"""Check that the MCP SDK is installed and a client can call a server's tool."""

import asyncio

from mcp import Client
from mcp.server.mcpserver import MCPServer


def test_client_can_call_a_tool() -> None:
    server = MCPServer("setup-check")

    @server.tool()
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b

    async def call() -> tuple[str, str]:
        async with Client(server) as client:
            result = await client.call_tool("add", {"a": 2, "b": 3})
            return client.protocol_version, result.content[0].text

    version, text = asyncio.run(call())
    assert version == "2026-07-28"
    assert text == "5"
