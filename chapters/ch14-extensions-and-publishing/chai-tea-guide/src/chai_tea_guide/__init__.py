"""An MCP server that knows how to brew tea."""

from typing import Literal

from mcp.server import MCPServer

GUIDE = {
    "masala chai": "Simmer in milk and water for 5 minutes.",
    "sencha": "Use water at 75°C and steep for 2 minutes.",
    "chamomile": "Use boiling water and steep for 5 minutes.",
}

mcp = MCPServer("Chai & Co. tea guide", version="0.1.0")


@mcp.tool()
def brewing_guide(tea: Literal["masala chai", "sencha", "chamomile"]) -> str:
    """Say how to brew one tea."""
    return GUIDE[tea]


def main() -> None:
    mcp.run()
