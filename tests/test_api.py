from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Energy Market Analytics API"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "running"}


def test_invalid_limit():
    response = client.get("/prices?limit=0")

    assert response.status_code == 422


def test_invalid_date():
    response = client.get("/prices?start_date=hello")

    assert response.status_code == 422


def test_invalid_date_range():
    response = client.get(
        "/prices?start_date=2026-12-02&end_date=2026-12-01"
    )

    assert response.status_code == 400