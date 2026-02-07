import pytest
from fastapi.testclient import TestClient
from app.main import app  
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.employee import Employee
from app.core.database import Base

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


##FOR DELETE
# Use in-memory SQLite for tests
TEST_DB_URL = "sqlite:///:memory:"

engine = create_engine(TEST_DB_URL)
TestingSessionLocal = sessionmaker(bind=engine)
@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)

def test_delete_employee(db_session):
    emp = Employee(full_name="Test", job_title="Dev", country="US", salary=1000)
    db_session.add(emp)
    db_session.commit()

    # Fetch from the same session before delete
    emp_to_delete = db_session.query(Employee).filter(Employee.id == emp.id).first()
    db_session.delete(emp_to_delete)
    db_session.commit()





