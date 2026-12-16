
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_employees():
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_employee():
    response = client.get("/employees/1")
    assert response.status_code == 200
    assert response.json()["name"] == "John"

