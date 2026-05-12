from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import payment_crud
from schemas.payment_schemas import PaymentCreate, PaymentOut, PaymentUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[PaymentOut])
def list_payments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /payments - skip={skip}, limit={limit}")
    return payment_crud.get_payments(db, skip=skip, limit=limit)

@router.get("/customer/{customerNumber}", response_model=List[PaymentOut])
def get_payments_by_customer(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /payments/customer/{customerNumber}")
    payments = payment_crud.get_payments_by_customer(db, customerNumber)
    return payments if payments else []

@router.get("/{customerNumber}/{checkNumber}", response_model=PaymentOut)
def get_payment(customerNumber: int, checkNumber: str, db: Session = Depends(get_db)):
    logger.info(f"GET /payments/{customerNumber}/{checkNumber}")
    return payment_crud.get_payment(db, customerNumber, checkNumber)

@router.post("/", response_model=PaymentOut)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /payments - customer={payment.customerNumber}, check={payment.checkNumber}")
    return payment_crud.create_payment(db, payment)

@router.put("/{customerNumber}/{checkNumber}", response_model=PaymentOut)
def update_payment(
    customerNumber: int,
    checkNumber: str,
    payment: PaymentUpdate,
    db: Session = Depends(get_db)
):
    logger.info(f"PUT /payments/{customerNumber}/{checkNumber}")
    return payment_crud.update_payment(db, customerNumber, checkNumber, payment)

@router.delete("/{customerNumber}/{checkNumber}")
def delete_payment(customerNumber: int, checkNumber: str, db: Session = Depends(get_db)):
    logger.info(f"DELETE /payments/{customerNumber}/{checkNumber}")
    return payment_crud.delete_payment(db, customerNumber, checkNumber)