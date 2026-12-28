from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from catalog import TEAS, Caffeine

mcp = MCPServer(
    "Chai & Co.",
    version="1.1.0",
    instructions="Use search_teas to find a tea's SKU, then check_stock for the exact quantity.",
)
READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)


class TeaSummary(BaseModel):
    sku: str = Field(description="The product code. Pass this to check_stock.")
    name: str
    price_inr: int = Field(description="Price in Indian rupees.")
    available: bool


class SearchResult(BaseModel):
    teas: list[TeaSummary]
    total_matches: int = Field(description="How many teas matched, including any not shown.")


@mcp.tool(title="Search teas", annotations=READ_ONLY)
def search_teas(
    text: Annotated[str, Field(description="Part of a tea's name. Leave empty to match every tea.")] = "",
    caffeine: Annotated[Caffeine | None, Field(description="Only teas with this caffeine level.")] = None,
    limit: Annotated[int, Field(ge=1, le=20, description="The most teas to return.")] = 5,
) -> SearchResult:
    """Search Chai & Co.'s teas by name and caffeine level.

    Use this when a customer describes a tea or asks for a suggestion.
    """
    found = [
        tea for tea in TEAS
        if text.lower() in tea["name"].lower() and caffeine in (None, tea["caffeine"])
    ]
    shown = [
        TeaSummary(sku=t["sku"], name=t["name"], price_inr=t["price_inr"], available=t["in_stock"] > 0)
        for t in found[:limit]
    ]
    return SearchResult(teas=shown, total_matches=len(found))


@mcp.tool(title="Check stock", annotations=READ_ONLY)
def check_stock(
    sku: Annotated[str, Field(pattern=r"^[A-Z]{3}-\d{3}$", description="A product code such as ASM-100.")],
) -> str:
    """Say how many packs of one tea are in stock. Get the SKU from search_teas first."""
    for tea in TEAS:
        if tea["sku"] == sku:
            return f"{tea['name']}: {tea['in_stock']} packs in stock."
    raise ToolError(f"No tea has the SKU {sku}. Call search_teas to find the right one.")


if __name__ == "__main__":
    mcp.run()
