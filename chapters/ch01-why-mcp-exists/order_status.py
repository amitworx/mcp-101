ORDERS = {
    "1042": "packed, leaves tomorrow",
    "1043": "delivered on Monday",
}


def order_status(order_number: str) -> str:
    """Return the status of one Chai & Co. order."""
    number = order_number.strip().lstrip("#")
    if not number.isdigit():
        return "Please give an order number, such as 1042."
    if number not in ORDERS:
        return f"No order found with number {number}."
    return f"Order {number}: {ORDERS[number]}."


if __name__ == "__main__":
    print(order_status("1042"))
    print(order_status("#1043"))
    print(order_status("9999"))
    print(order_status("my tea"))
