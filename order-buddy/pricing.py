"""Order pricing logic.

Kept as a standalone module so the calculation has one home from the start.
It is extracted into a shared internal package later in the build.
"""

BULK_DISCOUNT_THRESHOLD = 10
BULK_DISCOUNT_RATE = 0.05


def line_total(unit_price_cents: int, quantity: int) -> int:
    """Return the price for a single order line, applying a bulk discount."""
    subtotal = unit_price_cents * quantity
    if quantity >= BULK_DISCOUNT_THRESHOLD:
        subtotal = round(subtotal * (1 - BULK_DISCOUNT_RATE))
    return subtotal


def order_total(items: list[dict], products: dict[int, dict]) -> int:
    """Sum the line totals for every item in an order.

    ``items`` is a list of ``{"product_id": int, "quantity": int}`` and
    ``products`` maps a product id to its record.
    """
    total = 0
    for item in items:
        product = products[item["product_id"]]
        total += line_total(product["price_cents"], item["quantity"])
    return total
