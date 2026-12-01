"""Health endpoint used by App Service probes and pipeline smoke tests."""

from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health():
    """Return a simple liveness payload."""
    return jsonify({"status": "ok", "version": current_app.config["VERSION"]})
