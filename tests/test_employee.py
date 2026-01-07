import pytest
from fastapi.testclient import TestClient
from app.main import app  

client = TestClient(app)


def test_create_employee_success():
    response = client.post("/employees", json={
        "full_name": "Ravi Kumar",
        "job_title": "Backend Engineer",
        "country": "India",
        "salary": 100000
    })

    assert response.status_code == 201
    body = response.json()
    assert body["full_name"] == "Ravi Kumar"
    assert body["salary"] == 100000
    assert "id" in body
