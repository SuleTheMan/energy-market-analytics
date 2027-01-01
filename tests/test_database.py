import os
import pytest
from fastapi.testclient import TestClient
from api import app


pytestmark = pytest.mark.skipif(
    os.getenv("RUN_DB_TESTS") != "1",
    reason="Integration tests require a test database"
)


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("DB_HOST", "127.0.0.1")
    monkeypatch.setenv("DB_PORT", "5433")
    monkeypatch.setenv("DB_NAME", "energy_test")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "local_test_password")

    return TestClient(app)


def test_get_prices(client):
    response = client.get(
        "/prices?bidding_zone=DE-LU&limit=2"
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["price"] == 220


def test_date_filter(client):
    response = client.get(
        "/prices?start_date=2026-12-01"
        "&end_date=2026-12-01"
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["price"] == -20


def test_statistics(client):
    response = client.get("/statistics")

    assert response.status_code == 200

    data = response.json()

    assert data["number_of_records"] == 3
    assert data["minimum_price"] == -20
    assert data["maximum_price"] == 220
    assert data["average_price"] == 100
    assert data["negative_price_intervals"] == 1


def test_no_data(client):
    response = client.get(
        "/statistics?bidding_zone=UNKNOWN"
    )

    assert response.status_code == 404