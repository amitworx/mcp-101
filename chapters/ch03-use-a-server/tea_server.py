"""A small, ready-made MCP server to practise on. It reads and changes nothing on your computer."""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

TEAS = {
    "assam": {"origin": "India", "minutes": 4, "celsius": 95},
    "darjeeling": {"origin": "India", "minutes": 3, "celsius": 90},
    "sencha": {"origin": "Japan", "minutes": 2, "celsius": 75},
}

mcp = MCPServer("Tea guide", version="1.0.0")


@mcp.tool()
def brewing_guide(tea: str) -> str:
    """Say how hot the water should be and how long to brew a tea."""
    guide = TEAS.get(tea.strip().lower())
    if guide is None:
        raise ToolError(f"I don't know '{tea}'. Try one of: {', '.join(TEAS)}.")
    return f"Brew {tea} at {guide['celsius']} °C for {guide['minutes']} minutes."


@mcp.resource("tea://list")
def tea_list() -> str:
    """Every tea in the guide, with its country."""
    return "\n".join(f"{name}: {tea['origin']}" for name, tea in TEAS.items())


@mcp.prompt()
def suggest_a_tea(mood: str) -> str:
    """Ask for a tea that suits a mood."""
    return f"I feel {mood}. Suggest one tea from the guide and tell me how to brew it."


if __name__ == "__main__":
    mcp.run()
