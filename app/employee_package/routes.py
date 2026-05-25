from fastapi import APIRouter
from app.employee_package.models import Employee
from app.employee_package.service import (
    get_all_employees,
    add_employee
)

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("/")
def get_employees():
    return get_all_employees()


@router.post("/")
def create_employee(employee: Employee):
    return add_employee(employee.dict())