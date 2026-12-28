from order_status import order_status


def for_assistant_a(request: dict) -> dict:
    """Assistant A sends a dictionary and wants one back."""
    number = request["input"]["order_number"]
    return {"output": order_status(number)}


def for_assistant_b(request: str) -> list[dict]:
    """Assistant B sends one line of text and wants a list."""
    _command, number = request.split(maxsplit=1)
    return [{"type": "text", "text": order_status(number)}]


if __name__ == "__main__":
    print(for_assistant_a({"input": {"order_number": "1042"}}))
    print(for_assistant_b("order_status 1042"))
