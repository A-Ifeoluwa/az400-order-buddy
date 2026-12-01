"""In-memory data store for products and orders.

This keeps the base application trivially runnable with no external
dependencies. A managed database replaces it later in the build.
"""

from itertools import count
from threading import Lock


class Store:
    """Thread-safe in-memory store seeded with a small product catalog."""

    def __init__(self) -> None:
        self._lock = Lock()
        self._order_ids = count(1)
        self.products = {
            1: {"id": 1, "name": "Wireless Mouse", "price_cents": 2599, "stock": 120},
            2: {"id": 2, "name": "Mechanical Keyboard", "price_cents": 7999, "stock": 60},
            3: {"id": 3, "name": "USB-C Hub", "price_cents": 4500, "stock": 35},
        }
        self.orders: dict[int, dict] = {}

    def list_products(self) -> list[dict]:
        return list(self.products.values())

    def get_product(self, product_id: int) -> dict | None:
        return self.products.get(product_id)

    def list_orders(self) -> list[dict]:
        return list(self.orders.values())

    def get_order(self, order_id: int) -> dict | None:
        return self.orders.get(order_id)

    def add_order(self, items: list[dict], total_cents: int) -> dict:
        with self._lock:
            order_id = next(self._order_ids)
            order = {
                "id": order_id,
                "items": items,
                "total_cents": total_cents,
                "status": "created",
            }
            self.orders[order_id] = order
            return order
