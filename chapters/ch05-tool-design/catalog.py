"""Chai & Co.'s invented catalogue."""

from typing import Literal, NotRequired, TypedDict

Caffeine = Literal["none", "low", "high"]


class Tea(TypedDict):
    sku: str
    name: str
    caffeine: Caffeine
    price_inr: int
    in_stock: int
    note: NotRequired[str]


TEAS: list[Tea] = [
    {"sku": "ASM-100", "name": "Assam Gold", "caffeine": "high", "price_inr": 320, "in_stock": 42},
    {"sku": "DRJ-050", "name": "Darjeeling First Flush", "caffeine": "high", "price_inr": 650, "in_stock": 0},
    {"sku": "TUL-100", "name": "Tulsi Calm", "caffeine": "none", "price_inr": 240, "in_stock": 17},
    {"sku": "GRN-100", "name": "Nilgiri Green", "caffeine": "low", "price_inr": 280, "in_stock": 8},
]
