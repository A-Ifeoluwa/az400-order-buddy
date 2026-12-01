"""WSGI entrypoint for the Order Buddy.

Gunicorn loads the module-level ``app`` object with ``gunicorn app:app``.
Azure App Service for Python detects this entrypoint automatically.
"""

from order_buddy import create_app

app = create_app()

if __name__ == "__main__":
    # Local development server only. Production serving uses gunicorn.
    app.run(host="0.0.0.0", port=8000)
