from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_salary_calculation_india():
    emp = client.post("/employees", json={
        "full_name": "Raj",
        "job_title": "Developer",
        "country": "India",
        "salary": 100000
    }).json()

    response = client.get(f"/employees/{emp['id']}/salary")

    assert response.status_code == 200
    data = response.json()

    assert data["gross_salary"] == 100000
    assert data["deduction"] == 10000
    assert data["net_salary"] == 90000
