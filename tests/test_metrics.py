from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_salary_metrics_by_country():
    response = client.get("/employees/metrics/country/India")

    assert response.status_code == 200
    data = response.json()

    assert "min_salary" in data
    assert "max_salary" in data
    assert "avg_salary" in data


def test_salary_metrics_by_job_title():
    response = client.get("/employees/metrics/job-title/Developer")

    assert response.status_code == 200
    assert "avg_salary" in response.json()
