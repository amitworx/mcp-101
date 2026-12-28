"""Chai & Co.'s invented orders."""

ORDERS = {
    "1042": "packed, leaves tomorrow",
    "1043": "delivered on Monday",
}


def find_status(order_number: str) -> str | None:
    return ORDERS.get(order_number.strip().lstrip("#"))
