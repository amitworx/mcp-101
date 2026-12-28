import logging
import os
import time

from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.mcpserver.exceptions import ToolError
from starlette.requests import Request
from starlette.responses import JSONResponse

from limits import RateLimit
from shop import find_status

log = logging.getLogger("chai")
limit = RateLimit(per_minute=int(os.environ.get("CALLS_PER_MINUTE", "30")))


async def watch(ctx, call_next):
    """Write one line for every message: what it was, how long it took, how it ended."""
    start = time.perf_counter()
    outcome = "error"
    try:
        result = await call_next(ctx)
        failed = isinstance(result, dict) and result.get("isError")
        outcome = "tool_error" if failed else "ok"
        return result
    finally:
        took = (time.perf_counter() - start) * 1000
        tool = (ctx.params or {}).get("name", "-")
        log.info("method=%s tool=%s outcome=%s ms=%.1f", ctx.method, tool, outcome, took)


mcp = MCPServer("Chai & Co.", version="4.0.0", middleware=[watch])


@mcp.tool()
def order_status(order_number: str) -> str:
    """Look up the status of one Chai & Co. order."""
    token = get_access_token()
    if not limit.allow(token.subject if token and token.subject else "anonymous"):
        raise ToolError("Too many lookups. Wait a minute, then try again.")
    status = find_status(order_number)
    if status is None:
        raise ToolError(f"No order found with number {order_number}.")
    return f"Order {order_number}: {status}."


@mcp.custom_route("/health", methods=["GET"])
async def health(request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok"})
