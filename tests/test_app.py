import pytest
from run import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_tickets(client):
    response = client.get("/api/tickets")
    assert response.status_code == 200


def test_create_ticket(client):
    response = client.post(
        "/api/tickets",
        json={
            "student_name": "Test Student",
            "issue": "WiFi not working",
            "priority": "High"
        }
    )
    assert response.status_code == 201
    assert response.json["status"] == "Open"


def test_invalid_ticket(client):
    response = client.post(
        "/api/tickets",
        json={"student_name": "Test Student"}
    )
    assert response.status_code == 400
