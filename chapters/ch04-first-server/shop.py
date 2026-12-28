"""Chai & Co.'s invented order data, and the one question we ask it."""

ORDERS = {
    "1042": "packed, leaves tomorrow",
    "1043": "delivered on Monday",
}


def find_status(order_number: str) -> str | None:
    """Return an order's status, or None if there is no such order."""
    return ORDERS.get(order_number.strip().lstrip("#"))
