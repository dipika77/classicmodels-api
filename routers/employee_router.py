from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import employee_crud
from schemas.employee_schemas import EmployeeCreate, EmployeeOut, EmployeeUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[EmployeeOut])
def list_employees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /employees - skip={skip}, limit={limit}")
    return employee_crud.get_employees(db, skip=skip, limit=limit)

@router.get("/{employeeNumber}", response_model=EmployeeOut)
def get_employee(employeeNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /employees/{employeeNumber}")
    return employee_crud.get_employee(db, employeeNumber)

@router.get("/{employeeNumber}/customers")
def get_employee_customers(employeeNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /employees/{employeeNumber}/customers")
    employee = employee_crud.get_employee_with_customers(db, employeeNumber)
    return employee.customers if employee.customers else []

@router.get("/{employeeNumber}/reports")
def get_employee_reports(employeeNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /employees/{employeeNumber}/reports")
    return employee_crud.get_employee_reports(db, employeeNumber)

@router.post("/", response_model=EmployeeOut)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /employees - Creating employee: {employee.employeeNumber}")
    return employee_crud.create_employee(db, employee)

@router.put("/{employeeNumber}", response_model=EmployeeOut)
def update_employee(
    employeeNumber: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    logger.info(f"PUT /employees/{employeeNumber}")
    return employee_crud.update_employee(db, employeeNumber, employee)

@router.delete("/{employeeNumber}")
def delete_employee(employeeNumber: int, db: Session = Depends(get_db)):
    logger.info(f"DELETE /employees/{employeeNumber}")
    return employee_crud.delete_employee(db, employeeNumber)