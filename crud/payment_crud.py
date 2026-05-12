from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Payment
from schemas.payment_schemas import PaymentCreate, PaymentUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_payments(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching payments - skip: {skip}, limit: {limit}")
    payments = db.query(Payment).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(payments)} payments")
    return payments

def get_payment(db: Session, customerNumber: int, checkNumber: str):
    logger.info(f"Fetching payment: customer={customerNumber}, check={checkNumber}")
    payment = db.query(Payment).filter(
        Payment.customerNumber == customerNumber,
        Payment.checkNumber == checkNumber
    ).first()
    if not payment:
        logger.warning(f"Payment not found: customer={customerNumber}, check={checkNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Payment for customer '{customerNumber}' with check '{checkNumber}' not found"
        )
    return payment

def create_payment(db: Session, data: PaymentCreate):
    logger.info(f"Creating payment: customer={data.customerNumber}, check={data.checkNumber}")
    try:
        payment = Payment(**data.dict())
        db.add(payment)
        db.commit()
        db.refresh(payment)
        logger.info(f"Payment created: customer={payment.customerNumber}, check={payment.checkNumber}")
        return payment
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating payment: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"Invalid customerNumber '{data.customerNumber}' — customer does not exist"
        )

def update_payment(db: Session, customerNumber: int, checkNumber: str, data: PaymentUpdate):
    logger.info(f"Updating payment: customer={customerNumber}, check={checkNumber}")
    payment = db.query(Payment).filter(
        Payment.customerNumber == customerNumber,
        Payment.checkNumber == checkNumber
    ).first()
    if not payment:
        logger.warning(f"Update failed - Payment not found: customer={customerNumber}, check={checkNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Payment for customer '{customerNumber}' with check '{checkNumber}' not found"
        )
    for key, value in data.dict(exclude_unset=True).items():
        setattr(payment, key, value)
    db.commit()
    db.refresh(payment)
    logger.info(f"Payment updated: customer={customerNumber}, check={checkNumber}")
    return payment

def delete_payment(db: Session, customerNumber: int, checkNumber: str):
    logger.info(f"Deleting payment: customer={customerNumber}, check={checkNumber}")
    payment = db.query(Payment).filter(
        Payment.customerNumber == customerNumber,
        Payment.checkNumber == checkNumber
    ).first()
    if not payment:
        logger.warning(f"Delete failed - Payment not found: customer={customerNumber}, check={checkNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Payment for customer '{customerNumber}' with check '{checkNumber}' not found"
        )
    db.delete(payment)
    db.commit()
    logger.info(f"Payment deleted: customer={customerNumber}, check={checkNumber}")
    return {"message": f"Payment for customer '{customerNumber}' with check '{checkNumber}' deleted successfully"}

def get_payments_by_customer(db: Session, customerNumber: int):
    logger.info(f"Fetching payments for customer: {customerNumber}")
    payments = db.query(Payment).filter(Payment.customerNumber == customerNumber).all()
    logger.info(f"Found {len(payments)} payments for customer {customerNumber}")
    return payments