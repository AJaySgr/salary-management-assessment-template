from app.core.logger import logger
from sqlalchemy.orm import Session
from app.models.employee import Employee

def create_employee(db: Session, data):
    employee = Employee(**data.dict())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee

def get_employee(db: Session, employee_id: str):
    return db.query(Employee).filter(Employee.id == employee_id).first()

def update_employee(db: Session, employee_id: str, payload):
    employee = get_employee(db, employee_id)
    if not employee:
        return None

    for key, value in payload.dict().items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)
    return employee

def delete_employee(db: Session, employee_id: str):
    employee = get_employee(db, employee_id)
    if not employee:
        return False
    db.delete(employee)
    db.commit()
    db.refresh(employee)
    return True




