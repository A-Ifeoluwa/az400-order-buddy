"""Order payload validation.

Kept as a standalone module so validation has one home from the start.
It is extracted into a shared internal package later in the build.
"""


def validate_order(payload: object, products: dict[int, dict]) -> list[str]:
    """Validate an incoming order payload against the product catalog.

    Returns a list of human-readable error strings. An empty list means the
    payload is valid.
    """
    if not isinstance(payload, dict):
        return ["Request body must be a JSON object."]

    items = payload.get("items")
    if not isinstance(items, list) or not items:
        return ["Order must include a non-empty 'items' list."]

    errors: list[str] = []
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"Item {index} must be an object.")
            continue
        product_id = item.get("product_id")
        quantity = item.get("quantity")
        if product_id not in products:
            errors.append(f"Item {index} references unknown product_id {product_id!r}.")
        if not isinstance(quantity, int) or quantity < 1:
            errors.append(f"Item {index} must have an integer quantity of at least 1.")
    return errors
