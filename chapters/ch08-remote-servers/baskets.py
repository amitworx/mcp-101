"""Baskets live in a database, so any copy of the server can find them."""

import secrets
import sqlite3
from contextlib import closing

DATABASE = "baskets.db"
PRICES = {"masala chai": 240, "sencha": 320, "chamomile": 280}


def connect() -> sqlite3.Connection:
    db = sqlite3.connect(DATABASE, autocommit=True)
    db.execute("CREATE TABLE IF NOT EXISTS baskets (id TEXT PRIMARY KEY)")
    db.execute("CREATE TABLE IF NOT EXISTS lines (basket_id TEXT, tea TEXT, packs INTEGER)")
    return db


def create() -> str:
    basket_id = secrets.token_urlsafe(16)
    with closing(connect()) as db:
        db.execute("INSERT INTO baskets VALUES (?)", (basket_id,))
    return basket_id


def exists(basket_id: str) -> bool:
    with closing(connect()) as db:
        return db.execute("SELECT 1 FROM baskets WHERE id = ?", (basket_id,)).fetchone() is not None


def add(basket_id: str, tea: str, packs: int) -> None:
    with closing(connect()) as db:
        db.execute("INSERT INTO lines VALUES (?, ?, ?)", (basket_id, tea, packs))


def lines(basket_id: str) -> list[tuple[str, int]]:
    with closing(connect()) as db:
        return db.execute(
            "SELECT tea, SUM(packs) FROM lines WHERE basket_id = ? GROUP BY tea ORDER BY tea",
            (basket_id,),
        ).fetchall()
