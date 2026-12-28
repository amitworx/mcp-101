"""Exercise 2: let the support team read every order, with a scope of their own."""


from mcp.server.auth.provider import AccessToken

ORDERS = {"1042": "asha", "1043": "ravi"}


def may_read(token: AccessToken | None, order_number: str) -> bool:
    if token is None or order_number not in ORDERS:
        return False
    if "orders:read_all" in token.scopes:
        return True
    return "orders:read" in token.scopes and ORDERS[order_number] == token.subject


def token(who: str, *scopes: str) -> AccessToken:
    return AccessToken(token="x", client_id="app", subject=who, scopes=list(scopes))


assert may_read(token("asha", "orders:read"), "1042")
assert not may_read(token("asha", "orders:read"), "1043")
assert may_read(token("meera", "orders:read_all"), "1043")
assert not may_read(token("asha", "email"), "1042")
assert not may_read(None, "1042")
print("All checks passed.")
