"""Server-rendered web interface for the Order Buddy.

A small storefront so the application has a visible interface: browse the
catalog, place an order, and review the orders that have been placed. It reuses
the same store and order-building logic the JSON API uses, so the interface and
the API never drift apart.
"""

from flask import (
    Blueprint,
    current_app,
    redirect,
    render_template,
    request,
    url_for,
)

from .api.orders import build_order

web_bp = Blueprint("web", __name__)


@web_bp.get("/")
def index():
    """Storefront home — the product catalog."""
    store = current_app.extensions["store"]
    return render_template("index.html", products=store.list_products())


@web_bp.get("/order")
def order_form():
    """The place-an-order form."""
    store = current_app.extensions["store"]
    return render_template("order.html", products=store.list_products(), errors=None)


@web_bp.post("/order")
def submit_order():
    """Validate and place an order submitted from the form."""
    store = current_app.extensions["store"]
    try:
        product_id = int(request.form.get("product_id", ""))
        quantity = int(request.form.get("quantity", ""))
    except ValueError:
        return (
            render_template(
                "order.html",
                products=store.list_products(),
                errors=["Choose a product and enter a whole-number quantity."],
            ),
            400,
        )
    _, errors = build_order(store, {"items": [{"product_id": product_id, "quantity": quantity}]})
    if errors:
        return (
            render_template("order.html", products=store.list_products(), errors=errors),
            400,
        )
    return redirect(url_for("web.orders"))


@web_bp.get("/orders")
def orders():
    """The list of placed orders."""
    store = current_app.extensions["store"]
    return render_template("orders.html", orders=store.list_orders())
