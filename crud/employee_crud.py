from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Employee
from schemas.employee_schemas import EmployeeCreate, EmployeeUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_employees(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching employees - skip: {skip}, limit: {limit}")
    employees = db.query(Employee).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(employees)} employees")
    return employees

def get_employee(db: Session, employeeNumber: int):
    logger.info(f"Fetching employee: {employeeNumber}")
    employee = db.query(Employee).filter(
        Employee.employeeNumber == employeeNumber
    ).first()
    if not employee:
        logger.warning(f"Employee not found: {employeeNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Employee '{employeeNumber}' not found"
        )
    return employee

def create_employee(db: Session, data: EmployeeCreate):
    logger.info(f"Creating employee: {data.employeeNumber}")
    try:
        employee = Employee(**data.dict())
        db.add(employee)
        db.commit()
        db.refresh(employee)
        logger.info(f"Employee created: {employee.employeeNumber}")
        return employee
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating employee: {e}")
        raise HTTPException(
            status_code=422,
            detail="Invalid officeCode or reportsTo — referenced record does not exist"
        )

def update_employee(db: Session, employeeNumber: int, data: EmployeeUpdate):
    logger.info(f"Updating employee: {employeeNumber}")
    employee = db.query(Employee).filter(
        Employee.employeeNumber == employeeNumber
    ).first()
    if not employee:
        logger.warning(f"Update failed - Employee not found: {employeeNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Employee '{employeeNumber}' not found"
        )
    try:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(employee, key, value)
        db.commit()
        db.refresh(employee)
        logger.info(f"Employee updated: {employeeNumber}")
        return employee
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError updating employee: {e}")
        raise HTTPException(
            status_code=422,
            detail="Invalid foreign key value for officeCode or reportsTo"
        )

def delete_employee(db: Session, employeeNumber: int):
    logger.info(f"Deleting employee: {employeeNumber}")
    employee = db.query(Employee).filter(
        Employee.employeeNumber == employeeNumber
    ).first()
    if not employee:
        logger.warning(f"Delete failed - Employee not found: {employeeNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Employee '{employeeNumber}' not found"
        )
    try:
        db.delete(employee)
        db.commit()
        logger.info(f"Employee deleted: {employeeNumber}")
        return {"message": f"Employee '{employeeNumber}' deleted successfully"}
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Delete failed - employee has direct reports or customers: {e}")
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete employee '{employeeNumber}' — they have direct reports or assigned customers"
        )

def get_employee_with_customers(db: Session, employeeNumber: int):
    logger.info(f"Fetching employee with customers: {employeeNumber}")
    employee = db.query(Employee).filter(
        Employee.employeeNumber == employeeNumber
    ).first()
    if not employee:
        logger.warning(f"Employee not found: {employeeNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Employee '{employeeNumber}' not found"
        )
    return employee

def get_employee_reports(db: Session, employeeNumber: int):
    logger.info(f"Fetching reports for employee: {employeeNumber}")
    reports = db.query(Employee).filter(
        Employee.reportsTo == employeeNumber
    ).all()
    logger.info(f"Found {len(reports)} direct reports for employee {employeeNumber}")
    return reports