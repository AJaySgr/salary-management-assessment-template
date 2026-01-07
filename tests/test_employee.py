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
    data = response.json()

    assert data["full_name"] == "Ravi Kumar"
    assert data["job_title"] == "Backend Engineer"
    assert data["country"] == "India"
    assert data["salary"] == 100000
    assert "id" in data

def test_get_employee_by_id_success():
    create = client.post("/employees", json={
        "full_name": "Anita Sharma",
        "job_title": "QA Engineer",
        "country": "India",
        "salary": 70000
    })

    emp_id = create.json()["id"]

    response = client.get(f"/employees/{emp_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == emp_id
    assert data["full_name"] == "Anita Sharma"

def test_update_employee():
    emp = client.post("/employees", json={
        "full_name": "Raj",
        "job_title": "Dev",
        "country": "India",
        "salary": 80000
    }).json()

    response = client.put(f"/employees/{emp['id']}", json={
        "full_name": "Raj Kumar",
        "job_title": "Senior Dev",
        "country": "India",
        "salary": 100000
    })

    assert response.status_code == 200
    assert response.json()["job_title"] == "Senior Dev"

def test_delete_employee():
    emp = client.post("/employees", json={
        "full_name": "Delete Me",
        "job_title": "Temp",
        "country": "India",
        "salary": 30000
    }).json()

    response = client.delete(f"/employees/{emp['id']}")
    assert response.status_code == 204


