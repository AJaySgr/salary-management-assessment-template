from app.core.logger import logger
from sqlalchemy.orm import Session
from app.models.employee import Employee

def create_employee(db: Session, data):
    logger.info("Creating employee")
    employee = Employee(**data.dict())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee





