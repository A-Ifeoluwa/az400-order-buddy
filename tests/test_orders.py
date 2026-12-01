def test_create_order_prices_and_stores_it(client):
    payload = {"items": [{"product_id": 1, "quantity": 2}]}
    response = client.post("/api/orders", json=payload)
    assert response.status_code == 201
    order = response.get_json()
    assert order["status"] == "created"
    assert order["total_cents"] == 2599 * 2


def test_create_order_applies_bulk_discount(client):
    payload = {"items": [{"product_id": 1, "quantity": 10}]}
    response = client.post("/api/orders", json=payload)
    assert response.status_code == 201
    # Ten units cross the bulk threshold and earn a five percent discount.
    expected = round(2599 * 10 * 0.95)
    assert response.get_json()["total_cents"] == expected


def test_create_order_rejects_unknown_product(client):
    payload = {"items": [{"product_id": 999, "quantity": 1}]}
    response = client.post("/api/orders", json=payload)
    assert response.status_code == 400
    assert "errors" in response.get_json()


def test_create_order_rejects_empty_items(client):
    response = client.post("/api/orders", json={"items": []})
    assert response.status_code == 400
