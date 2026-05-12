from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import customer_crud
from schemas.customer_schemas import CustomerCreate, CustomerOut, CustomerUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/count")
def count_customers(db: Session = Depends(get_db)):
    logger.info("GET /customers/count")
    return {"table": "customers", "count": customer_crud.count_customers(db)}

@router.get("/", response_model=List[CustomerOut])
def list_customers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /customers - skip={skip}, limit={limit}")
    return customer_crud.get_customers(db, skip=skip, limit=limit)

@router.get("/{customerNumber}", response_model=CustomerOut)
def get_customer(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /customers/{customerNumber}")
    return customer_crud.get_customer(db, customerNumber)

@router.post("/", response_model=CustomerOut)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    logger.info("POST /customers - Creating new customer")
    return customer_crud.create_customer(db, customer)

@router.put("/{customerNumber}", response_model=CustomerOut)
def update_customer(
    customerNumber: int,
    customer: CustomerUpdate,
    db: Session = Depends(get_db)
):
    logger.info(f"PUT /customers/{customerNumber}")
    return customer_crud.update_customer(db, customerNumber, customer)

@router.delete("/{customerNumber}")
def delete_customer(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"DELETE /customers/{customerNumber}")
    return customer_crud.delete_customer(db, customerNumber)

@router.get("/{customerNumber}/orders")
def get_customer_orders(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /customers/{customerNumber}/orders")
    orders = customer_crud.get_customer_orders(db, customerNumber)
    return orders if orders else []

@router.get("/{customerNumber}/payments")
def get_customer_payments(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /customers/{customerNumber}/payments")
    payments = customer_crud.get_customer_payments(db, customerNumber)
    return payments if payments else []