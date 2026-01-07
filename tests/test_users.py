import pytest
from fastapi.testclient import TestClient
from app.main import app  

client = TestClient(app)


def test_create_user_success():
    payload = {
        "full_name": "John Doe",
        "email": "john.doe@test.com",
        "password": "Pass@123"
    }
    print("Password bytes length:", len(payload["password"].encode("utf-8")))
    response = client.post("/users/", json=payload)

    assert response.status_code == 201

    body = response.json()
    assert body["full_name"] == payload["full_name"]
    assert body["email"] == payload["email"]
    assert "id" in body
    assert "password" not in body
