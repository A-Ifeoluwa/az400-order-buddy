"""Product catalog endpoints."""

from flask import Blueprint, current_app, jsonify

products_bp = Blueprint("products", __name__)


@products_bp.get("/products")
def list_products():
    store = current_app.extensions["store"]
    return jsonify(store.list_products())


@products_bp.get("/products/<int:product_id>")
def get_product(product_id: int):
    store = current_app.extensions["store"]
    product = store.get_product(product_id)
    if product is None:
        return jsonify({"error": "Product not found."}), 404
    return jsonify(product)
