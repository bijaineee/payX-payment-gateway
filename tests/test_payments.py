from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200


def test_create_payment():

    response = client.post(
        "/api/payments",
        headers={
            "idempotency-key": "test-001"
        },
        json={
            "customer_id": "C001",
            "amount": 500,
            "currency": "INR",
            "method": "UPI"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["amount"] == 500
    assert data["method"] == "UPI"
    assert data["status"] == "SUCCESS"


def test_invalid_amount():

    response = client.post(
        "/api/payments",
        headers={
            "idempotency-key": "test-002"
        },
        json={
            "customer_id": "C001",
            "amount": -500,
            "currency": "INR",
            "method": "UPI"
        }
    )

    assert response.status_code == 422


def test_invalid_method():

    response = client.post(
        "/api/payments",
        headers={
            "idempotency-key": "test-003"
        },
        json={
            "customer_id": "C001",
            "amount": 500,
            "currency": "INR",
            "method": "CASH"
        }
    )

    assert response.status_code == 422