"""Exercise 3: a third imaginary assistant that sends and expects JSON text."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from order_status import order_status  # noqa: E402


def for_assistant_c(request: str) -> str:
    """Assistant C sends JSON text and wants JSON text back."""
    number = json.loads(request)["args"][0]
    return json.dumps({"ok": True, "result": order_status(number)})


reply = json.loads(for_assistant_c('{"name": "order_status", "args": ["1042"]}'))
assert reply == {"ok": True, "result": order_status("1042")}
print("All checks passed.")
