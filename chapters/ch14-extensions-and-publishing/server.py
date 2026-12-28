from pathlib import Path

from mcp.server import MCPServer
from mcp.server.apps import Apps
from pydantic import BaseModel

CARD = Path(__file__).with_name("card.html").read_text(encoding="utf-8")

apps = Apps()


class Progress(BaseModel):
    number: str
    status: str
    step: int


@apps.tool(resource_uri="ui://orders/progress.html")
def track_order(order_number: str) -> Progress:
    """Show how far one order has got: 1 packed, 2 on its way, 3 delivered."""
    return Progress(number=order_number, status="on its way", step=2)


apps.add_html_resource("ui://orders/progress.html", CARD, title="Order progress")

mcp = MCPServer("Chai & Co.", version="5.0.0", extensions=[apps])

if __name__ == "__main__":
    mcp.run()
