"""Exercise 3: turn log lines into a small daily report."""

import re
from collections import defaultdict

LOG = """\
2026-12-28 09:00:01 INFO chai method=tools/list tool=- outcome=ok ms=0.4
2026-12-28 09:00:02 INFO chai method=tools/call tool=order_status outcome=ok ms=12.0
2026-12-28 09:00:09 INFO chai method=tools/call tool=order_status outcome=tool_error ms=8.0
2026-12-28 09:01:30 INFO chai method=tools/call tool=order_status outcome=ok ms=40.0
"""

LINE = re.compile(r"method=tools/call tool=(\S+) outcome=(\S+) ms=([\d.]+)")


def report(log: str) -> dict[str, dict[str, float]]:
    """For each tool: how many calls, how many failed, and the slowest one."""
    tools: dict = defaultdict(lambda: {"calls": 0, "failed": 0, "slowest_ms": 0.0})
    for tool, outcome, ms in LINE.findall(log):
        row = tools[tool]
        row["calls"] += 1
        row["failed"] += outcome != "ok"
        row["slowest_ms"] = max(row["slowest_ms"], float(ms))
    return dict(tools)


assert report(LOG) == {"order_status": {"calls": 3, "failed": 1, "slowest_ms": 40.0}}
print("All checks passed.")
