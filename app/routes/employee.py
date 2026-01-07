from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.services.employee_service import create_employee
from app.core.database import SessionLocal

router = APIRouter(prefix="/employees", tags=["Employees"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("", response_model=EmployeeResponse, status_code=201)
async def create(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return create_employee(db, payload)
