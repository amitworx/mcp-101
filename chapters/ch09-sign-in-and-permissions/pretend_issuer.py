"""Stands in for a real sign-in service. For your own computer only.

It makes one key, keeps it in dev-key.pem, and signs tokens for anyone who asks.
A real authorization server signs people in first.
"""

import time
from pathlib import Path

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

ISSUER = "https://login.chai.example"
KEY_FILE = Path(__file__).with_name("dev-key.pem")


def private_key() -> rsa.RSAPrivateKey:
    if not KEY_FILE.exists():
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        KEY_FILE.write_bytes(key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ))
    return serialization.load_pem_private_key(KEY_FILE.read_bytes(), password=None)


def token_for(customer: str, scope: str, audience: str, minutes: int = 10) -> str:
    claims = {
        "iss": ISSUER,
        "sub": customer,
        "aud": audience,
        "exp": int(time.time()) + minutes * 60,
        "scope": scope,
        "client_id": "chai-demo-app",
    }
    return jwt.encode(claims, private_key(), algorithm="RS256")
