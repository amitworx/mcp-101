"""Exercise 2: a limit that holds even when the approval step fails."""

from collections import Counter

MOST_PER_DAY = 3
cancelled: Counter[tuple[str, str]] = Counter()


def cancel(customer: str, day: str, order_number: str) -> str:
    """Cancel an order, up to three a day for each customer."""
    if cancelled[customer, day] >= MOST_PER_DAY:
        return "That's the limit for today. Please contact the shop."
    cancelled[customer, day] += 1
    return f"Order {order_number} is cancelled."


replies = [cancel("asha", "Monday", str(number)) for number in range(1, 5)]
assert replies[2] == "Order 3 is cancelled."
assert replies[3].startswith("That's the limit")
assert cancel("ravi", "Monday", "9") == "Order 9 is cancelled.", "each customer has their own limit"
assert cancel("asha", "Tuesday", "5") == "Order 5 is cancelled.", "a new day starts again"
print("All checks passed.")
