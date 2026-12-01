"""Shared pytest fixtures."""

import pytest

from order_buddy import create_app


@pytest.fixture
def client():
    """A Flask test client backed by a fresh in-memory store per test."""
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client
