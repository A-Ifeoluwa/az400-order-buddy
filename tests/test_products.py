def test_list_products(client):
    response = client.get("/api/products")
    assert response.status_code == 200
    products = response.get_json()
    assert len(products) >= 1
    assert all("price_cents" in product for product in products)


def test_get_known_product(client):
    response = client.get("/api/products/1")
    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_get_missing_product_returns_404(client):
    response = client.get("/api/products/999")
    assert response.status_code == 404
