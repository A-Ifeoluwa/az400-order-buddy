"""Order Buddy — Flask application factory.

The factory pattern keeps application state per instance, so each test gets
its own clean store and configuration.
"""

from flask import Flask, jsonify

from .api.health import health_bp
from .api.orders import orders_bp
from .api.products import products_bp
from .config import Config
from .store import Store
from .web import web_bp


def create_app(config: Config | None = None) -> Flask:
    """Build and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config or Config())

    # In-memory data store. A managed database replaces this later in the build.
    app.extensions["store"] = Store()

    app.register_blueprint(health_bp)
    app.register_blueprint(products_bp, url_prefix="/api")
    app.register_blueprint(orders_bp, url_prefix="/api")
    app.register_blueprint(web_bp)

    @app.get("/api")
    def api_index():
        return jsonify(
            {
                "service": app.config["APP_NAME"],
                "version": app.config["VERSION"],
                "endpoints": ["/health", "/api/products", "/api/orders"],
            }
        )

    return app
