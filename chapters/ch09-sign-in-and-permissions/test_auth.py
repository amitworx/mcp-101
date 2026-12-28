"""The checks that must never break: wrong key, wrong audience, wrong scope, too old."""

import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from starlette.testclient import TestClient

from pretend_issuer import ISSUER, private_key, token_for
from server import URL, mcp
from verifier import JwtVerifier

verifier = JwtVerifier(lambda token: private_key().public_key(), ISSUER, URL)


def check(token: str):
    return asyncio.run(verifier.verify_token(token))


def test_a_good_token_names_the_customer() -> None:
    access = check(token_for("asha", "orders:read", URL))
    assert access.subject == "asha"
    assert access.scopes == ["orders:read"]


def test_a_token_for_another_server_is_refused() -> None:
    assert check(token_for("asha", "orders:read", "https://other.example/mcp")) is None


def test_an_old_token_is_refused() -> None:
    assert check(token_for("asha", "orders:read", URL, minutes=-5)) is None


def test_a_token_signed_by_someone_else_is_refused() -> None:
    stranger = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    claims = jwt.decode(token_for("asha", "orders:read", URL), options={"verify_signature": False})
    assert check(jwt.encode(claims, stranger, algorithm="RS256")) is None


@pytest.fixture(scope="module")
def http():
    app = mcp.streamable_http_app(json_response=True)
    with TestClient(app, base_url="http://127.0.0.1:8000") as client:
        yield client


def test_a_token_without_the_scope_gets_403(http: TestClient) -> None:
    token = token_for("asha", "email", URL)
    reply = http.post("/mcp", json={}, headers={"Authorization": f"Bearer {token}"})
    assert reply.status_code == 403


def test_metadata_points_to_the_sign_in_service(http: TestClient) -> None:
    metadata = http.get("/.well-known/oauth-protected-resource/mcp").json()
    assert metadata["resource"] == URL
    assert metadata["authorization_servers"] == [ISSUER]
    assert metadata["scopes_supported"] == ["orders:read", "orders:cancel"]


def test_the_key_can_come_from_the_issuers_web_address() -> None:
    """The way it works in production: public keys are published as JSON (JWKS)."""
    key = json.loads(jwt.algorithms.RSAAlgorithm.to_jwk(private_key().public_key()))
    body = json.dumps({"keys": [{**key, "kid": "k1", "use": "sig"}]}).encode()

    class Keys(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args) -> None:
            pass

    site = HTTPServer(("127.0.0.1", 0), Keys)
    threading.Thread(target=site.serve_forever, daemon=True).start()
    keys = jwt.PyJWKClient(f"http://127.0.0.1:{site.server_port}/keys.json")
    remote = JwtVerifier(lambda t: keys.get_signing_key_from_jwt(t).key, ISSUER, URL)

    claims = jwt.decode(token_for("asha", "orders:read", URL), options={"verify_signature": False})
    token = jwt.encode(claims, private_key(), algorithm="RS256", headers={"kid": "k1"})
    assert asyncio.run(remote.verify_token(token)).subject == "asha"
    site.shutdown()
