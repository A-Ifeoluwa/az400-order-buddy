"""Tests for the server-rendered web interface."""


def test_home_page_renders_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.content_type


def test_order_form_renders_html(client):
    response = client.get("/order")
    assert response.status_code == 200
    assert "text/html" in response.content_type


def test_orders_page_renders_html(client):
    response = client.get("/orders")
    assert response.status_code == 200
    assert "text/html" in response.content_type


def test_submitting_the_form_places_an_order(client):
    response = client.post(
        "/order",
        data={"product_id": "1", "quantity": "2"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"created" in response.data
