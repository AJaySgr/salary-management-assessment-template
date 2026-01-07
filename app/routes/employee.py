from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.services.employee_service import create_employee, get_employee, update_employee, delete_employee
from app.services.salary_service import calculate_salary
from app.core.database import SessionLocal
from fastapi import HTTPException

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("", response_model=EmployeeResponse, status_code=201)
async def create(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return create_employee(db, payload)

@router.get("/{employee_id}", response_model=EmployeeResponse)
async def get(employee_id: str, db: Session = Depends(get_db)):
    employee = get_employee(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.put("/{employee_id}", response_model=EmployeeResponse)
async def update(employee_id: str, payload: EmployeeCreate, db: Session = Depends(get_db)):
    employee = update_employee(db, employee_id, payload)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.delete("/{employee_id}", status_code=204)
async def delete(employee_id: str, db: Session = Depends(get_db)):
    deleted = delete_employee(db, employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    

##SALARY CALCULATION

@router.get("/{employee_id}/salary")
async def salary(employee_id: str, db: Session = Depends(get_db)):
    employee = get_employee(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return calculate_salary(employee)

##SALARY METRICS
