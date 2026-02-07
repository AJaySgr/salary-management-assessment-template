from app.core.logger import logger
from sqlalchemy.orm import Session
from app.models.employee import Employee


def calculate_salary(employee):
    gross = employee.salary

    if employee.country == "India":
        deduction = gross * 0.10
    elif employee.country == "United States":
        deduction = gross * 0.12
    else:
        deduction = 0

    return {
        "gross_salary": gross,
        "deduction": int(deduction),
        "net_salary": gross - int(deduction)
    }
