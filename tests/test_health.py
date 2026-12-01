def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    body = response.get_json()
    assert body["status"] == "ok"
    assert "version" in body


def test_index_lists_endpoints(client):
    response = client.get("/api")
    assert response.status_code == 200
    body = response.get_json()
    assert body["service"] == "order-buddy-api"
    assert "/health" in body["endpoints"]
