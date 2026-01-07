from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import SessionLocal
from app.models.employee import Employee

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/country/{country}")
async def country_metrics(country: str, db: Session = Depends(get_db)):
    min_, max_, avg_ = db.query(
        func.min(Employee.salary),
        func.max(Employee.salary),
        func.avg(Employee.salary)
    ).filter(Employee.country == country).one()

    return {
        "min_salary": min_ or 0,
        "max_salary": max_ or 0,
        "avg_salary": float(avg_) if avg_ else 0
    }

@router.get("/job-title/{job_title}")
async def job_title_metrics(job_title: str, db: Session = Depends(get_db)):
    avg_ = db.query(func.avg(Employee.salary)) \
        .filter(Employee.job_title == job_title) \
        .scalar()

    return {
        "avg_salary": float(avg_) if avg_ else 0
    }
