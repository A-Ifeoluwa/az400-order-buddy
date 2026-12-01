"""Order endpoints: list, fetch, and create."""

from flask import Blueprint, current_app, jsonify, request

from ..pricing import order_total
from ..validation import validate_order

orders_bp = Blueprint("orders", __name__)


def build_order(store, payload):
    """Validate, price, and persist an order payload.

    Returns ``(order, None)`` when the payload is valid, or ``(None, errors)``
    when it fails validation. Shared by the JSON API and the web interface so
    both apply identical rules.
    """
    errors = validate_order(payload, store.products)
    if errors:
        return None, errors
    items = payload["items"]
    total = order_total(items, store.products)
    return store.add_order(items, total), None


@orders_bp.get("/orders")
def list_orders():
    store = current_app.extensions["store"]
    return jsonify(store.list_orders())


@orders_bp.get("/orders/<int:order_id>")
def get_order(order_id: int):
    store = current_app.extensions["store"]
    order = store.get_order(order_id)
    if order is None:
        return jsonify({"error": "Order not found."}), 404
    return jsonify(order)


@orders_bp.post("/orders")
def create_order():
    store = current_app.extensions["store"]
    order, errors = build_order(store, request.get_json(silent=True))
    if errors:
        return jsonify({"errors": errors}), 400
    return jsonify(order), 201
