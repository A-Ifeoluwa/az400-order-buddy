"""Configuration for the Order Buddy.

The base build runs entirely on an in-memory store, so it needs no configuration
beyond a name and version. Environment-driven settings such as a database
connection and secrets arrive later in the build, alongside the features that
require them.
"""

VERSION = "0.1.0"


class Config:
    """Base configuration for the application."""

    VERSION = VERSION
    APP_NAME = "order-buddy-api"
